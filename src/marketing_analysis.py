import pandas as pd

def channel_contribution(df):

    total = (
        df["TV"].sum()
        + df["Radio"].sum()
        + df["Newspaper"].sum()
    )

    report = {

        "TV":
        (df["TV"].sum()/total)*100,

        "Radio":
        (df["Radio"].sum()/total)*100,

        "Newspaper":
        (df["Newspaper"].sum()/total)*100
    }

    return pd.DataFrame(
        report.items(),
        columns=[
            "Channel",
            "Contribution"
        ]
    )