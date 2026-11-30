def calculate_force():
    
    mass = float(input("What is the mass(kg)? "))
    acceleration = float(input("What is the acceleration(m/s^2)? "))

    force = mass * acceleration

    print("The force is" , force , "N")

calculate_force()

