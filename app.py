#Select the role 
#1. User
#2. Admin
#3. Exit


#If select role as users       |      If select role as admin
#->enter username              |     ->enter username
#->enter password              |     ->enter password


#If authentication passed then 
#-: For users:-              |          -: For Admin :-
#1.Raise ticket              |       1. Load Ticket data
#2.Track ticket              |       2. View Tickets by priority
#3.Exit                              3. View avg resolution time
#                                    4. View SLA Breaches
#                                    5. Add a User
#                                    6. Exit

# ========================================================= Start From Here =================================================================

from auth import match_pass
from db import add_row_tkt,avg_time
from etl import extract_tkt,load_tkt_data,priority_tkt_data,sla_status
import pandas as pd


# Print when app start
start_menu='''
Select the role
1.User
2.Admin
Choose your Selection: '''

user_menu='''
Select the options
1.Raise Ticket
2.Track Ticket
Choose your Selection: '''

admin_menu='''
Select the options
1. Load Ticket data
2. View Tickets by priority
3. View avg resolution time
4. View SLA Breaches
5. Add a User
Choose your Selection: '''


# For selection of user
def user_select():
    userName=input('Enter the username: ')
    password=input('Enter the password: ')
    auth_result=match_pass(userName,password)
    if(auth_result):
        while(user_input:=input(user_menu))!='3':
            if user_input=='1':
                raise_tkt()
            elif user_input=='2':
                track_tkt()
            else:
                print('Invalid selection !! ')
    else:
        print('Authentication failed :( ')
        
# For selection of admin
def admin_select():
    userName=input('Enter the username: ')
    password=input('Enter the password: ')
    auth_result=match_pass(userName,password)
    if(auth_result):
        while(user_input:=input(admin_menu))!='6':
            if user_input=='1':
                tkt_data()
            elif user_input=='2':
                priority_tkt()
            elif user_input=='3':
                resolution_time()
            elif user_input=='4':
                sla_details()
            else:
                print('Invalid selection !! ')
    else:
        print('Authentication failed :( ')

# For raise ticket
def raise_tkt():
    username=input('Enter your username: ')
    issue_type=input('Enter the Issue (VPN Issue/Network/Laptop Issue/Software Install/Email Issue/Bitlocker): ')
    priority=input('Enter the priority (High/Medium/Low):')
    status=input('Enter the status (Resolved,Open): ')
    
    result=add_row_tkt(username,issue_type,priority,status)
    if(result[0]):
        print('Ticket generated successfully !!')
        print('Please store ticket id for further tracking: ',result[1])
    else:
        print("Ticket can't be generated because ",result[1])

# For Track ticket
def track_tkt():
    tkt_id=int(input('Enter the ticket no: '))
    result=extract_tkt(tkt_id)
   
# For loading ticket data
def tkt_data():
    result=load_tkt_data()
    if not isinstance(result, pd.DataFrame) or result.empty:
        print('No Data Found !!')
    else:
        print(result)

# For loading ticket on the basis of priority
def priority_tkt():
    priority=input("Enter the Priority(High/Medium/Low): ")
    result=priority_tkt_data(priority)
    if not isinstance(result, pd.DataFrame) or result.empty:
        print('No data found !!')
    else:
        print(result)

# For getting avg resolution time
def resolution_time():
    data=avg_time()
    if data:
        print(f'Avg Resolution time: {data} hr')
    else:
        print('Something went wrong')

# For getting sla details
def sla_details():
    sla_status()

while(user_input:=input(start_menu))!="3":
    if user_input=='1':
        user_select()
    elif user_input=='2':
        admin_select()
    elif user_input=='3':
        pass
    else:
        print('Invalid selection !! ')
        