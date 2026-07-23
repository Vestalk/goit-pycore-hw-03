
from datetime import datetime as dt, timedelta as td

DATE_FORMAT = "%Y.%m.%d"

def get_upcoming_birthdays(users: list[dict], date: str = None) -> list[dict]:
    upcoming_birthdays = []
    today = dt.strptime(date, DATE_FORMAT).date() if date else dt.today().date()
    
    for user in users:
        birthday = dt.strptime(user["birthday"], DATE_FORMAT).date()
        birthday_this_year = birthday.replace(year=today.year)

        # If the birthday is within the first days of the year
        if birthday_this_year < today:
            next_year = today.year + 1
            birthday_this_year = birthday_this_year.replace(year = next_year)

        days_until_birthday = (birthday_this_year - today).days
        if 0 <= days_until_birthday and days_until_birthday <= 7:
            
            congratulation_date = birthday_this_year
            weekday = congratulation_date.weekday()
            if weekday == 5:
                congratulation_date += td(days=2)
            elif weekday == 6:
                congratulation_date += td(days=1)

            upcoming_birthdays.append({
                "name": user["name"],
                "congratulation_date": congratulation_date.strftime(DATE_FORMAT)
            })

    return upcoming_birthdays

users = [
    {"name": "John Doe", "birthday": "1985.01.23"},
    {"name": "Jane Smith", "birthday": "1990.01.27"}
]
upcoming_birthdays = get_upcoming_birthdays(users, date = "2024.01.22")
print("Список привітань на цьому тижні:", upcoming_birthdays)

users = [
    {"name": "John Doe", "birthday": "1985.01.06"},
    {"name": "Jane Smith", "birthday": "1990.01.02"}
]
upcoming_birthdays = get_upcoming_birthdays(users, date = "2024.12.28")
print("Список привітань на цьому тижні:", upcoming_birthdays)

users = [
    {"name": "John Doe", "birthday": "1985.07.23"},
    {"name": "Jane Smith", "birthday": "1990.07.27"}
]
upcoming_birthdays = get_upcoming_birthdays(users)
print("Список привітань на цьому тижні:", upcoming_birthdays)


