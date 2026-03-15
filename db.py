import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

# Creating Connection with postgresql
def get_connection():
    try:
        conn=psycopg2.connect(
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT")
        )
        return conn
    
    except Exception as e:
        print('Database connection failed !! ',e)
        return None
    
# Establishing the connection
conn=get_connection()
if conn:
    print('Connection established !!')
else:
    print('Connection Failed !!')
    
# Creating Cursor
cursor=conn.cursor()

# Creating User table
def create_user_table(conn,cursor):
    with conn:
        # Creating User table
        cursor.execute(''' CREATE TABLE IF NOT EXISTS users(
                            user_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                            username VARCHAR(20) NOT NULL,
                            role VARCHAR (10) NOT NULL CHECK (role IN ('Admin','User')),
                            password_hash TEXT NOT NULL,
                            created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
                            );''')

# Creating Ticket table
def create_ticket_table(conn,cursor):
    with conn:
        # Creating Ticket table
        cursor.execute(''' CREATE TABLE IF NOT EXISTS tickets_data(
                            ticket_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                            username VARCHAR(20) NOT NULL,
                            issue_type VARCHAR(20) NOT NULL,
                            priority VARCHAR(10) NOT NULL CHECK(priority in ('High','Medium','Low')),
                            status VARCHAR(10) NOT NULL CHECK(status in ('Resolved','Open')),
                            created_at TIMESTAMPTZ,
                            resolved_at TIMESTAMPTZ
                            );''')

# Insert value into ticket table
def insert_tkt_val():
    with conn:
        query='''INSERT INTO tickets_data
                    (username, issue_type, priority, status, created_at, resolved_at)
                    VALUES(%s,%s,%s,%s,%s,%s);'''
        values=ticket_df[['user_name',
                          'issue_type',
                          'priority',
                          'status',
                          'created_at',
                          'resolved_at']].values.tolist()
        cursor.executemany(query,values)

# Insert value into user table
def insert_user_value():
    with conn:
        for index, row in user_and_pass.iterrows():
            cursor.execute('''
                INSERT INTO users(username, role, password_hash)
                VALUES (%s, %s, %s)
            ''', (row['name'], 'User', row['password']))

# Generate Ticket
def add_row_tkt(username,issueType,priority,status):
    with conn: 
        try:
            cursor.execute('''INSERT INTO tickets_data
                            (username,issue_type,priority,status)
                            VALUES (%s,%s,%s,%s)
                            RETURNING ticket_id;
                           ''',(username,issueType,priority,status))
            ticket_id=cursor.fetchone()[0]
            return (True,ticket_id)
        except Exception as e:
            return (False,e)

# Track Ticket
def trk_tkt(tkt_id):
    with conn:
        try:
            cursor.execute('''SELECT * FROM tickets_data
                            WHERE ticket_id=%s;
                           ''',(tkt_id,))
            result=cursor.fetchone()
            return (True,result)
        except Exception as e:
            print('No Ticket Found with ticket id: ',tkt_id)
            return (False,)

# Loading tickets
def load_tkt():
    with conn:
        try:
            cursor.execute('''SELECT * FROM tickets_data;''')
            data=cursor.fetchall()
            return data
        except Exception as e:
            return False
        
# Get Avg resolution time
def avg_time():
    with conn:
        try:
            cursor.execute('''SELECT AVG(EXTRACT(EPOCH FROM (resolved_at - created_at)))/3600 AS avg_resolution_hours
                            FROM tickets_data
                            WHERE status = 'Resolved'
                            AND resolved_at IS NOT NULL;''')
            result=cursor.fetchone()[0]
            result=round(result,2)
            return result
        except Exception as e:
            print(e)
            
# Get SLA details
def sla_calc():
    with conn:
        try:
            cursor.execute('''SELECT 
                                ticket_id,
                                issue_type,
                                status,
                                resolved_at,
                                created_at,
                            CASE 
                                WHEN status='Resolved' AND (created_at - resolved_at) > INTERVAL '24 hours'
                                    THEN 'Breached'
                                WHEN status='Open' AND (NOW() - created_at) > INTERVAL '24 hours'
                                    THEN 'Breached'
                                ELSE 'Within SLA'
                            END AS sla_status
                            FROM tickets_data;''')
            data=cursor.fetchall()
            return data
        except Exception as e:
            print(e)
    
sla_calc()