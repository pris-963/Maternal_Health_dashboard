import os
import pandas as pd


# ============================================================
# FILE PATH
# ============================================================

INPUT_FILE = os.path.join(
    "data",
    "processed",
    "features.csv"
)


# ============================================================
# LOAD FEATURES
# ============================================================

def load_features(file_path=INPUT_FILE):
    """
    Load the engineered feature dataset.
    """

    if not os.path.exists(file_path):
        raise FileNotFoundError(
            f"Features file not found: {file_path}"
        )

    df = pd.read_csv(file_path)

    print(
        f"Loaded feature records: {len(df)}"
    )

    return df


# ============================================================
# BASIC OVERVIEW
# ============================================================

def get_overview(df):
    """
    Generate overall dataset statistics.
    """

    result = {}

    result["total_records"] = len(df)

    if "areaname" in df.columns:

        result["total_countries"] = (
            df["areaname"]
            .nunique()
        )

    else:

        result["total_countries"] = 0

    if "year" in df.columns:

        result["earliest_year"] = int(
            df["year"].min()
        )

        result["latest_year"] = int(
            df["year"].max()
        )

    else:

        result["earliest_year"] = None
        result["latest_year"] = None

    if "mmr" in df.columns:

        result["average_mmr"] = round(
            df["mmr"].mean(),
            2
        )

        result["minimum_mmr"] = round(
            df["mmr"].min(),
            2
        )

        result["maximum_mmr"] = round(
            df["mmr"].max(),
            2
        )

        result["median_mmr"] = round(
            df["mmr"].median(),
            2
        )

    else:

        result["average_mmr"] = None
        result["minimum_mmr"] = None
        result["maximum_mmr"] = None
        result["median_mmr"] = None

    # Countries that achieved SDG target

    if "sdg_target_achieved" in df.columns:

        latest = get_latest_country_data(
            df
        )

        if not latest.empty:

            result[
                "countries_achieving_target"
            ] = int(
                latest[
                    "sdg_target_achieved"
                ].sum()
            )

        else:

            result[
                "countries_achieving_target"
            ] = 0

    else:

        result[
            "countries_achieving_target"
        ] = 0

    return result


# ============================================================
# LATEST COUNTRY DATA
# ============================================================

def get_latest_country_data(df):
    """
    Get the latest available record for
    every country.
    """

    if "areaname" not in df.columns:
        return pd.DataFrame()

    if "year" not in df.columns:
        return pd.DataFrame()

    latest_year = (
        df.groupby("areaname")["year"]
        .transform("max")
    )

    latest = df[
        df["year"] == latest_year
    ].copy()

    return latest


# ============================================================
# COUNTRY RANKING
# ============================================================

def get_country_rankings(
    df,
    year=None,
    ascending=True
):
    """
    Rank countries according to MMR.

    Lower MMR = better ranking.
    """

    if "mmr" not in df.columns:
        return pd.DataFrame()

    data = df.copy()

    if year is not None:

        data = data[
            data["year"] == year
        ]

    else:

        data = get_latest_country_data(
            data
        )

    if data.empty:
        return data

    ranking_columns = [
        "areaid",
        "areaname",
        "year",
        "mmr"
    ]

    ranking_columns = [
        column
        for column in ranking_columns
        if column in data.columns
    ]

    rankings = data[
        ranking_columns
    ].copy()

    rankings = rankings.sort_values(
        "mmr",
        ascending=ascending
    )

    rankings["rank"] = range(
        1,
        len(rankings) + 1
    )

    return rankings.reset_index(
        drop=True
    )


# ============================================================
# TOP TARGETED / HIGHEST MMR COUNTRIES
# ============================================================

def get_highest_mmr_countries(
    df,
    limit=10,
    year=None
):
    """
    Return countries with the highest MMR.
    """

    rankings = get_country_rankings(
        df,
        year=year,
        ascending=False
    )

    return rankings.head(
        limit
    )


# ============================================================
# LOWEST MMR COUNTRIES
# ============================================================

