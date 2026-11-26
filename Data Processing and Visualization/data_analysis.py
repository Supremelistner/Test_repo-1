#import necessary libraries
#requests for API calls, pandas for data manipulation, and matplotlib for visualization
import requests
import pandas as pd
import matplotlib.pyplot as plt

#Created an endpoint from a csv file using sqlutils and datasette, which is hosted on localhost at port 8001. The endpoint provides student scores data in JSON format.
#original csv can be read as "test_student_scores.csv" in the "CSV Data Import to a Database" in same source folder. The csv file contains student scores data with columns for Roll Number, Name, Mathematics, Physics, and Programming scores.
URL = "http://127.0.0.1:8001/students/scores"


def fetch_data(url):
  """Fetch student data from a Datasette API URL and return it as a DataFrame."""
  url = url.rstrip("/")

  # Replace .csv with .json if a CSV link was pasted, otherwise append .json
  if url.endswith(".csv"):
    url = url[:-4] + ".json"
  elif not url.endswith(".json"):
    url += ".json"

  response = requests.get(url, params={"_shape": "array"}, timeout=10)
  response.raise_for_status()
  return pd.DataFrame(response.json())


def calculate_average(df):
    """Return the average of the different test score columns."""
    test_cols=["Mathematics","Physics","Programming"]
    mean=[]
    for subject in test_cols:
        mean.append(df[subject].mean())
    return mean


def plot_scores(df, average):
    """Create a bar chart of each student's score with the average marked."""
    test_cols=["Mathematics","Physics","Programming"]
    for score, avg in zip(test_cols, average):
        plt.figure(figsize=(10, 6))
        plt.bar(df["Roll_Number"], df[score], color="steelblue")
        plt.axhline(avg, color="red", linestyle="--", label=f"Average: {avg:.2f}")
        plt.xlabel("Student")
        plt.ylabel("Test Score")
        plt.title("Student Test "+score+" Scores")
        plt.xticks(rotation=45, ha="right")
        plt.legend()
        plt.tight_layout()
        plt.show()


def main():
    try:
        df = fetch_data(URL)
    except requests.RequestException as e:
        print(f"Failed to fetch data: {e}")
        return

    average_score = calculate_average(df)
    plot_scores(df, average_score)

if __name__ == "__main__":
    main()