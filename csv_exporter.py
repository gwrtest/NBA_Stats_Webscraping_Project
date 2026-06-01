import pandas as pd


class CSVExporter:
    def __init__(self, filename):
        self.filename = filename

    def save(self, headers, rows):
        df = pd.DataFrame(rows, columns=headers)

        useful_columns = [
            "PLAYER_NAME",
            "TEAM_ABBREVIATION",
            "AGE",
            "GP",
            "MIN",
            "PTS",
            "REB",
            "AST",
            "STL",
            "BLK",
            "FG_PCT",
            "FG3_PCT",
            "FT_PCT"
        ]

        df = df[useful_columns]

        df.to_csv(self.filename, index=False)

        print(f"CSV created successfully: {self.filename}")