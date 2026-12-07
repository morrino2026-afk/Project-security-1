#basic of account security
print('Hello, would you like to creat a account for sign in login?')
while True:
    try:
        y_n = input('y/n: ').strip().lower()
    except (EOFError, KeyboardInterrupt):
        print('ERROR')
        break
    if y_n == 'y':
        print('Nice! Please follow to those step.')
        print('LOGIN')
        while True:
            creat_u = input('''Creat a username (at least 6 characters, no space and
        upper 1 uppercase letter): ''')
            if len(creat_u) >= 6 and not any(c.isspace() for c in creat_u) and any(c.isupper() for c in creat_u):
                break
            print('Invalid username. Please try again.')
#buồn ỉa vãi lồnnnnn
        while True:
            creat_p = input('''Creat a password (at least 8 characters, no space,
        need upper 1 uppercase letter and 1 spcial character): ''')
            if len(creat_p) < 8 or any(c.isspace() for c in creat_p) or not any(c.isupper() for c in creat_p) or not any(c in '!@#$%^&*()-+' for c in creat_p):
                print('Invalid password. Please try again.')
                continue
            conferm_p = input('Confirm your password: ')
            if creat_p != conferm_p:
                print('Passwords do not match. Please try again.')
                continue
            break
        print('Account created successfully!')
        print('Login again.')
        count = 0 #khúc này nghĩa là khi tạo xong là phải xác nhận lại. dùng == và != để check thì dễ rồi. count đếm số lần nhập sai, sai >= 3 là sai quá 3 lần là khỏi nhập
        while count < 3:
            login_u = input('Username: ')
            login_p = input('Password: ')
            if login_u == creat_u and login_p == creat_p:
                print('Login successful!')
                break
            else:
                print('Invalid username or password. Please try again.')
                count += 1
        if count >= 3:
            print('Try later')
        break
    elif y_n == 'n':
        print('Sorry, you need a account if want to use.')
        break
    print('Please use "y" or "n" only.')