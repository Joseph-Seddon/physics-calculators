
def force_calculator():
    try:
        mass = float(input( "What is the mass(kg)? "))
    except:
        print("Invalid input")
        return
    try:
        acceleration = float(input( "What is the acceleration(ms^-2)? "))
    except:
        print("Invalid input")
        return
    force = mass * acceleration
    print(" The force is " , force , "N")
    if force > 100:
        print(" High Force ")
    else:
        print(" Low force ")
         
def momentum_calculator():
    try:
        mass = float(input( "What is the mass(kg)? "))
    except:
        print("Invalid input")
        return
    try:
        velocity = float(input(" What is the velocity(m/s)? "))
    except:
        print("Invalid input")
        return
    momentum = mass * velocity
    print (" The momentum is " , momentum , " kgm/s ")

def potential_energy_calculator():
    try:
        mass = float(input(" What is the mass(kg)? "))
    except:
        print("Invalid input")
        return
    g = 9.81
    try:
        height = float(input(" What is the height(m)? "))
    except:
        print("Invalid input")
        return
    potential_energy = mass * g * height
    print(" The potential energy is " , potential_energy , " J ")

def density_calculator():
    try:
        mass = float(input(" What is the mass(kg)? "))
    except:
        print("Invalid input")
        return
    try: 
        volume = float(input( "What is the volume(m^3)? "))
    except:
        print("Invalid input")
        return
    density = mass / volume
    print(" The density is " , density , " kgm^-3 ")
    if density > 1000:
        print(" High density ")
    else:
        print(" Low density ")

def kinetic_energy_calculator():
    try:
        mass = float(input(" What is the mass(kg)? "))
    except:
        print("Invalid input")
        return
    try:
        velocity = float(input(" What is the velocity(m/s)? "))
    except:
        print("Invalid input")
        return
    kinetic_energy = mass * velocity * velocity
    print("The kinetic energy is" , kinetic_energy , "J")

while True:
    
    print(" Physics Calculator ")
    print(" 1. Force" )
    print(" 2. Momentum" )
    print(" 3. Potential Energy" )
    print(" 4. Density" )
    print(" 5. Kinetic Energy" )
    print(" 6. Quit" )
    choice = input(" Choose an option: " )

    if choice == "1": 
        force_calculator()
    elif choice == "2":   
        momentum_calculator()
    elif choice == "3":
        potential_energy_calculator()
    elif choice == "4":
        density_calculator()
    elif choice == "5":
        kinetic_energy_calculator()
    elif choice =="6":
        print("Goodbye")
        break
    else:
        print(" Invalid option" )

                    
       

