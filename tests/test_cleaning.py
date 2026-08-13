import pandas as pd
from src.cleaning import standardize_columns, drop_empty_rows


def test_standardize_columns():
    df = pd.DataFrame({"Temp C": [1], "Power-mW": [2]})
    out = standardize_columns(df)
    assert list(out.columns) == ["temp_c", "power_mw"]


def test_drop_empty_rows():
    df = pd.DataFrame({"a": [1, None], "b": [2, None]})
    out = drop_empty_rows(df)
    assert len(out) == 1
