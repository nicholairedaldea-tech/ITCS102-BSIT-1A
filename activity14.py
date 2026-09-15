age= int(input('Enter your age: '))
is_employed= bool(input('Are you employed? (True/False): '))
credit_score= int(input('Enter your credit score: '))
annual_income= float(input('Enter your annual income: '))
has_collateral= bool(input('Do you have collateral? (True/False): '))

base_rate = 0.0

if age >= 20 and is_employed == True:
    print('You are eligible for a loan')
    if credit_score >= 750:
        print('You have a good credit score')
        if annual_income >= 100000:
            base_rate = 4.5
            print('Your Base Rate is', base_rate)
        else:
            base_rate = 5.0
            print('Your Base Rate is', base_rate)
    elif credit_score <= 600 and credit_score <750:
        print('Your Credit Score is Less Than 750')
        if has_collateral == True:
            print('You have a collateral')
            base_rate = 7.0
            print('Your Base Rate is', base_rate)
        elif annual_income <40000:
            base_rate = 9.0
            print('Your Base Rate is', base_rate)
        else:
            base_rate = 8.0
            print('Your Base Rate is', base_rate)
    elif credit_score < 600:
        print('Rejected: Your Credit Score is Less Than 600')
else:
    print('Your Loan is Rejected')