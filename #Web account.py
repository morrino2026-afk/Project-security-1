#Web account

#the other username (create user cannot be the same as the account username under this)
username_h='Huy2006vpsa'

#create username
print('Welcome to page, please create an account: ')

username_c=input('Create your username: ')
password_c=input('Create your password: ')

#check username and password
while True:
    if len(username_c) >= 6 and not any(c.isspace() for c in username_c) and any(c.isupper() for c in username_c) and username_c != username_h:
        if len(password_c) >= 6 and not any(c.isspace() for c in password_c) and any(c.isupper() for c in password_c):
            print ('Account created successfully!')
            print('Please login to your account.')
            username_l=input('Username: ')
            password_l=input('Password: ')
            count=0
            while count < 3:
                if username_l == username_c and password_l == password_c:
                    print('Login successful!')
                    def account (u1):
                        print('Welcome to your account,', u1)
                    print('Do you want to change your password?')
                    #Use while True for change the password, oh fuck my back
                    while True:
                        try:
                            answer=str(input('(y/n): ')).lower()
                        except (EOFError, KeyboardInterrupt):
                            print("Invalid input. Please enter 'y' or 'n'.")
                            break
                        if answer == 'y':
                            new_password=input('Enter your new password: ')
                            while True:
                                if len(new_password) >= 6 and not any(c.isspace() for c in new_password) and any(c.isupper() for c in new_password):
                                    password_c=new_password
                                    print('Password changed successfully!')
                                    break
                                else:
                                    print('Invalid password. Please try again.')
                                    new_password=input('Enter your new password: ')
                        elif answer == 'n':
                            print('Password change canceled.')
                            break
                    break
                #check username and password
                else:
                    print('Invalid username or password. Please try again.')
                    count += 1
                if count >= 3:
                    print('Too many failed attempts. Please try again later.')
            break
#not same username
    elif username_c == username_h:
        print("Username already exists. Please choose a different username.")
        username_c=input('Create your username: ')
#usename create again
    else:
        print("Invalid username. Please try again.")
        username_c=input('Create your username: ')
#sign name -Nghệ nhân code tay-