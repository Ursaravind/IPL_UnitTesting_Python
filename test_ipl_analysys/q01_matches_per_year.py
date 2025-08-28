"""
Module to compute total IPL matches played per season
and test the functionality with unittest.
"""

import csv
import unittest
from bar_plots import plot

MATCHES_CSV = "data/mock_matches.csv"


def total_ipl_matches_played(data_path):
    """
    Returns a dictionary of {season: match_count} for IPL matches.

    Args:
        data_path (str): Path to the matches CSV file.

    Returns:
        dict: Mapping of season (str) to number of matches (int).
    """
    total_matches = {}
    with open(data_path, mode="r", encoding="utf-8", newline="") as fp:
        matches_reader = csv.DictReader(fp)
        for row in matches_reader:
            season = row["season"]
            total_matches[season] = total_matches.get(season, 0) + 1
    return total_matches


class TestTotalIPLMatchesPlayed(unittest.TestCase):
    """Unit tests for total_ipl_matches_played function."""

    def test_total_ipl_matches_played(self):
        """
        Test the total_ipl_matches_played function against
        an expected result using assert methods.
        """
        result = total_ipl_matches_played(MATCHES_CSV)
        expected = {
            "2008": 1,
            "2009": 1,
            "2014": 1,
            "2015": 1,
            "2017": 2,
        }
        for season, count in expected.items():
            self.assertEqual(
                result.get(season),
                count,
                f"Expected {count} matches for season {season}, "
                f"but got {result.get(season)}",
            )
        for season in result.keys():
            self.assertTrue(
                season.isdigit(),
                f"Season {season} is not a valid year",
            )


if __name__ == "__main__":
    # Running the unit test
    unittest.main(argv=[""], exit=False)

    total_ipl_matches = total_ipl_matches_played(MATCHES_CSV)
    print(total_ipl_matches)

    seasons = list(total_ipl_matches.keys())
    num_matches = list(total_ipl_matches.values())

    plot(
        x_bar=seasons,
        y_bar=num_matches,
        title="Total Number of Matches Played per Year",
        x_label="IPL Seasons",
        y_label="Number of Matches Played",
        path="outputs/q01_total_ipl_matches_played",
    )