"""Generated from Jupyter notebook: Summary

Magics and shell lines are commented out. Run with a normal Python interpreter."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

plt.style.use(Path(__file__).with_name("article.mplstyle"))


def main() -> None:
    sales = pd.read_csv("data/sales_fake.csv")
    sales.head(10)
    sales["units"]
    col_list = ["order_day", "gl", "ops"]
    sales[col_list].head()
    sales[["order_day", "gl", "ops"]].head()
    sales["product_family"].unique()
    sales["product_family"].value_counts()
    sales["ops"].sum()
    sales["country"] = "US"
    sales.head()
    sales["ops"] / sales["units"]
    pantry = sales.loc[sales["gl"] == "Pantry"]
    pantry.head()
    sales.loc[(sales["order_day"] == "7/24/20") & (sales["gl"] == "Apparel")]
    toys = sales[sales["gl"] == "Toys"].copy()
    toys.set_index("order_day", inplace=True)
    toys["ops"].plot()
    toys["asp"] = toys["ops"] / toys["units"]
    toys[["units", "ops", "asp"]].plot(subplots=True)
    toys["units"].hist(bins=20)
    path_to_save_data = "data/sales_fake_output.csv"
    sales.to_csv(path_to_save_data, index=False)
    sales.to_clipboard()
    sales = pd.read_csv("data/sales_fake.csv")


if __name__ == "__main__":
    main()
