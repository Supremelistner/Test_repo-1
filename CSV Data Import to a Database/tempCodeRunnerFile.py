def main():
    # calling the function to create the database and table
    engine,user_info=into_database()
    
    # specifying the path to the CSV file containing user data
    path='CSV Data Import to a Database\\test_user_data.csv'
    
    # calling the function to insert data from the CSV file into the database
    insert_data_from_csv(path,engine)
    
    # calling the function to print all records from the 'user_info' table to verify insertion
    print_data('user_info',engine)
    