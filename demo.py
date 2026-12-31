"""Reproduce the two failure modes using fictional observations. Run python demo.py."""
import pandas as pd


def summarise(frame, parse_percent):
    values = frame["ROE"]
    if parse_percent:
        values = values.astype(str).str.strip().str.removesuffix("%")
        ratios = pd.to_numeric(values, errors="raise")
        if ratios.isna().any():
            raise ValueError("Missing ratio")
    else:
        ratios = pd.to_numeric(values, errors="coerce")
    kept = frame.assign(ROE=ratios).dropna(subset=["ROE"])
    return (kept.Company.nunique(), len(kept), float(kept.ROE.median()))


def deduplicate(frame):
    unique = frame.drop_duplicates()
    if unique.duplicated(["Company", "Year"]).any():
        raise ValueError("Conflicting company-year records")
    return unique


if __name__ == "__main__":
    sample = pd.DataFrame(
        [("North", 2021, -6.0), ("South", 2021, "14%"),
         ("East", 2021, "22%"), ("East", 2021, "22%")],
        columns=["Company", "Year", "ROE"],
    )
    results = {
        "A Original": summarise(sample, False),
        "B Parse percentages": summarise(sample, True),
        "C Parse and deduplicate": summarise(deduplicate(sample), True),
    }
    assert list(results.values()) == [(1, 1, -6), (3, 4, 18), (3, 3, 14)]
    assert deduplicate(pd.concat([sample, sample])).equals(deduplicate(sample))
    for action in (lambda: summarise(sample.assign(ROE="invalid"), True),
                   lambda: deduplicate(sample.assign(Company="North"))):
        try:
            action()
        except ValueError:
            continue
        raise AssertionError("Expected the invalid input to be rejected")
    print("Synthetic example | All checks passed")
    print(pd.DataFrame.from_dict(results, orient="index",
                                 columns=["Companies", "Rows", "Median ROE (%)"]))
