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

SDG_TARGET = 70
TARGET_YEAR = 2030


# ============================================================
# LOAD DATA
# ============================================================

def load_data(
    file_path=INPUT_FILE
):
    """
    Load feature dataset.
    """

    if not os.path.exists(file_path):

        raise FileNotFoundError(
            f"Features file not found: {file_path}"
        )

    return pd.read_csv(
        file_path
    )


# ============================================================
# GET LATEST RECORDS
# ============================================================

def get_latest_records(df):
    """
    Get the latest available observation
    for every country.
    """

    if df.empty:
        return df

    latest_year = (
        df.groupby("areaname")["year"]
        .transform("max")
    )

    return df[
        df["year"] == latest_year
    ].copy()


# ============================================================
# CALCULATE COUNTRY PROGRESS
# ============================================================

def calculate_country_progress(
    country_data
):
    """
    Calculate SDG progress for one country.
    """

    if country_data.empty:

        return None

    country_data = (
        country_data
        .sort_values("year")
    )

    first = country_data.iloc[0]
    latest = country_data.iloc[-1]

    initial_mmr = first["mmr"]
    latest_mmr = latest["mmr"]

    years_elapsed = (
        latest["year"]
        - first["year"]
    )

    # --------------------------------------------------------
    # Historical reduction
    # --------------------------------------------------------

    if initial_mmr > 0:

        reduction_percent = (
            (
                initial_mmr
                - latest_mmr
            )
            /
            initial_mmr
        ) * 100

    else:

        reduction_percent = None

    # --------------------------------------------------------
    # Distance from SDG target
    # --------------------------------------------------------

    gap = (
        latest_mmr
        - SDG_TARGET
    )

    # --------------------------------------------------------
    # Current status
    # --------------------------------------------------------

    if latest_mmr < SDG_TARGET:

        status = "Target Achieved"

    elif latest_mmr <= 100:

        status = "Near Target"

    elif latest_mmr <= 200:

        status = "At Risk"

    else:

        status = "Off Track"

    # --------------------------------------------------------
    # Historical yearly improvement
    # --------------------------------------------------------

    if years_elapsed > 0:

        annual_reduction = (
            initial_mmr
            - latest_mmr
        ) / years_elapsed

    else:

        annual_reduction = 0

    # --------------------------------------------------------
    # Estimated years needed
    # --------------------------------------------------------

    if annual_reduction > 0 and latest_mmr > SDG_TARGET:

        years_needed = (
            latest_mmr
            - SDG_TARGET
        ) / annual_reduction

    else:

        years_needed = 0

    estimated_target_year = (
        latest["year"]
        + years_needed
    )

    # --------------------------------------------------------
    # 2030 projection
    # --------------------------------------------------------

    years_to_2030 = (
        TARGET_YEAR
        - latest["year"]
    )

    projected_mmr_2030 = (
        latest_mmr
        -
        (
            annual_reduction
            * years_to_2030
        )
    )

    projected_mmr_2030 = max(
        0,
        projected_mmr_2030
    )

    projected_target_achieved = (
        projected_mmr_2030
        < SDG_TARGET
    )

    return {
        "country": latest["areaname"],
        "latest_year": int(
            latest["year"]
        ),
        "initial_mmr": round(
            initial_mmr,
            2
        ),
        "latest_mmr": round(
            latest_mmr,
            2
        ),
        "mmr_reduction_percent": round(
            reduction_percent,
            2
        ) if reduction_percent is not None else None,
        "sdg_target": SDG_TARGET,
        "sdg_gap": round(
            gap,
            2
        ),
        "annual_reduction": round(
            annual_reduction,
            2
        ),
        "estimated_target_year": round(
            estimated_target_year,
            1
        ),
        "projected_mmr_2030": round(
            projected_mmr_2030,
            2
        ),
        "projected_target_achieved": bool(
            projected_target_achieved
        ),
        "status": status
    }


# ============================================================
# CALCULATE ALL COUNTRIES
# ============================================================

def calculate_all_progress(df):
    """
    Calculate SDG progress for every country.
    """

    if "mmr" not in df.columns:

        return pd.DataFrame()

    results = []

    for country in (
        df["areaname"]
        .dropna()
        .unique()
    ):

        country_data = df[
            df["areaname"] == country
        ].copy()

        # Need at least one MMR value
        country_data = country_data[
            country_data["mmr"].notna()
        ]

        if country_data.empty:
            continue

        result = calculate_country_progress(
            country_data
        )

        if result:

            results.append(
                result
            )

    return pd.DataFrame(
        results
    )


# ============================================================
# SDG PROGRESS SCORE
# ============================================================

def calculate_progress_score(
    latest_mmr
):
    """
    Convert MMR into a simple 0-100
    SDG progress score.

    Lower MMR = higher score.
    """

    if pd.isna(latest_mmr):
        return None

    if latest_mmr <= SDG_TARGET:
        return 100.0

    # A simple normalized score.
    score = (
        SDG_TARGET
        /
        latest_mmr
    ) * 100

    return round(
        min(score, 100),
        2
    )


# ============================================================
# ADD PROGRESS SCORE
# ============================================================

def add_progress_score(
    progress_df
):
    """
    Add progress score to country results.
    """

    if progress_df.empty:
        return progress_df

    progress_df = progress_df.copy()

    progress_df["progress_score"] = (
        progress_df["latest_mmr"]
        .apply(
            calculate_progress_score
        )
    )

    return progress_df


# ============================================================
# GET COUNTRY PROGRESS
# ============================================================

def get_country_progress(
    df,
    country
):
    """
    Get SDG progress for a specific country.
    """

    country_data = df[
        df["areaname"].str.lower()
        == country.lower()
    ].copy()

    if country_data.empty:

        return None

    result = calculate_country_progress(
        country_data
    )

    if result:

        result["progress_score"] = (
            calculate_progress_score(
                result["latest_mmr"]
            )
        )

    return result


# ============================================================
# GLOBAL PROGRESS
# ============================================================

def get_global_progress(
    progress_df
):
    """
    Calculate global/overall progress using
    the average country MMR.
    """

    if progress_df.empty:

        return {}

    average_mmr = (
        progress_df["latest_mmr"]
        .mean()
    )

    countries_target = (
        progress_df[
            "projected_target_achieved"
        ]
        .sum()
    )

    total_countries = len(
        progress_df
    )

    percentage_target = (
        countries_target
        /
        total_countries
    ) * 100

    return {
        "average_latest_mmr": round(
            average_mmr,
            2
        ),
        "sdg_target": SDG_TARGET,
        "countries_projected_to_achieve": int(
            countries_target
        ),
        "total_countries": int(
            total_countries
        ),
        "percentage_projected_to_achieve": round(
            percentage_target,
            2
        )
    }


# ============================================================
# MAIN
# ============================================================

def run_sdg_analysis(
    input_file=INPUT_FILE
):

    print("\n")
    print("=" * 60)
    print("SDG 3.1 PROGRESS ANALYSIS")
    print("=" * 60)

    df = load_data(
        input_file
    )

    progress = calculate_all_progress(
        df
    )

    progress = add_progress_score(
        progress
    )

    global_progress = get_global_progress(
        progress
    )

    print("\nGlobal Progress:")
    print(
        global_progress
    )

    print("\nCountry Progress:")
    print(
        progress.head(20)
    )

    return {
        "country_progress": progress,
        "global_progress": global_progress
    }


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    run_sdg_analysis()