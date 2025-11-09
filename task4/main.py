from datetime import datetime

now = datetime.now()
print("Current Date:", now.date())
print("Current Time:", now.time())
print("Day of Week:", now.strftime("%A"))
