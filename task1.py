from datetime import datetime as dt

def get_days_from_today(date: str) -> int:
    try:
        now = dt.today()
        inputDate = dt.strptime(date, "%Y-%m-%d")
        return now.toordinal() - inputDate.toordinal()
    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")
        return None

print(get_days_from_today("2021-10-09"))
print(get_days_from_today("20-06-01"))