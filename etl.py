import pandas as pd
from db import trk_tkt,load_tkt,sla_calc
from datetime import datetime


# Extracting the ticket data
ticket_df=pd.read_csv(r'D:\Aman\aman.code\PostgreSQL\GHD_Ticket_Monitor\data\tickets.csv')
username=sorted(ticket_df['user_name'].dropna().unique())

# Convert NaN into None so that sql can store it because for sql None is null else will throw error
ticket_df = ticket_df.astype(object).where(pd.notnull(ticket_df), None)

# Extract ticket details and make it clean for use in app
def extract_tkt(tkt_id):
    data=trk_tkt(tkt_id)
    
    try:
        result=list(data[1])

        # Formatting string date and time
        if result[5]:
            result[5]=result[5].strftime('%d %b %Y, %I:%M %p')

        # Formatting string date and time
        if result[6]:
            result[6]=result[6].strftime('%d %b %Y, %I:%M %p')

        # If we got result printing the details
        if(result):
            print(f"""
    Ticket id   : {result[0]}
    Issue       : {result[2]}
    Status      : {result[4]}
    Created at  : {result[5]}
    Resolved at : {result[6]}
    """)
    except Exception as e:
        print('No data found !!')
        
# For loading the ticket data
def load_tkt_data():
    data=load_tkt()
    df=pd.DataFrame(data,columns=[
    'ticket_id',
    'username',
    'issue_type',
    'priority',
    'status',
    'created_at',
    'resolved_at'
    ])
    df['created_at']=df['created_at'].dt.strftime('%d %b %Y, %I:%M %p')
    df['resolved_at']=df['resolved_at'].dt.strftime('%d %b %Y, %I:%M %p')
    
    df=df.set_index(df['ticket_id'])
    df=df.drop(columns=['ticket_id'])
    return df

# For getting ticket data on the basis of priority
def priority_tkt_data(priority):
    data=load_tkt_data()
    if not isinstance(data, pd.DataFrame) or data.empty:
        print('No data found !!')
    else:
        filter_data=data[data['priority']==priority]
        return filter_data

# For getting SLA status
def sla_status():
    data=sla_calc()
    print(data)
    if data:
        df=pd.DataFrame(data,columns=[
        'ticket_id',
        'issue_type',
        'status',
        'resolved_at',
        'created_at',
        'sla_status'
        ])
        df['created_at']=df['created_at'].dt.strftime('%d %b %Y, %I:%M %p')
        df['resolved_at']=df['resolved_at'].dt.strftime('%d %b %Y, %I:%M %p')
        print(df)