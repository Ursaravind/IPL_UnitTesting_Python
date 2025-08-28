"""
Module to compute top 10 economical bowlers in IPL 2015 and plot a bar chart.
Includes unit tests for validation.
"""

import csv
import unittest
from bar_plots import plt

MATCHES_CSV = "data/mock_matches.csv"
DELIVERIES_CSV = "data/mock_deliveries.csv"


def get_match_id_season(matches_csv, season):
    """
    Return a set of match IDs for the given season.

    Args:
        matches_csv (str): Path to matches CSV file.
        season (int): Season year (e.g., 2015).

    Returns:
        set: Set of match IDs (integers).
    """
    match_ids = set()
    with open(matches_csv, "r", encoding="utf-8", newline="") as fp:
        reader = csv.DictReader(fp)
        for row in reader:
            season_str = (row.get("season") or "").strip()
            match_id_str = (row.get("id") or "").strip()
            if season_str == str(season) and match_id_str.isdigit():
                match_ids.add(int(match_id_str))
    return match_ids


def top10_economical_bowlers_2015(deliveries_csv, match_ids_2015):
    """
    Compute economy = runs_conceded / overs for each bowler in 2015.

    Runs conceded = batsman_runs + wide_runs + noball_runs  
    Legal balls = deliveries where wide_runs == 0 and noball_runs == 0  

    Args:
        deliveries_csv (str): Path to deliveries CSV file.
        match_ids_2015 (set): Set of match IDs for season 2015.

    Returns:
        list: Top 10 bowlers as a list of tuples (bowler, economy), sorted ascending.
    """
    totals = {}  # bowler -> {"runs": int, "balls": int}
    with open(deliveries_csv, "r", encoding="utf-8", newline="") as fp:
        reader = csv.DictReader(fp)
        for row in reader:
            mid_str = (row.get("match_id") or "").strip()
            if not mid_str.isdigit() or int(mid_str) not in match_ids_2015:
                continue

            bowler = (row.get("bowler") or "").strip()
            if not bowler:
                continue

            batsman_runs = int(row.get("batsman_runs") or 0)
            wide_runs = int(row.get("wide_runs") or 0)
            noball_runs = int(row.get("noball_runs") or 0)

            runs_conceded = batsman_runs + wide_runs + noball_runs
            legal_ball = wide_runs == 0 and noball_runs == 0

            if bowler not in totals:
                totals[bowler] = {"runs": 0, "balls": 0}

            totals[bowler]["runs"] += runs_conceded
            if legal_ball:
                totals[bowler]["balls"] += 1

    economies = []
    for bowler, agg in totals.items():
        balls = agg["balls"]
        if balls < 1:  # Lowered threshold to include bowlers with at least 1 legal ball
            continue
        overs = balls / 6.0
        economy = agg["runs"] / overs
        economies.append((bowler, economy))

    economies.sort(key=lambda kv: (kv[1], kv[0]))
    return economies[:10]


class TestTop10EconomicalBowlers(unittest.TestCase):
    """Unit tests for top10_economical_bowlers_2015."""

    def test_top10_economical_bowlers(self):
        """Check that result matches expected bowlers and economy rates."""
        match_ids_2015 = get_match_id_season(MATCHES_CSV, 2015)
        result = top10_economical_bowlers_2015(DELIVERIES_CSV, match_ids_2015)
        expected = [
            ("CR Brathwaite", 0.0),
            ("Z Khan", 24.0),
            ("PP Chawla", 36.0)
        ]
        self.assertEqual(
            result,
            expected,
            f"Expected {expected}, got {result}"
        )
        for bowler, economy in result:
            self.assertGreaterEqual(economy, 0, f"Economy for {bowler} should be non-negative")

def plot_top_bowlers_2015(data):
    """
    Plot a bar chart of the top 10 economical bowlers in 2015.

    Args:
        data (list): List of (bowler, economy) tuples.
    """
    bowlers = [item[0] for item in data]
    economies = [item[1] for item in data]

    plt.figure(figsize=(10, 6))
    plt.bar(bowlers, economies, color="teal")
    plt.xlabel("Bowlers")
    plt.ylabel("Economy Rate")
    plt.title("Top 10 Economical Bowlers in IPL 2015")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig("outputs/q04_top_bowlers_2015.png")
    plt.show()
    plt.close()


if __name__ == "__main__":
    unittest.main(argv=[""], exit=False)

    match_id_set = get_match_id_season(MATCHES_CSV, 2015)
    bowlers_data = top10_economical_bowlers_2015(DELIVERIES_CSV, match_id_set)
    plot_top_bowlers_2015(bowlers_data)
