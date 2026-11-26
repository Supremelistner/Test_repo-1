# Assignment 1 — Data Retrieval, Storage & Visualization

This repository contains three Python scripts, each solving one of the three problem statements in Assignment 1. Each script lives in its own folder along with the data/database files it uses or generates.

## Installing Dependencies

From the repository root, run the following command in your terminal:

pip install -r requirements.txt

If requirements.txt is missing or incomplete, install the required packages directly:

pip install requests pandas sqlalchemy matplotlib sqlite-utils datasette

## Files & Their Corresponding Problem Statements

### 1. API Data Retrieval and Storage/api_to_sql.py — Problem Statement 1
Fetches a list of books in JSON format from an external REST API (https://raw.githubusercontent.com/benoitvallon/100-best-books/master/books.json), converts it into a pandas DataFrame, stores it in a local SQLite database (book.db) under the book_info table using SQLAlchemy, and then prints the first 30 records to confirm the data was retrieved and inserted correctly.

### 2. Data Processing and Visualization/data_analysis.py — Problem Statement 2
Fetches student test score data from a locally hosted Datasette API, calculates the average score for each subject (Mathematics, Physics, Programming), and generates a bar chart per subject showing every student's score with the class average marked as a dashed red line.

Special note for this script: No suitable external public API was available for this dataset, so the API was generated locally from the CSV file student_test_scores.csv (in the same folder). To set it up, run these commands from the repository root:

pip install sqlite-utils datasette
sqlite-utils insert students.db scores "Data Processing and Visualization/student_test_scores.csv" --csv
datasette students.db

The last command (datasette students.db) starts a local server at http://127.0.0.1:8001. Keep this terminal running while you execute data_analysis.py in a second terminal — otherwise the script will fail to fetch data and print "Failed to fetch data".

### 3. CSV Data Import to a Database/csv_to_sql.py — Problem Statement 3
Reads user information (id, name, age, city, email, phone) from the CSV file test_user_data.csv (in the same folder), inserts it into a local SQLite database (user.db) under the user_info table using SQLAlchemy, and prints all records to confirm the insertion.