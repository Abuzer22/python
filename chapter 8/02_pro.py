# 2. Write a python program using function to convert Celsius to Fahrenheit.
# c/5 = (f-32)/9

def f_to_c(f):
    return 5*(f-32)/9

def c_to_f(c):
    return (c*9/5)+32

def main():
    while True :
        print("Choose Option to Convert.")
        print("1. Fahrenfeit to Celsius")
        print("2. Celsius to Fahrenheit")
        print("3. Exit.")

        choice = input("Enter 1 or 2 or 3 : ")

        if choice == "1":

            c = float(input("Enter temp in Celsius :  "))
            print(f"Farhrnheit : {c_to_f(c)} F")

        elif choice == "2":
            f = float(input("Enter temprature in Fahrenheit : "))   
            print(f"Celsius : {f_to_c(f)} °C ")

        elif choice == "3":
            print("Exiting...")
            break

        else:
            print("Invalid Input.")

main()
