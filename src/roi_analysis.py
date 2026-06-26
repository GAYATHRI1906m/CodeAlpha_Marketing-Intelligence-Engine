import pandas as pd

def calculate_roi(df):

    report = []

    for column in [
        "TV",
        "Radio",
        "Newspaper"
    ]:

        spend = df[column].sum()

        sales = df["Sales"].sum()

        roi = sales/spend

        report.append(
            [
                column,
                round(spend,2),
                round(roi,4)
            ]
        )

    return pd.DataFrame(
        report,
        columns=[
            "Channel",
            "Spend",
            "ROI"
        ]
    )
def roi_chart(
    roi_df
):

    plt.figure(figsize=(8,5))

    plt.bar(
        roi_df["Channel"],
        roi_df["ROI"]
    )

    plt.title(
        "ROI Comparison"
    )

    plt.tight_layout()

    plt.savefig(
        "images/roi_comparison.png"
    )

    plt.close()