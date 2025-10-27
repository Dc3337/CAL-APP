from cal_fun import add, subtract, division 
from mul import multiply
from area import cal_area
def main():
    print('Welcome to the main function!')
    print("""
          
          \nSelect the function from the given options
          1.Add
          2. Subtract   
          3. multiply
          4. division
    """)
    
    user_input = input("select Function")
    
    a = int(input("Enter first number: "))      
    b = int(input("Enter second number: "))
    
    if user_input == '1':
        result = add(a,b)
        print(f"The sum of {a} and {b} is {result}")
    elif user_input == '2':
        result = subtract(a,b)
        print(f"The difference between {a} and {b} is {result}")
    elif user_input == '3':
        result = multiply(a , b)
        print(f"The product of {a} and {b} is {result}")
    elif user_input == '4':
        result = division(a , b)
        print(f"The division of {a} by {b} is {result}")
    else:
        print("Invalid input. Please select a valid option.")           
        
    print("End of the program.")    

if __name__ == "__main__":
    main()