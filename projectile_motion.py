import math

velocity = float(input("Enter velocity (m/s): "))
angle = float(input("Enter angle (degrees): "))
g = 9.81

angle_radians = math.radians(angle)
vertical_velocity = velocity * math.sin(angle_radians)
maximum_height = (vertical_velocity**2) / (2*g)
time_of_flight = (2*vertical_velocity) / g
range_distance = (velocity**2) * math.sin(2 * angle_radians) / g

print("Maximum Height",round(maximum_height,2), "m")
print("Time of flight =",round(time_of_flight,2), "s")
print("Range = ",round(range_distance, 2), "m")
    

