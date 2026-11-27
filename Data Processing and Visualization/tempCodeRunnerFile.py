def main():
    try:
        df = fetch_data(URL)
    except requests.RequestException as e:
        print(f"Failed to fetch data: {e}")
        return

    average_score = calculate_average(df)
    plot_scores(df, average_score)
