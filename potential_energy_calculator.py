def PE_calculator():

    g = 9.81
    mass = float(input("What is the mass(Kg)? "))
    height = float(input("What is the height(m)? "))

    PE = mass * g * height

    print ("The potential energy is" , PE , "J")

PE_calculator()
