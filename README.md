# Dividend policy and profitability in the S&P 500
**Part 1 · Revisiting the data behind the comparison**

When I first worked on this project during my postgraduate studies in Data Science, I was learning Python and statistical modelling. Coming back to it, I wanted to check which companies actually made it into my analysis.

All 14 observations in the group I had labelled as stable dividend payers came from McDonald’s.

| Where to start | What you can check |
|---|---|
| [Historical analysis](Financial_Data_Quality.ipynb) | Follow the original and revised calculations side by side. All results are embedded. |
| [Six companies, six SEC filings](SEC_2021.ipynb) | Run the notebook from start to finish using the embedded 2021 inputs and SQLite. |
| [Small example](demo.py) | Recreate both data issues with four fictional rows. |

## Then and now

I used the same historical database for both runs. I kept the original dividend classification fixed so I could isolate the effects of two changes to the way I processed financial statements.

| Check | Then | Now |
|---|---|---|
| Financial ratios | Values such as `12.50%` became missing during conversion. | I parse the percent sign and check for unexpected losses. |
| Duplicate rows | Some companies contributed the same year up to five times. | I remove exact copies and flag conflicting records for review. |
| Group size | I focused on annual observations. | I report the number of companies alongside the number of observations. |
| Stable group | 1 company, 14 observations | 4 companies, 59 observations |
| Median return on equity in that group | −14.01% | +27.28% |

![Three runs on the same database. Parsing percentage strings restores three stable companies and changes the sign of median ROE. Removing duplicates leaves the stable median unchanged.](comparison.png)

**A** reproduces the original calculation. **B** recovers percentage strings. **C** also removes exact duplicates. The comparison group includes every company outside the stable list, even where the dividend policy is unknown.

## What I would change before drawing conclusions

Of 466 financial statement rows, 210 were exact duplicates. After deduplication, 254 records had all three ratios. The original conversion excluded 93 of those 254 records across both groups.

The change in median ROE reflects which records were included. It says nothing about whether profitability improved over time. Only four of the 140 companies on the stable list had usable financial records. Repeated years from one company also can make observations dependent. I would hold off on drawing conclusions about the wider index.

After reviewing the data, I realised that my original definition of dividend stability also needs some refinement. In the next part of the project, I’ll take a closer look at the criteria I used and how they affected which companies I classified as stable dividend payers.

## Checking the source figures

For six companies, I went back to the [2021 annual filings](SEC_2021.ipynb) and calculated return on equity and a return on assets proxy. This is a separate check on the definitions. I kept these calculations out of the historical comparison because the earlier provider may have used different denominators.

The SEC notebook uses only the Python standard library in a Python 3 kernel. Each input links to its filing. No database download or API key is needed.

## Run the example without the original database

With Python 3.12 in a virtual environment, run these commands from the repository root.

```bash
python -m pip install pandas==2.2.3
python demo.py
```

The example uses four fictional rows to show how parsing and duplicates affect the median. The expected medians are −6%, 18% and 14%. It also checks repeated imports, conflicting records and invalid input. The example uses different values from the study.

## Review the historical analysis

The notebook includes the outputs, SQL queries, Python code and checks for the original snapshot. Sections 1–3 follow the records through both calculations. Sections 4–5 examine eligibility, limitations and proposed controls.

The original database and raw provider files are excluded. Full replay requires the exact local SPY5.db file, including manual imports. With that file next to the notebook, install the tested packages with `python -m pip install -r requirements.txt`, then open the notebook in Jupyter using the same environment and run all cells. The database opens in read-only mode.

Source references are in section 6 of the notebook. The business review is a simulated exercise based on my academic project. I used AI to assist with code, diagnostics and writing.
