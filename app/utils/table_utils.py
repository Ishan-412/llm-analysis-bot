import pandas as pd

def table_to_df(table):
    df = pd.DataFrame(table[1:], columns=table[0])
    return df


def sum_column(df: pd.DataFrame, column: str):
    df[column] = pd.to_numeric(df[column], errors="coerce")
    return df[column].sum()
