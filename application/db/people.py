from datetime import datetime

def get_employees() -> None:
    print(f"Сотрудники получены {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")