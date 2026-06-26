import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def feature_importance_chart(model):

    importance = model.feature_importances_

    features = [
        "TV",
        "Radio",
        "Newspaper"
    ]

    df = pd.DataFrame({
        "Feature": features,
        "Importance": importance
    })

    df = df.sort_values(
        "Importance",
        ascending=False
    )

    plt.figure(figsize=(8,5))

    plt.bar(
        df["Feature"],
        df["Importance"]
    )

    plt.title(
        "Advertising Channel Importance"
    )

    plt.tight_layout()

    plt.savefig(
        "images/feature_importance.png"
    )

    plt.close()


def roi_chart(roi_df):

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


def predicted_vs_actual(
    model,
    X_test,
    y_test
):

    predictions = model.predict(
        X_test
    )

    plt.figure(figsize=(8,6))

    plt.scatter(
        y_test,
        predictions
    )

    plt.xlabel(
        "Actual Sales"
    )

    plt.ylabel(
        "Predicted Sales"
    )

    plt.title(
        "Predicted vs Actual Sales"
    )

    plt.tight_layout()

    plt.savefig(
        "images/predicted_vs_actual.png"
    )

    plt.close()