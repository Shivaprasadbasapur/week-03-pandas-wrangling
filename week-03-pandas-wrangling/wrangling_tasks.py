"""
wrangling_tasks.py — Production Data Wrangling with Pandas at Scale
Data Science Club (DSC KLE) — Sprint Challenge Week 3

Instructions for Recruits:
1. Update STUDENT_USN with your KLE USN.
2. Complete the functions marked with # TODO:
   - optimize_memory(df)
   - clean_and_impute(df)
   - build_device_pivot(df)
3. Verify your solution locally:
   python verify_submission.py
   or
   pytest test_wrangling.py -v
"""

from typing import Tuple
import pandas as pd
import numpy as np

# ==============================================================================
# RECRUIT IDENTIFIER
# ==============================================================================
STUDENT_USN = "01FE25BCS010"  # e.g., "01FE25BCS122"



def optimize_memory(df: pd.DataFrame) -> Tuple[pd.DataFrame, float]:

    initial_memory = df.memory_usage(deep=True).sum()

    df = df.copy()

    df["temperature"] = df["temperature"].astype("float32")
    df["voltage"] = df["voltage"].astype("float32")
    df["error_code"] = df["error_code"].astype("int16")

    df["status"] = df["status"].astype("category")
    df["operating_mode"] = df["operating_mode"].astype("category")

    final_memory = df.memory_usage(deep=True).sum()

    reduction = ((initial_memory - final_memory) / initial_memory) * 100

    return df, reduction





def clean_and_impute(df: pd.DataFrame) -> pd.DataFrame:

    df = df.copy()

    df["timestamp"] = pd.to_datetime(
        df["timestamp"], format="mixed"
    )

    df["status"] = df["status"].str.upper()

    df = df.drop_duplicates()

    df["temperature"] = df.groupby("device_id")[
        "temperature"
    ].ffill()

    df["temperature"] = df["temperature"].fillna(
        df["temperature"].median()
    )

    df["voltage"] = df.groupby("device_id")[
        "voltage"
    ].transform(lambda x: x.fillna(x.median()))

    return df

    # TODO: Implement cleaning and groupby imputation
    raise NotImplementedError("Task 2: Implement clean_and_impute")


def build_device_pivot(df: pd.DataFrame) -> pd.DataFrame:

    pivot = pd.pivot_table(
        df,
        index="operating_mode",
        columns="status",
        values="temperature",
        aggfunc="mean",
        fill_value=0.0
    )

    return pivot.round(2)

