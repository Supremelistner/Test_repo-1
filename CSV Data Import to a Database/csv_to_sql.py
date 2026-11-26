# importing pandas to read csv file and sqlalchemy to connect to database and perform operations
import pandas as pd
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String,insert, text


def into_database():
    '''creating a database engine to connect to a SQLite database named "my_database.db"'''
    engine = create_engine('sqlite:///CSV Data Import to a Database//user.db')

    #creating a table named 'user_info' with columns for id, Name, Age, City, Email, and Phone
    metadata=MetaData()
    user_info=Table('user_info',metadata,
                    Column('id',Integer,primary_key=True),
                    Column('Name',String),
                    Column('Age',Integer),
                    Column('City',String),
                    Column('Email',String),
                    Column('Phone',String))
    metadata.create_all(engine)
    return engine,user_info


def insert_data_from_csv(path,engine):
    '''reading data from a CSV file named 'test_user_data.csv' into a pandas DataFrame'''
    df = pd.read_csv(path)
    df.to_sql('user_info', con=engine, if_exists='append', index=False)


def print_data(db,engine):
    '''retrieving and printing all records from the 'user_info' table in the database TO CHECK IF DATA IS INSERTED'''
    with engine.connect() as conn:
        result = conn.execute(text("SELECT * FROM " + db))
        
        for row in result:      
            print(row._mapping) 
            
def main():
    # calling the function to create the database and table
    engine,user_info=into_database()
    
    # specifying the path to the CSV file containing user data
    path='CSV Data Import to a Database\\test_user_data.csv'
    
    # calling the function to insert data from the CSV file into the database
    insert_data_from_csv(path,engine)
    
    # calling the function to print all records from the 'user_info' table to verify insertion
    print_data('user_info',engine)
    
if __name__ == "__main__": main()