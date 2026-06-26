import pandas as pd
import joblib

from src.utils import create_folders

from src.data_preprocessing import (
    load_data
)

from src.model_training import (
    train_models
)

from src.model_evaluation import (
    evaluate_models
)

from src.marketing_analysis import (
    channel_contribution
)

from src.roi_analysis import (
    calculate_roi
)

from src.visualization import (
    roi_chart,
    feature_importance_chart,
    predicted_vs_actual
)

from src.business_insights import (
    generate_insights
)

from src.recommendation_engine import (
    generate_recommendations
)

# ==================================================
# CREATE PROJECT FOLDERS
# ==================================================

create_folders()

# ==================================================
# LOAD DATASET
# ==================================================

df = load_data(
    "dataset/advertising.csv"
)

if df is None:
    print("Dataset could not be loaded.")
    exit()

# ==================================================
# TRAIN MODELS
# ==================================================

(
    models,
    X_train,
    X_test,
    y_train,
    y_test
) = train_models(df)

# ==================================================
# EVALUATE MODELS
# ==================================================

(
    results,
    best_model
) = evaluate_models(
    models,
    X_test,
    y_test
)

results_df = pd.DataFrame(
    results,
    columns=[
        "Model",
        "R2",
        "MAE",
        "RMSE"
    ]
)

# ==================================================
# SAVE MODEL
# ==================================================

joblib.dump(
    best_model,
    "models/sales_model.pkl"
)

# ==================================================
# MARKETING ANALYSIS
# ==================================================

marketing_report = channel_contribution(df)

marketing_report.to_csv(
    "outputs/marketing_report.csv",
    index=False
)

# ==================================================
# ROI ANALYSIS
# ==================================================

roi_report = calculate_roi(df)

roi_report.to_csv(
    "outputs/roi_report.csv",
    index=False
)

# ==================================================
# GENERATE CHARTS
# ==================================================

print("\nGenerating Charts...")

roi_chart(roi_report)

# Only Random Forest has feature_importances_
if hasattr(best_model, "feature_importances_"):

    feature_importance_chart(
        best_model
    )

predicted_vs_actual(
    best_model,
    X_test,
    y_test
)

# ==================================================
# GENERATE BUSINESS INSIGHTS
# ==================================================

insights = generate_insights(
    marketing_report,
    roi_report
)

# ==================================================
# GENERATE STRATEGY RECOMMENDATIONS
# ==================================================

recommendations = generate_recommendations(
    marketing_report,
    roi_report
)

# ==================================================
# DASHBOARD SUMMARY
# ==================================================

print("\n")
print("=" * 60)
print("MARKETING INTELLIGENCE DASHBOARD")
print("=" * 60)

best_model_name = results_df.loc[
    results_df["R2"].idxmax()
]["Model"]

best_score = results_df["R2"].max()

print("\nDataset Records :", len(df))

print(
    f"\nBest Model : {best_model_name}"
)

print(
    f"R² Score : {best_score:.4f}"
)

top_channel = marketing_report.loc[
    marketing_report["Contribution"].idxmax()
]

print(
    f"\nTop Marketing Channel : "
    f"{top_channel['Channel']}"
)

print(
    f"Contribution : "
    f"{top_channel['Contribution']:.2f}%"
)

highest_roi = roi_report.loc[
    roi_report["ROI"].idxmax()
]

print(
    f"\nHighest ROI Channel : "
    f"{highest_roi['Channel']}"
)

print(
    f"ROI : "
    f"{highest_roi['ROI']:.4f}"
)

print("\nGenerated Files:")

print(
    "✓ outputs/marketing_report.csv"
)

print(
    "✓ outputs/roi_report.csv"
)

print(
    "✓ outputs/business_insights.txt"
)

print(
    "✓ outputs/business_strategy.txt"
)

print(
    "✓ models/sales_model.pkl"
)

print("\nGenerated Charts:")

print(
    "✓ images/roi_comparison.png"
)

print(
    "✓ images/predicted_vs_actual.png"
)

if hasattr(best_model, "feature_importances_"):

    print(
        "✓ images/feature_importance.png"
    )

print("=" * 60)

print(
    "\nAnalysis Completed Successfully."
)

print("=" * 60)