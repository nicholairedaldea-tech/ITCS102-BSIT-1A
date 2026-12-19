#while loop
is_student=True
while is_student == True:
    is_student= bool(input('Are you a Student?[True/False]'))

    if is_student == True:
        print('Continue')
        continue
    else:
        break