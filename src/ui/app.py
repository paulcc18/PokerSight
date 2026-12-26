import random
import customtkinter as ctk
from src.poker.cards import Card, RANKS, SUITS, create_deck
from src.math_engine.montecarlo import estimate_completion_odds

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")


class PokerSightApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("PokerSight — Mesa Interactiva")
        self.geometry("820x540")
        self.selected_cards: list[Card] = []

        # Título
        ctk.CTkLabel(
            self,
            text="PokerSight  •  Decide con datos, no por suerte",
            font=("Segoe UI", 22, "bold"),
        ).pack(pady=(15, 5))

        # Mesa de póker (verde)
        self.table_frame = ctk.CTkFrame(
            self, fg_color="#14532d", corner_radius=20, height=180
        )
        self.table_frame.pack(fill="x", padx=30, pady=15)
        self.table_frame.pack_propagate(False)

        self.cards_container = ctk.CTkFrame(self.table_frame, fg_color="transparent")
        self.cards_container.place(relx=0.5, rely=0.5, anchor="center")

        # Controles de cartas y simulaciones
        controls = ctk.CTkFrame(self)
        controls.pack(fill="x", padx=30, pady=5)

        ctk.CTkButton(
            controls,
            text="🃏 Repartir 3 cartas al azar",
            command=self.deal_random_hand,
        ).pack(side="left", padx=10, pady=12)

        ctk.CTkButton(
            controls,
            text="▶ Simular Montecarlo",
            fg_color="#d97706",
            hover_color="#b45309",
            command=self.run_simulation,
        ).pack(side="left", padx=10, pady=12)

        self.sims_label = ctk.CTkLabel(controls, text="Simulaciones: 5,000")
        self.sims_label.pack(side="left", padx=(20, 5))

        self.sims_slider = ctk.CTkSlider(
            controls,
            from_=500,
            to=20000,
            number_of_steps=39,
            command=self.update_sims_label,
        )
        self.sims_slider.set(5000)
        self.sims_slider.pack(side="left", padx=10, fill="x", expand=True)

        # Panel de resultados
        self.result_box = ctk.CTkTextbox(self, height=200, font=("Consolas", 13))
        self.result_box.pack(fill="both", expand=True, padx=30, pady=(10, 20))
        self.result_box.insert("end", "Presiona 'Repartir 3 cartas al azar' para comenzar...\n")
        self.result_box.configure(state="disabled")

        self.deal_random_hand()

    def update_sims_label(self, value):
        self.sims_label.configure(text=f"Simulaciones: {int(value):,}")

    def deal_random_hand(self):
        deck = create_deck()
        self.selected_cards = random.sample(deck, 3)
        self.render_cards()
        self.run_simulation()

    def render_cards(self):
        for widget in self.cards_container.winfo_children():
            widget.destroy()

        for card in self.selected_cards:
            color = "#dc2626" if card.suit in (1, 3) else "#111827"
            card_frame = ctk.CTkFrame(
                self.cards_container,
                width=95,
                height=135,
                fg_color="#f8fafc",
                corner_radius=12,
                border_width=2,
                border_color="#cbd5e1",
            )
            card_frame.pack(side="left", padx=12)
            card_frame.pack_propagate(False)

            ctk.CTkLabel(
                card_frame,
                text=f"{RANKS[card.rank]}\n{SUITS[card.suit]}",
                font=("Segoe UI", 28, "bold"),
                text_color=color,
            ).place(relx=0.5, rely=0.5, anchor="center")

    def run_simulation(self):
        if not self.selected_cards:
            return
        n_sims = int(self.sims_slider.get())
        res = estimate_completion_odds(self.selected_cards, n_simulations=n_sims)

        self.result_box.configure(state="normal")
        self.result_box.delete("1.0", "end")
        self.result_box.insert(
            "end",
            f"Cartas en mano: {', '.join(res['cartas_conocidas'])}  |  "
            f"Iteraciones: {n_sims:,}\n",
        )
        self.result_box.insert(
            "end",
            f"Probabilidad de Par o mejor: {res['prob_mejor_que_carta_alta']}%\n",
        )
        self.result_box.insert("end", "-" * 52 + "\n")

        for k in range(10):
            info = res["frecuencias"][str(k)]
            if info["conteo"] > 0:
                barra = "█" * int(info["porcentaje"] // 3)
                self.result_box.insert(
                    "end",
                    f"{k}. {info['nombre']:<20} {info['porcentaje']:6.2f}%  {barra}\n",
                )
        self.result_box.configure(state="disabled")


if __name__ == "__main__":
    app = PokerSightApp()
    app.mainloop()