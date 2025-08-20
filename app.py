import logging as lg
lg.basicConfig(
    filename="app.log",
    level=lg.DEBUG,
    format="[%(asctime)s-%(levelname)s]-%(message)s"
)
#total operations
operations=(
    "1.balance\n",
    "2.withdraw\n",
    "3.deposit\n",
    "4.transfer\n",
    "5.history\n",
    "6.exit\n"
)
#aocount table
account_table={12345:6789,7822:6789}
#users tables
users_table={12345:["madhav","madhav@123.com",1000],
    7822:["madhavk","madhav7822@.com",2500]}
#transaction table

#check valid user
def valid_user(user_name:int,pin:int):
    lg.debug("user in login page")
    if user_name in account_table:
        if account_table[user_name]==pin:
            lg.info("user successfullyt logedin")
            print("user successfully loggedin")
            return True
        else:
            lg.warning("please check your login deatils")
            print("please check your login deatils")
            return False
    else:
        lg.warning("please check your login details")
        print("please check your login deatils")
        return False
#balance function
def balance(user_name):
    lg.info("user in balance page")
    if user_name in users_table:
       amount=users_table[user_name][2]
       lg.info(f"{user_name}user current balance is{amount}")
       print(f"{user_name}user current balance is{amount}")
    else:
        lg.warning("user not found")
        print("user not found")

#Withdrawl function
def withdraw(user_name):
    lg.info("user_name in withdraw page")
    amount=users_table[user_name][2]
    withdraw_amount=int(input("please enter withdraw amount:"))
    if amount>= withdraw_amount:
        users_table[user_name][2] -= withdraw_amount
        lg.info(f'{withdraw_amount} withdraw successful and current balance is{users_table[user_name][2]}')
        print(f'{withdraw_amount} withdraw successful and current balance is{users_table[user_name][2]}')
    
    else:
        lg.warning("insufficent amount")
        print("insufficent amount")
    
#deposit function
def deposit(user_name):
    lg.info("user in deposit page")
    deposit_amount=int(input("please enter deposit amount:"))
    if user_name in users_table:
        users_table[user_name][2]+= deposit_amount
        lg.info(f'{deposit_amount}deposit sucessful and current balance is{users_table[user_name][2]}')
        print(f'{deposit_amount}deposit sucessful and current balance is{users_table[user_name][2]}')
    else:
        lg.warning("user not found")
        print("user not found")

#transfer function
def transfer(user_name):
    lg.info("user in transfer page")
    receiver_account=int(input("enter receiver account number:"))
    amount=int(input("enter amount:"))
    lg.info(f'receiver account is{receiver_account}and amount is{amount}')
    current_amount=users_table[user_name][2]
    if receiver_account in users_table:
        if current_amount>=amount:
            #amount updation in users table
            users_table[user_name][2]-= current_amount
            users_table[receiver_account][2]+=amount
            lg.info(f'{amount}transfer successfully and current balance is{users_table[user_name][2]}')
            print(f'{amount}transfer successfully and current balance is{users_table[user_name][2]}')
        else:
            lg.warning("insufficient amount")
            print("insufficient amount")
    else:
        lg.warning('f{receiver_account} not found')
        print('f{receiver_account} not found')        

#history function
def history(user_name):
    lg.info("user in history page")
    print("history is in process...")
    pass

#exit function
def exit_fun():
    lg.info("user in exit page")
    print("Successfully exited, thankyou for using codegnan online bank services")
    return True

#choose_operation function
def choose_operation(account_no, choice):
    lg.info("selected operatio is {operations [choice-1]}")
    val = False
    if choice==1:
        balance(user_name=account_no)
    elif choice==2:
        withdraw(user_name=account_no)
    elif choice==3:
        deposit(user_name=account_no)
    elif choice==4:
        transfer(user_name=account_no)
    elif choice==5:
        history(user_name=account_no)
    elif choice ==6:
        exit_fun()
    else:
        print("please select between 1-6")
    if val:
        return val
        
if __name__=="__main__":
    print("welcome to online codegnan Banking")
    lg.info("welcome to online codegnan Banking")
    account_no=int(input("please, enter account number: "))
    pin=int(input("please enter pin number"))
    lg.info(f"userbdetails are{account_no}and {pin}")
    while True:
      if valid_user(user_name=account_no,pin=pin):
        print(*operations)
        lg.info(operations)
        choice=int(input("please select operatoion (1-6):"))
        exit_fun_val=choose_operation(account_no=account_no, choice=choice)
        if exit_fun_val:
            break        
      else:
        lg.warning("user not found, please check with your login details")
        print("user not found, please check with your login details")
        break
