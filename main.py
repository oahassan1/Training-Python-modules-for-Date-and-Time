import datetime
# from datetime import date (other method -- more specific)
# from datetime import date, datetime (both date & datetime module))

#list all classes in datetime module
print(dir(datetime))

print(datetime.MAXYEAR)
print(datetime.MINYEAR)

#create a date
order_date = datetime.date(2026, 9, 4)
print(order_date)
print(type(order_date))

print('order_date.day:', order_date.day)
print('order_date.weekday():', order_date.weekday())

print('order_date.month:', order_date.month)
print('order_date.year:', order_date.year)

#=================================

print(datetime.date.today())
#print(date.today()) (can only run this if line 2 is uncommented)

today = datetime.date.today()
print(today)
print(today.year)
print(today.month)
print(today.day)

#=================================

ship_date = datetime.date(2026, 7, 11)
print('ship_date:', ship_date)

#=================================

time_in_transit = today - ship_date
print('time_in_transit:', time_in_transit)

#=================================

dates_list = [

    datetime.date(2026, 9, 4),
    datetime.date(2026, 7, 11),
    datetime.date(2026, 6, 11)
]

print(min(dates_list))
print(max(dates_list))

#=================================

now = datetime.datetime.now()
print(now)
print(type(now))


