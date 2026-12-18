import json
from math import floor


def parse_line(line):
    parts = line.strip().split(",")
    if len(parts) != 2:
        raise ValueError("expected 2 values")

    material = parts[0].strip().lower()
    kg_str = parts[1].strip()

    if not kg_str.isdigit():
        raise ValueError("kg must be a whole number")

    kg = int(kg_str)
    if kg < 1 or kg > 100:
        raise ValueError("kg must be from 1 to 100")

    return (material, kg)


def coupons_earned(kg):
    return floor(kg / 10)


def load_totals(filename):
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}


totals = load_totals("totals.json")

lines = []
found = True

try:
    with open("today.csv", "r") as file:
        file.readline()
        for line in file:
            lines.append(line)
except FileNotFoundError:
    print("File today.csv not found")
    found = False

if found:
    accepted = 0
    rejected = 0
    today_kg = 0
    errors = []

    for line_num, line in enumerate(lines, start=2):
        if line.strip() == "":
            continue

        try:
            material, kg = parse_line(line)
            totals[material] = totals.get(material, 0) + kg
            today_kg += kg
            accepted += 1
        except ValueError as error:
            rejected += 1
            errors.append(f"line {line_num}: {error}")

    with open("errors.txt", "w") as file:
        for err in errors:
            file.write(f"{err}\n")

    with open("totals.json", "w") as file:
        json.dump(totals, file, indent=2)

    with open("history.txt", "a") as file:
        file.write(f"{accepted} accepted, {rejected} rejected, {today_kg} kg\n")

    print(f"Accepted deliveries: {accepted}")
    print(f"Rejected deliveries: {rejected}")
    print(f"Kilograms today: {today_kg}")
    print(f"Coupons earned: {coupons_earned(today_kg)}")

    if not totals:
        print("Totals: none")
    else:
        print("Totals:")
        top_material = None
        top_kg = -1
        for material, kg in totals.items():
            print(f"  {material}: {kg}")
            if kg > top_kg:
                top_kg = kg
                top_material = material
        print(f"Top material: {top_material} ({top_kg} kg)")