# Basic Data Analysis using Pandas Library in Python

This project demonstrates basic data analysis techniques using the Pandas library.

## Business context

Data analysis plays a crucial role in extracting meaningful insights from raw data, enabling informed decision-making in various fields...

Data analysis plays a crucial role in extracting meaningful insights from raw data, enabling informed decision-making in various fields. The Python library that is most often used for data analysis is called Pandas (short for Panel Analysis).

Pandas is a widely used open-source library in Python that offers high-performance data manipulation and analysis capabilities. It provides easy-to-use data structures, such as DataFrame and Series, along with a rich set of functions for handling and analyzing data.

## Article

Medium article: [Basic Data Analysis using Pandas Library in Python](https://medium.com/python-in-plain-english/basic-data-analysis-using-pandas-library-61ed815b834a)

## Files

- `2 - Basic Data Analysis with Pandas.ipynb` and its `.py` export: the article's pandas walkthrough.
- `Time Series methods with Pandas in Python.ipynb` and its `.py` export: time series methods with pandas.
- `polars_duckdb/`: the same summary statistics and distribution plots with Polars and DuckDB, configured by `config.yaml`.
- `article.mplstyle`: the shared matplotlib style the plotting code loads.

## How to run

```bash
uv sync
cd polars_duckdb && uv run python main.py
```

`config.yaml` sets the synthetic data (rows, seed) and the output folder for the Polars/DuckDB run.

## Features

Basic Pandas operations:
- Data loading and exploration
- Summary statistics
- Data type analysis
- Memory usage
- Distribution plots

## Caveats

- By default, generates synthetic data for demonstration.
- Supports CSV, Excel, and other Pandas-readable formats.

## Disclaimer

Educational/demo code only. Not financial, safety, or engineering advice. Use at your own risk. Verify results independently before any production or operational use.

## License

MIT — see [LICENSE](LICENSE).