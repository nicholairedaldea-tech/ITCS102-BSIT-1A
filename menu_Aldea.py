#ITCS102 Interactive Menu Program

def print_statement():
    while True:
        print('\n--Print Statement--')
        print('1. What is Print Statement')
        print('2. How does Print works')
        print('3. Example of print')
        print('0. Back to Main Menu')

        choice= input('\nEnter your choice: ')

        if choice == '1':
            print('\n=======================================================================')
            print('A print statement displays text or other output in the terminal or on the screen. \nIt allows you to show text, numbers, or the results of calculations in the terminal.')
            print('=======================================================================')
        elif choice == '2':
            print('\n=======================================================================')
            print('In Python, the print functions works by using the the command print() \nwhere anything in the parenthesis could be printed.')
            print('=======================================================================')
        elif choice == '3':
            print('\n=======================================================================')
            print('Example:')
            print('Input: \nprint("Hello, World")')
            print('\nOutput: \nHello, World')
            print('=======================================================================')
        elif choice == '0':
            return
        else:
            print('Invalid Choice')

        input('\nPress Enter to return to the submenu...')


def variables_menu():
    while True:
        print('\n--Variables--')
        print('1. What is variables')
        print('2. How does variables work')
        print('3. Example of variables')
        print('0. Back to Main Menu')

        choice = input('\nEnter your choice: ')

        if choice == '1':
            print('\n=======================================================================')
            print('In Python, variables are containers that store data or information. \nYou can think of them as boxes where you put values so you can use them later in your program.')
            print('=======================================================================')
        elif choice == '2':
            print('\n=======================================================================')
            print('Variables in Python work by storing information that your program can use, access, and change whenever needed. \nValues can be stored in a variable by using equal(=) sign.')
            print('=======================================================================')
        elif choice == '3':
            print('\n=======================================================================')
            print('Example of Variable:')
            print('name="Nicholai"')
            print('age=18')
            print('In this examples, the variable name stores string value. \nOn the other hand, the variable age stores integer value.')
            print('=======================================================================')
        elif choice == '0':
            return
        else:
            print('Invalid Choice')

        input('\nPress Enter to return to the submenu...')

def operators_menu():
    while True:
        print('\n--Operators--')
        print('1. What is operators')
        print('2. What are the types of operator')
        print('3. What is the function of each operator')
        print('4. Example of uses of operator')
        print('0. Back to Main Menu')

        choice = input('\nEnter your choice: ')

        if choice == '1':
            print('\n=======================================================================')
            print('In python, operators are symbols like +, -, /, etc. that is used to perform operations on values and variables. ')
            print('=======================================================================')
        elif choice =='2':
            print('\n=======================================================================')
            print('There are several types of operators in pyhton, the basics includes Arithmetic, Comparison, Logical, and Assignment operators.')
            print('=======================================================================')
        elif choice == '3':
            print('\n=======================================================================')
            print('Each type of operator has its own functions. Arithmetic operators (+,-,*,/) are used to perform basic mathematical calculations such as addition, substraction, multiplication, and division. Additionally, Comparison Operators (==, !=, >, <) are used to compare two values that checks whether it is true or false. Furthermore, Logical Operator (and, or, not) is used to combine two or more conditions. Lastly, Assignment Operator (=, +=, -=) is used to assign and update the value of a specific variable.')
            print('=======================================================================')
        elif choice == '4':
            print('\n=======================================================================')
            print('Example of Uses of Operator:')
            print('Arithmetic Operator')
            print('num1= 5')
            print('num2= 5')
            print('print(num1 + num2)')
            print('Output: 10')
            print('\nComparison Operator')
            print('num1= 5')
            print('num2= 5')
            print('print(num1 == num2)')
            print('Output: True')
            print('\nLogical Operator')
            print('age= 18')
            print('print(age > 17 and age < 20)')
            print('Output: True')
            print('\nAssignment Operator')
            print('age= 18')
            print('print(age)')
            print('Output: 18')
            print('=======================================================================')
        elif choice == '0':
            return
        else:
            print('Invalid Choice')

        input('\nPress Enter to return to the submenu...')


