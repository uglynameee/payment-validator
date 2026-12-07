import re

def check_bik(value):
    return re.fullmatch(r"[0-9]{9}", value.strip()) is not None

def check_account(value):
    return re.fullmatch(r"[0-9]{20}", value.strip()) is not None

from decimal import Decimal

def normalize_amount(value):
    text = value.strip().replace(",", ".")
    if not re.fullmatch(r"[0-9]+(?:\.[0-9]{1,2})?", text):
        return None
    amount = Decimal(text)
    return format(amount, ".2f") if amount > 0 else None

def normalize_purpose(value):
    result = " ".join(value.split())
    return result if 1 <= len(result) <= 140 else None

def main():
    bik = input("БИК: ")
    account = input("Номер счёта: ")
    amount = input("Сумма: ")
    purpose = input("Назначение платежа: ")
    results = {
        "БИК": "OK" if check_bik(bik) else "Ошибка формата",
        "Счёт": "OK" if check_account(account) else "Ошибка формата",
        "Сумма": normalize_amount(amount) or "Ошибка формата",
        "Назначение": normalize_purpose(purpose) or "Ошибка формата",
    }
    for label, result in results.items():
        print(f"{label}: {result}")

if __name__ == "__main__":
    main()
