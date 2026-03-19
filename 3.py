import re
from typing import Optional

# Функція для нормалізації телефонного номера
# Вона приймає рядок і повертає нормалізований номер або None, якщо вхід некоректний
def normalize_phone(phone: str) -> Optional[str]:
    if not isinstance(phone, str) or not phone.strip():
        return None

    # 1. Залишаємо тільки цифри та один +
    cleaned = re.sub(r'[^0-9+]', '', phone.strip())

    # 2. Якщо кілька +, беремо тільки перший
    if cleaned.count('+') > 1:
        cleaned = '+' + cleaned.replace('+', '')

    # 3. Прибираємо зайві + на початку
    cleaned = re.sub(r'^\++', '+', cleaned)

    if not cleaned:
        return None

    # 4. Логіка нормалізації для українських номерів
    if cleaned.startswith('+'):
        # вже є міжнародний код — залишаємо
        pass
    elif cleaned.startswith('380'):
        # є 380... → додаємо лише +
        cleaned = '+' + cleaned
    else:
        # немає коду або починається з 0 → додаємо +38
        # НЕ видаляємо початковий 0!
        cleaned = '+38' + cleaned

    # 5. Фінальна перевірка
    digits = cleaned.lstrip('+')
    if not digits.isdigit() or len(digits) != 12:
        return None  # або можна повернути cleaned, якщо хочеш бути менш строгим

    return cleaned
# Тестування функції
if __name__ == "__main__":
    test_cases = [
        "067\\t123 4567",
        "(095) 123-4567\\n",
        "     0501234567",
        "(050)1234567",
        "+38(050)123-45-67",
        "380671234567",
        "050-123-45-67",
        "   067 123 45 67   ",
        "38050 111 22 11   ",
        "    +38(050)123-32-34",
        "(050)8889900",
        "0671234567abc",          # некоректний
        "",                       # порожній
        "   ",                    # пробіли
    ]

    print("Вхідний номер".ljust(30) + "→ Нормалізований")
    print("-" * 60)
    for test in test_cases:
        result = normalize_phone(test)
        print(f"{test!r:<30} → {result}")