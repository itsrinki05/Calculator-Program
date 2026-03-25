#  The calculator project

from cal_art import calculator
print(calculator)


def add(n1,n2):
    return n1 + n2

def subtract(n1 ,n2):
    return n1 - n2

def multiply(n1,n2):
    return n1*n2

def divide(n1,n2):
    return n1 / n2

operation = {
    "+" : add,
    "-" : subtract,
    "*" : multiply,
    "/" : divide
}
def calculator1():
    should_accumulate = True
    num1 = float(input("What's the first number?: "))
    
    while should_accumulate:

        for symbole in operation:
            print(symbole)
        chosen_opr = input("Pick an operation :")
        num2 = float(input("What's the second number?: "))   

        answer = operation[chosen_opr](num1,num2)
        print(f"{num1} {chosen_opr} {num2} = {answer}")


        choice = input(f"Type 'yes' to continue calculating with {answer} or type 'n' to start a new calculation : ")
        if choice =='y':
            num1 = answer
        else:
            should_accumulate = False
            print("\n" *25)
            calculator1()
            
calculator1()                