def get_lowest_mmr_countries(
    df,
    limit=10,
    year=None
):
    """
    Return countries with the lowest MMR.
    """

    rankings = get_country_rankings(
        df,
        year=year,
        ascending=True
    )

    return rankings.head(
        limit
    )


# ============================================================
# MMR TREND
# ============================================================

def get_mmr_trend(
    df,
    country=None
):
    """
    Calculate yearly average MMR.
    """

    data = df.copy()

    if country:

        data = data[
            data["areaname"].str.lower()
            == country.lower()
        ]

    if data.empty:
        return pd.DataFrame()

    if "mmr" not in data.columns:
        return pd.DataFrame()

    trend = (
        data
        .groupby("year", as_index=False)
        ["mmr"]
        .mean()
    )

    trend = trend.sort_values(
        "year"
    )

    return trend


# ============================================================
# COUNTRY TREND
# ============================================================

def get_country_trend(
    df,
    country
):
    """
    Return historical MMR for a specific country.
    """

    if "areaname" not in df.columns:
        return pd.DataFrame()

    data = df[
        df["areaname"].str.lower()
        == country.lower()
    ].copy()

    if data.empty:
        return data

    columns = [
        "areaname",
        "year",
        "mmr",
        "sdg_gap",
        "sdg_status"
    ]

    columns = [
        column
        for column in columns
        if column in data.columns
    ]

    return (
        data[columns]
        .sort_values("year")
        .reset_index(drop=True)
    )


# ============================================================
# CORRELATION ANALYSIS
# ============================================================

def get_correlation(df):
    """
    Calculate correlations between numerical
    maternal-health indicators.
    """

    numeric_columns = [
        "mmr",
        "skilled_birth",
        "antenatal_care",
        "adolescent_birth",
        "health_expenditure"
    ]

    available_columns = [
        column
        for column in numeric_columns
        if column in df.columns
    ]

    if len(available_columns) < 2:

        return pd.DataFrame()

    correlation = (
        df[available_columns]
        .corr()
    )

    return correlation


# ============================================================
# SDG STATUS SUMMARY
# ============================================================

def get_sdg_status_summary(df):
    """
    Count countries according to SDG status.
    """

    if "sdg_status" not in df.columns:
        return {}

    latest = get_latest_country_data(
        df
    )

    summary = (
        latest["sdg_status"]
        .value_counts()
        .to_dict()
    )

    return summary


# ============================================================
# YEARLY STATISTICS
# ============================================================

def get_yearly_statistics(df):
    """
    Calculate yearly maternal health statistics.
    """

    if "year" not in df.columns:
        return pd.DataFrame()

    if "mmr" not in df.columns:
        return pd.DataFrame()

    result = (
        df
        .groupby("year")
        .agg(
            average_mmr=("mmr", "mean"),
            minimum_mmr=("mmr", "min"),
            maximum_mmr=("mmr", "max"),
            median_mmr=("mmr", "median")
        )
        .reset_index()
    )

    return result.sort_values(
        "year"
    )


# ============================================================
# COMPLETE ANALYSIS
# ============================================================

def run_analysis(
    input_file=INPUT_FILE
):
    """
    Run all statistical analysis.
    """

    print("\n")
    print("=" * 60)
    print("MATERNAL HEALTH STATISTICAL ANALYSIS")
    print("=" * 60)

    df = load_features(
        input_file
    )

    overview = get_overview(
        df
    )

    rankings = get_country_rankings(
        df
    )

    trend = get_mmr_trend(
        df
    )

    correlation = get_correlation(
        df
    )

    status = get_sdg_status_summary(
        df
    )

    yearly = get_yearly_statistics(
        df
    )

    print("\nOverview:")
    print(overview)

    print("\nSDG Status:")
    print(status)

    print("\nTop countries by MMR:")
    print(
        get_highest_mmr_countries(
            df,
            limit=10
        )
    )

    print("\nCorrelation:")
    print(correlation)

    return {
        "overview": overview,
        "rankings": rankings,
        "trend": trend,
        "correlation": correlation,
        "sdg_status": status,
        "yearly_statistics": yearly
    }


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    run_analysis()