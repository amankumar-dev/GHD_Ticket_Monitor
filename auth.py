import secrets
import string
import bcrypt
from etl import username
import pandas as pd
from db import conn,cursor



# Generate password normally with random string
def password_generator():
    # Create string with number and digits
    characters=string.ascii_letters+string.digits

    # Choose randomly of length 8
    password=''.join(secrets.choice(characters) for i in range(8))

    # Convert string into bytes
    password_bytes=password.encode('utf-8')

    # Generate hashed password
    password_hash=bcrypt.hashpw(password_bytes,bcrypt.gensalt())

    # Convert byte into hash_string again to store in db
    final_password=password_hash.decode('utf-8')
    return final_password

# Generate password for users
list_of_password=[]
def temp_generator():
    for user in username:
        password=user
        password_bytes=password.encode('utf-8')
        password_hash=bcrypt.hashpw(password_bytes,bcrypt.gensalt())
        final_password=password_hash.decode('utf-8')
        list_of_password.append(final_password)    
temp_generator()

# Convert password and users into df
user_and_pass=pd.DataFrame({
    'name':username,
    'password':list_of_password
})

# Get password from db.
def get_pass(username):
    with conn:
        try:  
            cursor.execute('''SELECT password_hash FROM users
                                WHERE username=%s;
                           ''',(username,))
            result=cursor.fetchall()
            return result[0][0]
        
        except Exception as e:
            print('No user found !!',e)
            return False

# Match password 
def match_pass(username,password):
    hash_pass=get_pass(username)
    if(hash_pass):
        hash_pass=hash_pass.encode('utf-8')
        if(bcrypt.checkpw(password.encode('utf-8'),hash_pass)):
            print('Login successfully !!')
            return True
        else:
            print('Incorrect Password !!')
            return False
    else:
        print('No password found')
        return False   
    