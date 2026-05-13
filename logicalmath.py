from div import major_error

def the_logic_part(sum):
    if sum % 2 == 0:
        print(f"{sum} is a Even Number")

    else:
        print(f"{sum} is a Odd Number")

print("Welcome!\n")
value = None
working = True
while working == True:
    try:
        numput = int(input("Please Input a Number: "))
        numput2 = int(input("Please Input a second Number: "))

        print("The Operators: \n1. Add \n2. Subtract \n3. Multiply \n4. Divide \n5. Floor Divide \n6. Modulus \n7. Exponential")
        thechoice = int(input("Now choose a operator: "))

    except ValueError:
        print("ERROR!!! ERROR!!! ERROR!!!: INPUT LOOP FAILURE!!")
        print("WARNING!!: CPU USAGE RISING")
        print("ENABLING SYSTEM LOG")
        major_error()
        working = False
        print("lulz")


    if(thechoice == 1):
         value = numput + numput2
         print(f"{numput} + {numput2} = {value}\n")
         the_logic_part(value)

    elif(thechoice == 2):
        value = numput - numput2
        print(f"{numput} - {numput2} = {value}\n")
        the_logic_part(value)

    elif(thechoice == 3):
        value = numput * numput2
        print(f"{numput} * {numput2} = {value}\n")
        the_logic_part(value)

    elif(thechoice == 4):
        try:
             value = numput / numput2
             print(f"{numput} / {numput2} = {value}\n")
             the_logic_part(value)
      
        except ZeroDivisionError:
             print("ERROR!!! ERROR!!! ERROR!!!: DIVISION FAILURE")
             print("WARNING!!: CPU USAGE RISING")
             print("ENABLING SYSTEM LOG")
             major_error()
             print("lulz")
             working = False

    elif(thechoice == 5):
        try:
             value = numput // numput2
             print(f"{numput} // {numput2} = {value}\n")
             the_logic_part(value)
      
        except ZeroDivisionError:
             print("ERROR!!! ERROR!!! ERROR!!!: DIVISION FAILURE")
             print("WARNING!!: CPU USAGE RISING")
             print("ENABLING SYSTEM LOG")
             major_error()
             print("lulz")
             working = False

    elif(thechoice == 6):
             value = numput % numput2
             print(f"{numput} % {numput2} = {value}\n")
             the_logic_part(value)

    elif(thechoice == 7):
             value = numput ** numput2
             print(f"{numput} ** {numput2} = {value}\n")
             the_logic_part(value)
        
    else:
        print("ERROR: NOT A CHOICE")