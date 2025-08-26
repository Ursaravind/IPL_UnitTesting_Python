"""
Module to compute wins per team per year from IPL matches data,
plot results, and validate correctness with unit tests.
"""

import csv
import unittest
import matplotlib.pyplot as plt

MATCHES_CSV = "data/matches.csv"


def wins_per_team_per_year(data_path):
    """
    Compute the number of wins per team for each IPL season.

    Args:
        data_path (str): Path to matches CSV file.

    Returns:
        dict: Nested dict {season: {team: wins}}.
    """
    wins = {}
    with open(data_path, mode="r", encoding="utf-8") as file:
        matches_reader = csv.DictReader(file)
        for row in matches_reader:
            season = row["season"]
            winner = row["winner"]
            if winner:
                if season not in wins:
                    wins[season] = {}
                wins[season][winner] = wins[season].get(winner, 0) + 1
    return wins


def plot_wins_per_team(data):
    """
    Plot stacked bar chart of wins per team over seasons.

    Args:
        data (dict): Nested dict {season: {team: wins}}.
    """
    seasons = sorted(data.keys())
    teams = sorted({team for season_data in data.values() for team in season_data})
    team_wins = []

    for team in teams:
        wins_for_team = []
        for season in seasons:
            win_count = data.get(season, {}).get(team, 0)
            wins_for_team.append(win_count)
        team_wins.append(wins_for_team)

    plt.figure(figsize=(12, 6))
    bottom = [0] * len(seasons)
    for i, team in enumerate(teams):
        plt.bar(seasons, team_wins[i], bottom=bottom, label=team)
        bottom = [bottom[j] + team_wins[i][j] for j in range(len(seasons))]

    plt.xlabel("IPL Seasons")
    plt.ylabel("Number of Matches Won")
    plt.title("Matches Won by Teams Over IPL Seasons")
    plt.legend(title="Teams", bbox_to_anchor=(1.05, 1), loc="upper left")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("outputs/q02_wins_per_team.png")
    plt.show()


class TestWinsPerTeam(unittest.TestCase):
    """Unit tests for wins_per_team_per_year."""

    def test_wins_per_team_per_year(self):
        """Validate that results contain expected seasons and team formats."""
        result = wins_per_team_per_year(MATCHES_CSV)

        expected = {
            "2017": {
                "Sunrisers Hyderabad": 8,
                "Rising Pune Supergiant": 10,
                "Kolkata Knight Riders": 9,
                "Kings XI Punjab": 7,
                "Royal Challengers Bangalore": 3,
                "Mumbai Indians": 12,
                "Delhi Daredevils": 6,
                "Gujarat Lions": 4,
            },
            "2008": {
                "Kolkata Knight Riders": 6,
                "Chennai Super Kings": 9,
                "Delhi Daredevils": 7,
                "Royal Challengers Bangalore": 4,
                "Rajasthan Royals": 13,
                "Kings XI Punjab": 10,
                "Deccan Chargers": 2,
                "Mumbai Indians": 7,
            },
        }

        for season, teams in expected.items():
            self.assertIn(season, result, f"Season {season} not found in result")
            for team in teams:
                self.assertIn(team, result[season], f"Team {team} missing in {season}")

        for season in result.keys():
            self.assertTrue(season.isdigit(), f"Season {season} is not a valid year")


if __name__ == "__main__":
    unittest.main(argv=[""], exit=False)
    WINS_DATA = wins_per_team_per_year(MATCHES_CSV)
    plot_wins_per_team(WINS_DATA)
