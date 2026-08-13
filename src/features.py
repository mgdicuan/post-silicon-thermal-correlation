import pandas as pd


def add_delta_feature(df: pd.DataFrame, a: str, b: str, out_col: str = "delta") -> pd.DataFrame:
    out = df.copy()
    out[out_col] = out[a] - out[b]
    return out
