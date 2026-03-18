from random import sample
from typing import List

def get_numbers_ticket(min_num: int, max_num: int, quantity: int) -> List[int]:

    if not (
        isinstance(min_num, int) and isinstance(max_num, int) and isinstance(quantity, int)
        and min_num >= 1
        and max_num <= 1000
        and min_num <= max_num
        and quantity > 0
        and quantity <= (max_num - min_num + 1)
    ):
        return []

    numbers = sample(range(min_num, max_num + 1), quantity)

    return sorted(numbers)

if __name__ == "__main__":
    print(get_numbers_ticket(1, 49, 6))   
    print(get_numbers_ticket(1, 36, 5))     
    print(get_numbers_ticket(10, 20, 15))   
    print(get_numbers_ticket(5, 5, 1))     
    print(get_numbers_ticket(1, 49, 0))    