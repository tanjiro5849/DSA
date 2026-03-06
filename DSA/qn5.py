import tkinter as tk
from tkinter import ttk
from itertools import combinations

SPOTS = [
    {"name": "Pashupatinath",   "fee": 100, "time": 1.0, "tags": ["temple", "culture", "heritage"]},
    {"name": "Swayambhunath",   "fee": 200, "time": 1.5, "tags": ["temple", "culture", "viewpoint"]},
    {"name": "Garden of Dreams","fee": 150, "time": 1.0, "tags": ["garden", "relaxation", "heritage"]},
    {"name": "Chandragiri Hills","fee": 700, "time": 3.0, "tags": ["viewpoint", "nature", "adventure"]},
    {"name": "Durbar Square",   "fee": 100, "time": 1.0, "tags": ["heritage", "culture", "history"]},
]

def interest_score(spot, interest):
    keywords = interest.lower().split()
    matches = sum(1 for tag in spot["tags"] if any(k in tag for k in keywords))
    return min(matches / len(spot["tags"]), 1.0)

def utility(spot, interest):
    I = interest_score(spot, interest)
    F = spot["fee"] / 100
    T = spot["time"]
    return I / ((1 + F) * (1 + T))

def greedy(spots, max_time, max_budget, interest):
    scored = sorted(spots, key=lambda s: utility(s, interest), reverse=True)
    selected = []
    total_time = 0
    total_fee = 0
    for spot in scored:
        if total_time + spot["time"] <= max_time and total_fee + spot["fee"] <= max_budget:
            selected.append(spot)
            total_time += spot["time"]
            total_fee += spot["fee"]
    return selected, total_time, total_fee

def brute_force(spots, max_time, max_budget, interest):
    best_util = -1
    best_combo = []
    best_time = 0
    best_fee = 0
    for r in range(1, len(spots) + 1):
        for combo in combinations(spots, r):
            t = sum(s["time"] for s in combo)
            f = sum(s["fee"] for s in combo)
            u = sum(utility(s, interest) for s in combo)
            if t <= max_time and f <= max_budget and u > best_util:
                best_util = u
                best_combo = list(combo)
                best_time = t
                best_fee = f
    return best_combo, best_time, best_fee

def run():
    interest = interest_entry.get()
    try:
        max_time = float(time_entry.get())
        max_budget = float(budget_entry.get())
    except ValueError:
        result_text.set("Enter valid numbers for time and budget.")
        return

    g_spots, g_time, g_fee = greedy(SPOTS, max_time, max_budget, interest)
    b_spots, b_time, b_fee = brute_force(SPOTS, max_time, max_budget, interest)

    greedy_out = "\n".join(f"  - {s['name']} (Fee: Rs.{s['fee']}, Time: {s['time']}h)" for s in g_spots)
    brute_out  = "\n".join(f"  - {s['name']} (Fee: Rs.{s['fee']}, Time: {s['time']}h)" for s in b_spots)

    output = (
        f"GREEDY RESULT\n{greedy_out or '  None'}\n"
        f"  Total time: {g_time}h | Total fee: Rs.{g_fee}\n\n"
        f"BRUTE FORCE RESULT\n{brute_out or '  None'}\n"
        f"  Total time: {b_time}h | Total fee: Rs.{b_fee}"
    )
    result_text.set(output)

root = tk.Tk()
root.title("Tourist Spot Optimizer - Kathmandu")
root.geometry("520x520")
root.resizable(False, False)

tk.Label(root, text="Tourist Spot Optimizer", font=("Helvetica", 14, "bold")).pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=5)

tk.Label(frame, text="Interest (e.g. culture, nature):").grid(row=0, column=0, sticky="w", padx=5, pady=4)
interest_entry = tk.Entry(frame, width=25)
interest_entry.insert(0, "culture")
interest_entry.grid(row=0, column=1, padx=5)

tk.Label(frame, text="Max Time (hours):").grid(row=1, column=0, sticky="w", padx=5, pady=4)
time_entry = tk.Entry(frame, width=25)
time_entry.insert(0, "4")
time_entry.grid(row=1, column=1, padx=5)

tk.Label(frame, text="Max Budget (NPR):").grid(row=2, column=0, sticky="w", padx=5, pady=4)
budget_entry = tk.Entry(frame, width=25)
budget_entry.insert(0, "500")
budget_entry.grid(row=2, column=1, padx=5)

tk.Button(root, text="Optimize", command=run, bg="#2e86de", fg="white", width=15).pack(pady=10)

result_text = tk.StringVar()
result_label = tk.Label(root, textvariable=result_text, justify="left", font=("Courier", 9),
                         bg="#f0f0f0", relief="sunken", anchor="nw", wraplength=480)
result_label.pack(padx=10, pady=5, fill="both", expand=True)

root.mainloop()