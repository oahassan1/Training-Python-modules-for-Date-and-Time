from datetime import datetime, time

now = datetime.now()# Get the current date and time
print(now)

today = datetime.today() # Get the current date
print(today)

date_object = datetime(2022, 1, 1) # Create a date object from a specific date
print(date_object)

# Extract individual date and time components
print(now.year)
print(now.month)
print(now.day)
print(now.hour)
print(now.minute)
print(now.second)

#=================================
# “Time” Class in “DateTime” Module
#=================================

now = datetime.now() # Extract time from datetime object
print("Current time is:", now.time())

t = time() # Create empty time object
print('Time', t)

# create time object with attribute names
t1 = time(hour=7, minute=10, second=34)
print("time is:", t1)

# time without attributes names
t2 = time(7, 10, 45)
print("time is:", t2)

# time with microseconds
t3 = time(7, 10, 45, 400437)
print("time is:", t3)


#=================================
# Get Date, Time, and TimeStamp from Datetim
#=================================


dt = datetime.now() # create datetime object
print("Datetime is:", dt)

# Get date, time, and timestamp
print('Date:', dt.date()) 
print('Time:', dt.time())
print('Timestamp:', dt.timestamp())

# Get Attributes
print('Year:', dt.year)
print('Month:', dt.month)
print('Day:', dt.day)
print('Hours:', dt.hour)
print('Minutes:', dt.minute)
print('Seconds:', dt.second)
print('Microseconds:', dt.microsecond)

print(
    
    datetime.now().isoformat(),
    datetime.now()
)

#==========================
# Convert a Current Date and Time to the Different String Formats
#==========================

current_Date = datetime.now()
print('Current Date:', current_Date)

# convert to string and print in different formats
# Represent Dates in numerical format
print("dd-mm-yyyy HH:MM:SS:", current_Date.strftime("%d-%m-%y %H:%M:%S"))
print("dd-mm-yyyy:", current_Date.strftime("%d-%m-%Y"))
print("dd-mm-yy Format:", current_Date.strftime("%d-%m-%y"))

year = current_Date.strftime("%Y")
print("year:", year)

month = current_Date.strftime("%m")
print("month:", month)

day = current_Date.strftime("%d")
print("day:", day)

time = current_Date.strftime("%H:%M:%S")
print("time:", time)

date_time = current_Date.strftime("%m/%d/%Y, %H:%M:%S")

print("date and time:",date_time)
type(date_time)

print('==========================')

# Represent Dates in full textual format
print("dd-MonthName-yyyy:", current_Date.strftime("%d-%B-%Y"))
print("DayName-dd-MonthName-yyyy:", current_Date.strftime("%A,%d %B, %Y"))
# Represent dates in short textual format
print("dd-MonthName-yyyy:", current_Date.strftime("%d-%b-%Y"))
print("DDD-dd-MMM-yyyy:", current_Date.strftime("%a,%d %b, %Y"))
