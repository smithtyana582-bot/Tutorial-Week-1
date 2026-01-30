#Section 1
device_name='ESP 32'
samples = 10
voltage = 3.3
readings = [12,15,9,20]

print (device_name)
print (samples)
print (voltage)
print(readings)

print ()

#Section 2
def battery_status(percent):
    if percent < 0 or percent > 100:
        print ("Invalid percent")
    elif percent < 20:
        print ("LOW BATTERY")
    elif percent <= 80:
        print("OK")
    else :
        print ("FULL")
    
battery_status(10)
battery_status(50)
battery_status(90)
battery_status(120)

print ()

#2
def flag_temps(temps):
    for temp in temps:
        if temp > 37.5:
            print("<temp> -> HIGH")
        else:
            print("<temp> -> OK")

temps = [36.5,37.2,38.1,35.8,39.0]
flag_temps(temps)

print ()

#Section 3
def print_max(readings):
    max_value = readings[0]
    for value in readings:
        if value > max_value:
            max_value = value
    print ("Max reading =", max_value)

readings = [2.9,3.1,3.0,2.8]
print_max(readings)

print()

#Section 4
def print_average(readings):
    total = 0
    for value in readings:
        total += value
    average = total/len (readings)
    print("Average =", average)


readings = [12,15,9,20,14]
print_average(readings)
