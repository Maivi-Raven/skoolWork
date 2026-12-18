import datetime

date_input = input("Input date in ISO format (YYYY-MM-DD): ").strip()
date_input = date_input.splitlines()[-1].strip()
int_date = datetime.date.fromisoformat(date_input)

day = int_date.weekday()
print("Weekday: ")
match day:
  case 1:
    print("Monday")
  case 2:
    print("Tuesday")
  case 3:
    print("Wednesday")
  case 4:
    print("Thursday")
  case 5:
    print("Friday")
  case 6:
    print("Saturday")
  case 7:
    print("Sunday")