def conditionals_menu():
    while True:
        print('\n--Conditionals--')
        print('1. What is Conditionals')
        print('2. What are the type of Conditions in pyhton')
        print('3. Example of uses of conditions')
        print('0. Back to Main Menu')

        choice = input('\nEnter your choice: ')

        if choice == '1':
            print('\n=======================================================================')
            print('In python, conditionals are if, elif, and else statement that lets your program to choose which code to run based on whether a condition is true or falase')
            print('=======================================================================')
        elif choice == '2':
            print('\n=======================================================================')
            print('There are three different types of cindion in python, if, elif, and else conditions/statement. The if statement runs a block only when the condition is true. if-else or elif statement provides an alternative if the if statement is not met. Lastly, else statement when both if and elif are false.')
            print('=======================================================================')
        elif choice == '3':
            print('\n=======================================================================')
            print('Example of Uses of Condtions')
            print('if statement:')
            print('age = 18')
            print('if age >= 18:')
            print('\tprint(You are an adult!)')
            print('Output: You are an adult!')
            print('\nelif statement:')
            print('grade = 85')
            print('if grdade >= 90')
            print('\tprint("Excellent")')
            print('elif grade >= 80:')
            print('\tprint("Very Good")')
            print('Output: Very Good')
            print('\nelse statement:')
            print('grade = 70')
            print('if grdade >= 90')
            print('\tprint("Excellent")')
            print('elif grade >= 80:')
            print('\tprint("Very Good")')
            print('else:')
            print('\tprint("Needs Improvement")')
            print('Output: Needs Improvement')
            print('=======================================================================')
        elif choice == '0':
            return
        else:
            print('Invalid Choice')

        input('\nPress Enter to return to the submenu...')


def loops_menu():
    while True:
        print('\n--Loops--')
        print('1. What is Loop in python')
        print('2. What are the types of Loop')
        print('3. Example of Loop')
        print('0. Back to Main Menu')

        choice = input('\nEnter your choice: ')

        if choice =='1':
            print('\n=======================================================================')
            print('A loop in Python is a programming structure that allows you to execute a block of code repeatedly without writing the same code over and over again.')
            print('=======================================================================')
        elif choice == '2':
            print('\n=======================================================================')
            print('There are two types of loop in python, for loop and while loop. A for loop repeats a block of code for each item in a sequence or a specific number of times. On the other hand, the while loop repeats a block of code as long as a given condition is true.')
            print('=======================================================================')
        elif choice == '3':
            print('\n=======================================================================')
            print('Example of Loop:')
            print('for Loop')
            print('for i in range (5):')
            print('\tprint("Hello WOrld")')
            print('Output:')
            print('Hello World')
            print('Hello World')
            print('Hello World')
            print('Hello World')
            print('Hello World')
            print('\nwhile loop')
            print('count = 1')
            print('while count <= 5:')
            print('\tprint(count)')
            print('\tcount += 1')
            print('Output:')
            print('1')
            print('2')
            print('3')
            print('4')
            print('5')
            print('=======================================================================')
        elif choice == '0':
            return
        else:
            print('Invalid Choice')

        input('\nPress Enter to return to the submenu...')


