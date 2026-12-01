"""Отчёты и безопасный ввод."""
import csv

def totals_by_category(expenses):
    totals = {}
    for item in expenses:
        totals[item["category"]] = totals.get(item["category"], 0) + float(item["amount"])
    return totals

def ask_int(prompt, min_value=None, max_value=None):
    while True:
        try:
            value = int(input(prompt))
            if min_value is not None and value < min_value: raise ValueError
            if max_value is not None and value > max_value: raise ValueError
            return value
        except ValueError:
            print("Введите целое число в допустимом диапазоне.")

def average_scores(input_csv, output_csv):
    with open(input_csv, newline="", encoding="utf-8") as source:
        rows = list(csv.DictReader(source))
    results = []
    for row in rows:
        scores = [float(x) for x in row["scores"].split()]
        results.append({"name": row["name"], "average": sum(scores)/len(scores) if scores else 0})
    with open(output_csv, "w", newline="", encoding="utf-8") as target:
        writer = csv.DictWriter(target, fieldnames=["name", "average"])
        writer.writeheader(); writer.writerows(results)
