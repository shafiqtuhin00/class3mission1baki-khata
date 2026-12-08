# Grocery Store Due Ledger

def add_due(khata, name, amount):
    if amount <= 0:
        return "Amount must be greater than 0"
    khata[name] = khata.get(name, 0) + amount
    return khata[name]

def pay(khata, name, amount=None):
    if name not in khata:
        return None
    due = khata[name]
    if amount is None:
        amount = due
    if amount > due:
        del khata[name]
        return amount - due          # change to return
    khata[name] = due - amount
    if khata[name] == 0:
        del khata[name]              # fully paid → remove
    return 0

def total_due(khata):
    return sum(khata.values())

def report(khata):
    print("=" * 30)
    if not khata:
        print("No debtors — all clear!")
    else:
        for name, amount in khata.items():
            print(f"  {name}: ৳{amount}")
        print("-" * 30)
        print(f"  Total due: ৳{total_due(khata)}")
    print("=" * 30)


# ---- Usage ----
khata = {}                    # create new ledger

add_due(khata, "Rahim", 500)
add_due(khata, "Karim", 1200)
add_due(khata, "Rahim", 300)  # adds to Rahim's due → 800
add_due(khata, "Sumi", 450)
report(khata)                 # shows all dues

pay(khata, "Karim", 700)      # partial pay → Karim due 500
pay(khata, "Sumi")            # full pay → Sumi removed
pay(khata, "Rahim", 1000)     # overpay → returns 200, Rahim removed

report(khata)                 # only Karim: 500

pay(khata, "Karim", 500)      # Karim fully paid → removed
report(khata)                 # "No debtors — all clear!"