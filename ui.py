import tkinter as tk
from tkinter import messagebox
from deck import Deck
from hand_evaluator import evaluate_hand

# -------- Expected Probabilities --------
EXPECTED_PROB = {
    "Trail": 52 / 22100,
    "Sequence": 720 / 22100,
    "Pair": 3744 / 22100,
    "High Card": 17584 / 22100
}

# -------- Core Logic --------
def run_simulation(rounds):
    counts = {k: 0 for k in EXPECTED_PROB}

    for _ in range(rounds):
        deck = Deck()
        deck.shuffle()
        hand = deck.deal_hand()
        result = evaluate_hand(hand)
        counts[result] += 1

    output = f"Simulations: {rounds}\n\n"
    output += "Hand Type     Exp.       Expected\n"
    output += "-" * 38 + "\n"

    for hand in counts:
        exp_prob = counts[hand] / rounds
        output += f"{hand:<12} {exp_prob:.5f}   {EXPECTED_PROB[hand]:.5f}\n"

    result_label.config(text=output)
    card_label.config(text="")

def deal_once():
    deck = Deck()
    deck.shuffle()
    hand = deck.deal_hand()
    result = evaluate_hand(hand)

    card_label.config(text="   ".join(map(str, hand)))
    result_label.config(
        text=(
            f"Hand Type: {result}\n"
            f"Expected Probability: {EXPECTED_PROB[result]:.5f}"
        )
    )

def simulate_custom():
    try:
        rounds = int(entry.get())
        if rounds <= 0:
            raise ValueError
        run_simulation(rounds)
    except ValueError:
        messagebox.showerror("Invalid Input", "Enter a positive integer")

# -------- UI Setup --------
root = tk.Tk()
root.title("Three Card Probability Simulator")
root.geometry("520x560")
root.configure(bg="#f4f6f8")

# Title
tk.Label(
    root,
    text="Three Card Probability Simulator",
    font=("Segoe UI", 18, "bold"),
    bg="#f4f6f8"
).pack(pady=15)

# Card display
card_frame = tk.Frame(root, bg="white", bd=2, relief="ridge")
card_frame.pack(pady=10, padx=20, fill="x")

card_label = tk.Label(
    card_frame,
    text="",
    font=("Consolas", 20),
    bg="white",
    pady=15
)
card_label.pack()

# Buttons
btn_frame = tk.Frame(root, bg="#f4f6f8")
btn_frame.pack(pady=10)

tk.Button(
    btn_frame,
    text="Deal One Hand",
    command=deal_once,
    width=18,
    bg="#4CAF50",
    fg="white",
    font=("Segoe UI", 10, "bold")
).grid(row=0, column=0, padx=5)

tk.Button(
    btn_frame,
    text="100",
    command=lambda: run_simulation(100),
    width=8
).grid(row=0, column=1, padx=5)

tk.Button(
    btn_frame,
    text="1,000",
    command=lambda: run_simulation(1000),
    width=8
).grid(row=0, column=2, padx=5)

tk.Button(
    btn_frame,
    text="10,000",
    command=lambda: run_simulation(10000),
    width=8
).grid(row=0, column=3, padx=5)

# Custom simulation
custom_frame = tk.Frame(root, bg="#f4f6f8")
custom_frame.pack(pady=10)

tk.Label(
    custom_frame,
    text="Custom simulations:",
    bg="#f4f6f8"
).grid(row=0, column=0, padx=5)

entry = tk.Entry(custom_frame, width=10)
entry.grid(row=0, column=1, padx=5)

tk.Button(
    custom_frame,
    text="Run",
    command=simulate_custom,
    width=8
).grid(row=0, column=2, padx=5)

# Output
output_frame = tk.Frame(root, bg="white", bd=2, relief="ridge")
output_frame.pack(padx=20, pady=15, fill="both", expand=True)

result_label = tk.Label(
    output_frame,
    text="",
    font=("Consolas", 10),
    bg="white",
    justify="left",
    padx=10,
    pady=10
)
result_label.pack(anchor="w")

root.mainloop()