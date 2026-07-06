def binary_denary():
    binary = input("Binary : ")
    try:
        print("Denary = ", int(binary, 2))
    except ValueError:
        print("Invalid binary number")
    #This converts binary into dinary
def denary_binary():
    try:
        denary = int(input("Denary : "))
        print("Binary = " ,bin(denary)[2:])
    except ValueError:
        print("Invalid denary number")
    #This converts denary into binary
def hex_denary():
    hex_num = input("Hex : ")
    try:
        print("Denary = ", int(hex_num,16))
    except ValueError:
        print("Invalid hexadecimal number")
    #This converts hexadecimal into denary
def denary_hex():
    try:
        denary = int(input("Denary : "))
        print("Hexadecimal = " ,hex(denary)[2:].upper())
    except ValueError:
        print("Invalid denary number")
    #This converts denary into hexadecimal
def hex_binary():
    hex_num = input("Hex : ")
    try:
        print("Binary =" , bin(int(hex_num, 16))[2:])
    except ValueError:
        print("Invalid hexadecimal number")
    #This converts hexadecimal into binary
def binary_hex():
    binary = input("Binary :")
    try:
        print("Hexadecimal =" , hex(int(binary, 2))[2:].upper())
    except ValueError:
        print("Invalid binary number")
    #This converts binary into hexadecimal

while True:
    print("Welcome to the Binary,Denary and Hexdecimal converter")
    print("1.Binary to Denary")
    print("2.Denary to Binary")
    print("3.Hexadecimal to Denary")
    print("4.Denary to Hexadecimal")
    print("5.Hexadecimal to Binary")
    print("6.Binary to Hexadecimal")
    print("7.Exit ")
    #This is to welcome the user and show the menu options
    choice = int(input("Which conversion do you want to do ? : "))
    if choice == 1 :
        binary_denary()
    elif choice == 2 :
        denary_binary()
    elif choice == 3 :
        hex_denary()
    elif choice == 4 :
        denary_hex()
    elif choice == 5 :
        hex_binary()
    elif choice == 6 :
        binary_hex()
    elif choice == 7:
        print("Thank you for using the convertor , Goodbye! " )
        break
    else:
        print("Invalid choice")
        
    
    
