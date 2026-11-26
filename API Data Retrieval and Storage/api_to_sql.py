import requests
import pandas as pd
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, insert, text

#Simple api got from github to get the data of books in json format."
url = "https://raw.githubusercontent.com/benoitvallon/100-best-books/master/books.json"

def fetch_data(url):
  """Fetch book data from a JSON URL and return it as a DataFrame."""
  url = url.rstrip("/")

  # Replace .csv with .json if a CSV link was pasted, otherwise append .json
  if url.endswith(".csv"):
    url = url[:-4] + ".json"
  elif not url.endswith(".json"):
    url += ".json"

  response = requests.get(url, params={"_shape": "array"}, timeout=10)
  response.raise_for_status()
  return pd.DataFrame(response.json())

def into_database():
    '''creating a database engine to connect to a SQLite database named "my_database.db"'''
    engine = create_engine('sqlite:///API Data Retrieval and Storage//book.db')
    metadata = MetaData()
    book_info = Table('book_info', metadata,
                      Column('id', Integer, primary_key=True),
                      Column('title', String),
                      Column('author', String),
                      Column('country', String),
                      Column('imageLink', String),
                      Column('link', String),
                      Column('language', String),
                      Column('pages', Integer),
                      Column('year', Integer))
    metadata.create_all(engine)
    return engine,book_info

def insert_data_from_df(df, engine):
    '''Inserting data from a pandas DataFrame into the SQLite database'''
    df.to_sql('book_info', con=engine, if_exists='append', index=False)
    
def print_data(db, engine):
    """Retrieve and print records from the 'book_info' table."""
    with engine.connect() as conn:
        result = conn.execute(text(f"SELECT * FROM {db} LIMIT 30"))
        for row in result:
            print(row._mapping)
            
def main():
    try:
        df = fetch_data(url)
    except requests.RequestException as e:
        print(f"Failed to fetch data: {e}")
        return

    engine, book_info = into_database()
    insert_data_from_df(df, engine)
    print_data('book_info', engine)
    
if __name__ == "__main__":
    main()