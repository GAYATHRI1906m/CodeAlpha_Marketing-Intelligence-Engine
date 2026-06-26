from sklearn.metrics import (
    r2_score,
    mean_absolute_error,
    mean_squared_error
)

import numpy as np

def evaluate_models(
    models,
    X_test,
    y_test
):

    results = []

    best_score = -999

    best_model = None

    for name, model in models.items():

        predictions = model.predict(X_test)

        r2 = r2_score(
            y_test,
            predictions
        )

        mae = mean_absolute_error(
            y_test,
            predictions
        )

        rmse = np.sqrt(
            mean_squared_error(
                y_test,
                predictions
            )
        )

        results.append(
            [name,r2,mae,rmse]
        )

        if r2 > best_score:
            best_score = r2
            best_model = model

    return (
        results,
        best_model
    )