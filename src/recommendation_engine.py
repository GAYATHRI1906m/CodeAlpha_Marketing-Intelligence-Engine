def generate_recommendations(
    contribution_df,
    roi_df
):

    top_channel = contribution_df.loc[
        contribution_df["Contribution"].idxmax()
    ]

    low_channel = contribution_df.loc[
        contribution_df["Contribution"].idxmin()
    ]

    best_roi = roi_df.loc[
        roi_df["ROI"].idxmax()
    ]

    recommendations = [

        f"Best Performing Channel: {top_channel['Channel']}",

        f"Increase investment in {top_channel['Channel']}.",

        f"Highest ROI Channel: {best_roi['Channel']}",

        f"Reduce spending on {low_channel['Channel']}.",

        "Maintain a balanced marketing mix."
    ]

    with open(
        "outputs/business_strategy.txt",
        "w"
    ) as file:

        for item in recommendations:
            file.write(item + "\n")

    return recommendations