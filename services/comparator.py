import pandas as pd
from pathlib import Path


def compare_prices(df_new, old_file_path):
    if not Path(old_file_path).exists():
        return pd.DataFrame()

    df_old = pd.read_csv(old_file_path)

    if "key" not in df_old.columns:
        df_old["key"] = df_old["title"].str.lower().str[:50]

    df_old["date"] = pd.to_datetime(df_old["date"], dayfirst=True)

    df_last = (
        df_old.sort_values("date")
        .groupby("key")
        .tail(1)
    )

    df_merged = df_new.merge(
        df_last[["key", "price_float"]],
        on="key",
        how="left",
        suffixes=("_new", "_old"),
    )

    df_merged = df_merged.dropna(subset=["price_float_old"])

    df_merged["price_diff"] = (
        df_merged["price_float_new"] - df_merged["price_float_old"]
    )

    df_merged["status"] = df_merged["price_diff"].apply(
        lambda x: "down" if x < 0 else ("up" if x > 0 else "same")
    )

    if df_merged.empty:
        return "Nenhum produto encontrado para comparação"

    if (df_merged["status"] == "down").sum() == 0 and (df_merged["status"] == "up").sum() == 0:
        return "Não há mudança de preço"

    return df_merged