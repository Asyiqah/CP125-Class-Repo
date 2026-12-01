# Lab 02 Exercise 1: Mall Parking

import math

def time_to_minutes(hours, minutes):
    minutes_parked = ( hours * 60 ) + minutes
    return minutes_parked

def calculate_parking_fee(minutes_parked):
    if minutes_parked <= 15:
        fee = 0
    else:
        extra_hours = math.ceil((minutes_parked - 60) / 60)
        fee = 3 + extra_hours * 2

    if fee > 20:
        fee = 20
    return fee

# Car 1
plate1 = "WXY 1234"

entry_time1 = time_to_minutes(8, 50)
exit_time1 = time_to_minutes(9, 2)

minutes_parked1 = exit_time1 - entry_time1
fee1 = calculate_parking_fee(minutes_parked1)

print(f"{plate1}: {minutes_parked1} min, RM{fee1:.2f}")


# Car 2
plate2 = "BKT 88"

entry_time2 = time_to_minutes(10, 0)
exit_time2 = time_to_minutes(12, 30)

minutes_parked2 = exit_time2 - entry_time2
fee2 = calculate_parking_fee(minutes_parked2)

print(f"{plate2}: {minutes_parked2} min, RM{fee2:.2f}")


# Car 3
plate3 = "SAB 7701"

entry_time3 = time_to_minutes(9, 15)
exit_time3 = time_to_minutes(20, 40)

minutes_parked3 = exit_time3 - entry_time3
fee3 = calculate_parking_fee(minutes_parked3)

print(f"{plate3}: {minutes_parked3} min, RM{fee3:.2f}")
