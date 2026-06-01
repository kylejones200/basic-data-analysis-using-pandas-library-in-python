"""Generated from Jupyter notebook: Time Series methods with Pandas in Python

Magics and shell lines are commented out. Run with a normal Python interpreter."""

import numpy as np
import pandas as pd


def main():
    date_range = pd.date_range(start="2023-01-01", periods=10, freq="D")
    data = {"value": np.arange(10)}
    df = pd.DataFrame(data, index=date_range)
    df["lagged_value"] = df["value"].shift(1)
    df.head()
    df["rolling_mean"] = df["value"].rolling(window=3).mean()
    df.head()
    df["rolling_std"] = df["value"].rolling(window=3).std()
    df.head()
    weekly = df.resample("W").sum()
    weekly.head()
    upsampled = weekly.resample("D").interpolate("linear")
    upsampled.head()
    df.loc["2023-01-05", "value"] = np.nan
    df["forward_fill"] = df["value"].fillna(method="ffill")
    df.head()
    df["mean_fill"] = df["value"].fillna(df["value"].mean())
    df.head()
    df["weekly_sum"] = df["value"].resample("W").sum()
    df["weekly_sum_shifted"] = df["weekly_sum"].shift(1).fillna(0)
    df["weekly_avg"] = df["weekly_sum"].rolling(window=2).mean()
    df.tail()


def main() -> None:
    main()


if __name__ == "__main__":
    main()
