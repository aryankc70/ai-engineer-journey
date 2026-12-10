# Week 2: Packages, APIs and Working with Data

**Dates:** December 8 to 14, 2026
**Status:** In progress
**Learning from:** the [Jam with AI roadmap video](https://www.youtube.com/watch?v=MTt0CeDNvKE) and the [Datalumina Python course](https://python.datalumina.com/)

This week I moved past plain Python. I learned how to bring in other people's code with packages, called my first real web API, and turned the results into a table and a chart.

## What I practiced

| # | File | Topic |
|---|------|-------|
| 1 | [01_import_packages.py](01_import_packages.py) | Built-in modules (`math`, `random`, `datetime`, `os`, `json`) and the different ways to import them |
| 2 | [02_api_weather.py](02_api_weather.py) | My first API call with `requests`: current temperature for Paris, London and Tokyo |
| 3 | [03_working_with_data.py](03_working_with_data.py) | Last 7 days of Paris weather into a pandas DataFrame, an average column, a matplotlib chart, and a CSV |
| 4 | [04_ny_7_days_weather.py](04_ny_7_days_weather.py) | The same pipeline rebuilt on my own for New York |

## The result

![Paris temperatures over the past week](weather_chart.png)

The scripts save their chart and CSV into a `data/` folder when you run them. I keep that folder out of git because it gets regenerated every time.

## Key takeaways
- **A package is just someone else's Python code.** Built-in ones like `math` come with Python. External ones like `requests` and `pandas` get installed into my project with uv.
- **Three ways to import:** `import math` (use it as `math.sqrt`), `from math import sqrt` (use `sqrt` directly), and `import pandas as pd` (a short alias). I should avoid `from x import *` because I can't tell where names come from.
- **An API is a URL that returns data instead of a web page.** I put parameters like latitude and longitude in the URL, call `requests.get()`, and `.json()` turns the answer into a normal Python dictionary.
- **Explore the response before using it.** Printing `data.keys()` showed me the shape, and then `data["current"]["temperature_2m"]` got the number I wanted.
- **Wrapping the API call in a function** let me get three cities' weather with three short lines instead of repeating the code.
- **`datetime` and `timedelta` do date math.** `today - timedelta(days=7)` gives the date a week ago, and `strftime("%Y-%m-%d")` formats it for the URL.
- **pandas DataFrames are tables in Python.** I can add a new column from existing ones in one line, like `df["avg"] = (df["max"] + df["min"]) / 2`, and save it all with `to_csv()`.
- **matplotlib builds a chart step by step:** plot each line, add labels, a title and a legend, then `savefig()`.
- **Paths are relative to where I run the script**, not where the file lives. The `data/` folder appears in whatever folder my terminal is in.

## Known issues
- `01_import_packages.py` uses `radius` before giving it a value, so the script stops with a `NameError` near the end.
- `04_ny_7_days_weather.py` titles the chart "New Weather" instead of "New York Weather", and the last message says files went to `data` when they actually go to `data of NY`.

## How to run
From the repo root:

```bash
uv run python week-02-python/02_api_weather.py
uv run python week-02-python/03_working_with_data.py
```

The API scripts need an internet connection. [Open-Meteo](https://open-meteo.com/) is free and needs no API key.

## Next week
Week 3: _add once planned_
