DEMAND = {
    6:  {'A': 20, 'B': 15, 'C': 25},
    7:  {'A': 22, 'B': 16, 'C': 28},
    8:  {'A': 25, 'B': 18, 'C': 30},
    9:  {'A': 28, 'B': 20, 'C': 32},
    10: {'A': 30, 'B': 22, 'C': 35},
    17: {'A': 35, 'B': 28, 'C': 40},
    18: {'A': 38, 'B': 30, 'C': 42},
}
SOURCES = [
    {'id': 'S1', 'type': 'Solar',  'cap': 50, 'start': 6,  'end': 18, 'cost': 1.0},
    {'id': 'S2', 'type': 'Hydro',  'cap': 40, 'start': 0,  'end': 24, 'cost': 1.5},
    {'id': 'S3', 'type': 'Diesel', 'cap': 60, 'start': 17, 'end': 23, 'cost': 3.0},
]
TOLERANCE = 0.10
DISTRICTS = ['A', 'B', 'C']

def get_available_sources(hour):
    active = [s for s in SOURCES if s['start'] <= hour < s['end']]
    return sorted(active, key=lambda x: x['cost'])

def allocate_hour(hour, demand_dict):
    sources = get_available_sources(hour)
    alloc = {s['id']: 0.0 for s in SOURCES}
    unmet = demand_dict.copy()
    hour_cost = 0.0
    for src in sources:
        cap = src['cap']
        for district in DISTRICTS:
            if unmet[district] <= 0 or cap <= 0:
                continue
            give = min(unmet[district], cap)
            alloc[src['id']] += give
            unmet[district] -= give
            cap -= give
            hour_cost += give * src['cost']
    for d in DISTRICTS:
        if unmet[d] > demand_dict[d] * TOLERANCE:
            print(f"[WARNING] Hour {hour}, District {d}: shortfall {unmet[d]:.1f} > 10%.")
    return alloc, hour_cost

def run_simulation():
    grand_cost = 0.0
    for hour in sorted(DEMAND.keys()):
        _, cost = allocate_hour(hour, DEMAND[hour])
        grand_cost += cost
    print(f"Total cost: Rs. {grand_cost:.2f}")

if __name__ == "__main__":
    run_simulation()