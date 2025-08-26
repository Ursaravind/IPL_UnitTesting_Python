"""
Module to calculate extra runs conceded by each team in IPL 2016
and validate results with unit tests.
"""

import csv
import unittest
from bar_plots import plot

MATCHES_CSV = "data/matches.csv"
DELIVERIES_CSV = "data/deliveries.csv"


def calculate_extra_runs_2016(matches_file, deliveries_file):
    """
    Calculate extra runs conceded by each team in IPL 2016.

    Args:
        matches_file (str): Path to matches CSV file.
        deliveries_file (str): Path to deliveries CSV file.

    Returns:
        dict: Mapping of team name to total extra runs conceded in 2016.
    """
    match_ids_2016 = set()
    with open(matches_file, mode="r", encoding="utf-8") as file:
        matches_reader = csv.DictReader(file)
        for match in matches_reader:
            if match["season"] == "2016":
                match_ids_2016.add(match["id"])

    extra_runs_per_team = {}
    with open(deliveries_file, mode="r", encoding="utf-8") as file:
        deliveries_reader = csv.DictReader(file)
        for delivery in deliveries_reader:
            if delivery["match_id"] in match_ids_2016:
                team = delivery["bowling_team"]
                extra_runs = int(delivery["extra_runs"])
                extra_runs_per_team[team] = extra_runs_per_team.get(team, 0) + extra_runs
    return extra_runs_per_team


class TestExtraRuns2016(unittest.TestCase):
    """Unit tests for calculate_extra_runs_2016."""

    def test_extra_runs(self):
        """Test if calculated results match expected teams and values."""
        result = calculate_extra_runs_2016(MATCHES_CSV, DELIVERIES_CSV)

        expected = {
            "Rising Pune Supergiants": 108,
            "Mumbai Indians": 102,
            "Kolkata Knight Riders": 122,
            "Delhi Daredevils": 106,
            "Gujarat Lions": 98,
            "Kings XI Punjab": 100,
            "Sunrisers Hyderabad": 107,
            "Royal Challengers Bangalore": 156,
        }

        for team, runs in result.items():
            self.assertIn(team, expected, f"Unexpected team: {team}")
            self.assertEqual(
                runs,
                expected[team],
                f"Mismatch for {team}: expected {expected[team]}, got {runs}",
            )

        expected_teams = set(expected.keys())
        result_teams = set(result.keys())
        self.assertTrue(
            result_teams.issubset(expected_teams),
            f"Unexpected teams in result: {result_teams - expected_teams}",
        )


if __name__ == "__main__":
    unittest.main(argv=[""], exit=False)

    result = calculate_extra_runs_2016(MATCHES_CSV, DELIVERIES_CSV)
    teams = list(result.keys())
    extra_runs = list(result.values())
    print(result)

    plot(
        x_bar=teams,
        y_bar=extra_runs,
        title="Extra Runs Conceded by Each Team in 2016",
        x_label="Teams",
        y_label="Extra Runs",
        path="outputs/q03_extra_runs_2016",
    )
