mass = float(input("What is the mass(kg)? "))
volume = float(input("What is the volume(m^3)? "))

density = mass/volume

print("The density is" , density , "kg/m^3")

if density > 1000 :
    print("High density")

else:
    print("Low density")
