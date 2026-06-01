from nba_scraper import NBAStatsScraper
from csv_exporter import CSVExporter


def main():
    scraper = NBAStatsScraper(season="2025-26")

    headers, rows = scraper.get_player_stats()

    if headers is None or rows is None:
        print("No data was collected.")
        return

    exporter = CSVExporter("player_stats.csv")
    exporter.save(headers, rows)


if __name__ == "__main__":
    main()