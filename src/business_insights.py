def generate_insights(
    contribution_df,
    roi_df
):

    best_channel = contribution_df.sort_values(
        "Contribution",
        ascending=False
    ).iloc[0]

    weakest_channel = contribution_df.sort_values(
        "Contribution"
    ).iloc[0]

    insights = [

        f"{best_channel['Channel']} has the strongest impact on sales.",

        f"{weakest_channel['Channel']} contributes least to revenue.",

        "A balanced TV and Radio strategy improves sales performance.",

        "Advertising effectiveness varies significantly across channels.",

        "Data-driven budget allocation can improve ROI."
    ]

    with open(
        "outputs/business_insights.txt",
        "w"
    ) as file:

        for insight in insights:
            file.write(insight + "\n")

    return insights