def lists_menu():
    while True:
        print('\n--Lists--')
        print('1. What is Lists')
        print('2. What is the function of lists')
        print('3. Example of Lists')
        print('0. Back to Main Menu')

        choice = input('\nEnter your choice: ')

        if choice == '1':
            print('\n=======================================================================')
            print('In python, lists is a data structure used to store multiple values in a single variable. You can create a list by using square brackets[]. Each item in the box has its own index value that starts at 0. You can print an item from the list by calling out the index value of the specific item you want to print')
            print('=======================================================================')
        elif choice == '2':
            print('\n=======================================================================')
            print('The main function of a lists is to store and organize multiple values in a single variable. It makes it easier to access and manage data.')
            print('=======================================================================')
        elif choice == '3':
            print('\n=======================================================================')
            print('Example of lists:')
            print('fruits=["Apple", "Banana", "Orange"]')
            print('print(fruits)')
            print('Output: Apple, Banana, Orange')
            print('\nOther Example:')
            print('fruits=["Apple", "Banana", "Orange"]')
            print('print(fruits(0))')
            print('print(fruits(1))')
            print('print(fruits(2))')
            print('Output: ')
            print('Apple')
            print('Banana')
            print('Orange')
            print('=======================================================================')
        elif choice == '0':
            return
        else: 
            print('Invalid Choice')

        input('\nPress Enter to return to the submenu...')

def functions_menu():
    while True:
        print('\n--Functions--')
        print('1. What is Function')
        print('2. What are the types of Function')
        print('3. Example of each type of Function')
        print('0. Back to Main Menu')

        choice = input('\nEnter your choice: ')

        if choice == '1':
            print('\n=======================================================================')
            print('A function in Python is a reusable block of code that performs a specific task. It allows you to organize your code and avoid writing the same code repeatedly.')
            print('=======================================================================')
        elif choice == '2':
            print('\n=======================================================================')
            print('There are two basic type of function in python, these includes Built-in Function and User-defined Function. Built-in Funtion are functions that are already available in python. You can use it without creating your own function. On the other hand, Used-defined Function are functions created by the programmer using the def keyword to perform a specifc task.')
            print('=======================================================================')
        elif choice =='3':
            print('\n=======================================================================')
            print('Example of Each Type of Function:')
            print('Built-in Function')
            print('print()')
            print('len()')
            print('int()')
            print('str()')
            print('\nUser-defined Function')
            print('def add():')
            print('\tnum1=5')
            print('\tnum2=10')
            print('\tprint(num1+num2)')
            print('add()')
            print('=======================================================================')
        elif choice =='0':
            return
        else:
            print('Invalid Choice')

        input('\nPress Enter to return to the submenu...')


def code_runner_menu():
    namespace = {}

    print('\n--Run Your Own Python Code--')

    while True:
        print('\nEnter code below. Type RUN on its own line to run it.')
        print('Type "end" on an empty prompt to return to the main menu.')
        lines = []

        while True:
            line = input('... ')

            if line == 'end' and not lines:
                return
            if line == 'RUN':
                break

            lines.append(line)

        code = '\n'.join(lines)
        if not code.strip():
            continue

        try:
            exec(compile(code, '<user code>', 'exec'), namespace)
        except Exception as error:
            print(f'{type(error).__name__}: {error}')



def main_menu():
    while True:
        print('-----------------------------------------')
        print('\tPython Interactive Menu')
        print('-----------------------------------------')

        print('Choose the topic that you want to learn:')
        print('1. Print Statement')
        print('2. Variables')
        print('3. Operators')
        print('4. Conditionals')
        print('5. Loops')
        print('6. Lists')
        print('7. Functions')
        print('8.Run your own python code')
        print('0. Exit')

        choice= input('Enter the topic you want to learn: ')

        if choice == '1':
            print_statement()
        elif choice == '2':
            variables_menu()
        elif choice == '3':
            operators_menu()
        elif choice == '4':
            conditionals_menu()
        elif choice == '5':
            loops_menu()
        elif choice == '6':
            lists_menu()
        elif choice == '7':
            functions_menu()
        elif choice == '8':
            code_runner_menu()
        elif choice == '0':
            print('Thank you for using the python menu program!')
            break
        else:
            print('Invalid Choice. Only refer from the numbers on the menu.')
            
       # input("\nPress Enter to return to the main menu...")




if __name__ == "__main__":
    main_menu()