import requests


class NBAStatsScraper:
    def __init__(self, season="2025-26"):
        self.season = season
        self.url = "https://stats.nba.com/stats/leaguedashplayerstats"

        self.headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/137.0.0.0 Safari/537.36"
            ),
            "Accept": "application/json, text/plain, */*",
            "Accept-Language": "en-GB,en-US;q=0.9,en;q=0.8",
            "Origin": "https://www.nba.com",
            "Referer": "https://www.nba.com/stats/",
            "Connection": "keep-alive"
        }

    def get_player_stats(self):
        params = {
            "College": "",
            "Conference": "",
            "Country": "",
            "DateFrom": "",
            "DateTo": "",
            "Division": "",
            "DraftPick": "",
            "DraftYear": "",
            "GameScope": "",
            "GameSegment": "",
            "Height": "",
            "LastNGames": "0",
            "LeagueID": "00",
            "Location": "",
            "MeasureType": "Base",
            "Month": "0",
            "OpponentTeamID": "0",
            "Outcome": "",
            "PORound": "0",
            "PaceAdjust": "N",
            "PerMode": "PerGame",
            "Period": "0",
            "PlayerExperience": "",
            "PlayerPosition": "",
            "PlusMinus": "N",
            "Rank": "N",
            "Season": self.season,
            "SeasonSegment": "",
            "SeasonType": "Regular Season",
            "ShotClockRange": "",
            "StarterBench": "",
            "TeamID": "0",
            "TwoWay": "",
            "VsConference": "",
            "VsDivision": "",
            "Weight": ""
        }

        try:
            response = requests.get(
                self.url,
                headers=self.headers,
                params=params,
                timeout=60
            )

            response.raise_for_status()

            data = response.json()
            result_set = data["resultSets"][0]

            headers = result_set["headers"]
            rows = result_set["rowSet"]

            return headers, rows

        except requests.exceptions.ReadTimeout:
            print("The NBA Stats website took too long to respond. Try again later.")
            return None, None

        except requests.exceptions.RequestException as error:
            print(f"Something went wrong: {error}")
            return None, None