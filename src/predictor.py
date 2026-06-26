import joblib

def predict_sales():

    model = joblib.load(
        "models/sales_model.pkl"
    )

    tv = float(
        input("TV Budget: ")
    )

    radio = float(
        input("Radio Budget: ")
    )

    newspaper = float(
        input("Newspaper Budget: ")
    )

    prediction = model.predict(
        [[tv,radio,newspaper]]
    )

    print(
        "\nPredicted Sales:",
        round(prediction[0],2)
    )