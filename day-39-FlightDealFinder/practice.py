from datetime import datetime, timedelta

tomorrow = datetime.now() + timedelta(days=1)
six_months_from_today = datetime.now() + timedelta(days=(6 * 30.5))
tomorrow_formatted = tomorrow.strftime("%Y-%m-%d")
six_month_formatted = six_months_from_today.strftime("%Y-%m-%d")
print(tomorrow_formatted)
print(six_month_formatted)