from pathlib import Path

import pandas as pd

from analysis import 정제


DATA_DIR = Path(__file__).parent
scores_df = 정제(pd.read_csv(DATA_DIR / "scores_2026.csv"))
mini_df = 정제(pd.read_csv(DATA_DIR / "mini.csv"))


def test_scores_have_100_rows():
    assert len(scores_df) == 100


def test_scores_have_only_two_classes():
    assert set(scores_df["반"].unique()) == {"1반", "2반"}


def test_grouped_score_sum_matches_total():
    grouped_sum = scores_df.groupby("반")["점수"].sum().sum()
    assert grouped_sum == scores_df["점수"].sum()


def test_mini_class_1_average_is_80():
    average = mini_df.loc[mini_df["반"] == "1반", "점수"].mean()
    assert average == 80.0