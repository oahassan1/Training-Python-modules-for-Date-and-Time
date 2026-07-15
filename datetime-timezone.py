import pytz
from datetime import datetime

current_datetime = datetime.now()
print("Current Date and Time:", current_datetime)

print(pytz.all_timezones)

local_timezone = pytz.timezone('America/New_York')
# local_timezone = pytz.timezone('pacific/Auckland')
localized_time = current_datetime.astimezone(local_timezone)
print("Local Time (New York):", localized_time)
