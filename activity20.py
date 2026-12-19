import getpass
is_logi = False

while is_login == False:
    username= input('Enter Username: ')
    password= getpass.getpass('Enter Password: ')

    if username == 'coolaiqt' and password == '12345':
        print('Access Granted')
        is_login = True
    else:
        print('Access Denied')
        is_login= False