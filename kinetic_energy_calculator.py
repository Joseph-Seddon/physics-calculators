mass = float(input("What is the mass(kg)? "))
velocity = float(input("What is the velocity(m/s)? "))

KE = 0.5 * mass * velocity * velocity

print(" The kinetic energy is", KE , "J")

if KE > 100:  
    print("High energy")
else:
    print("Low energy")
                 
