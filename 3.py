import re
from typing import Optional

def normalize_phone(phone: str) -> Optional[str]:

    if not isinstance(phone, str) or not phone.strip():
        return None
    cleaned = re.sub(r'[^0-9+]', '', phone.strip())
    if cleaned.count('+') > 1:
        cleaned = '+' + cleaned.replace('+', '', 1)
    cleaned = re.sub(r'^\++', '+', cleaned)
    if not cleaned:
        return None
    if cleaned.startswith('+'):
        pass
    elif cleaned.startswith('380'):
        cleaned = '+' + cleaned
    else:
        cleaned = '+38' + cleaned.lstrip('0') 
    digits = cleaned.lstrip('+')
    if not digits.isdigit() or len(digits) < 9:
        return None
    return cleaned

if __name__ == "__main__":
    test_numbers = [
        "    +38(050)123-32-34",
        "     0503451234",
        "(050)8889900",
        "38050-111-22-22",
        "38050 111 22 11   ",
        "+380 44 123 4567",
        "380501234567",
        "067\\t123 4567",
        "(095) 234-5678\\n",
        "   ",
        "+38050123abc",
    ]

    normalized = [normalize_phone(num) for num in test_numbers]
    print("Нормалізовані номери:")
    for orig, norm in zip(test_numbers, normalized):
        print(f"{orig:25} → {norm}")