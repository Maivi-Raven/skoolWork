import datetime
import pytz

tz = pytz.timezone('Europe/Stockholm')
now = datetime.datetime.now(tz).date()
graduation = datetime.date.fromisoformat("2027-05-11")

time_until_graduation = graduation - now
print("T -", time_until_graduation.days, "days to graduation.")