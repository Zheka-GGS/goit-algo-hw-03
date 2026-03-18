from datetime import datetime

def get_days_from_today(date: str) -> int:
    try:
        # Перетворюємо рядок у об'єкт datetime (ігноруємо час)
        target_date = datetime.strptime(date, '%Y-%m-%d').date()
        
        # Поточна дата (без часу)
        today = datetime.today().date()
        
        # Різниця в днях
        delta = target_date - today
        return delta.days
        
    except ValueError as e:
        raise ValueError(f"Некоректний формат дати або неіснуюча дата: '{date}'. "
                         "Очікується формат 'РРРР-ММ-ДД'") from e


if __name__ == "__main__":
    print(get_days_from_today("2021-10-09"))         
    print(get_days_from_today("2025-12-31"))          
    print(get_days_from_today("2020-01-01"))         