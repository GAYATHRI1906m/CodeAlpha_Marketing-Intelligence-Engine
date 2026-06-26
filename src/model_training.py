from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.ensemble import GradientBoostingRegressor

def train_models(df):

    X = df[["TV","Radio","Newspaper"]]
    y = df["Sales"]

    X_train,X_test,y_train,y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    models = {

        "Linear Regression":
            LinearRegression(),

        "Random Forest":
            RandomForestRegressor(
                n_estimators=100,
                random_state=42
            ),

        "Gradient Boosting":
            GradientBoostingRegressor(
                random_state=42
            )
    }

    trained_models = {}

    for name, model in models.items():

        model.fit(X_train,y_train)

        trained_models[name] = model

    return (
        trained_models,
        X_train,
        X_test,
        y_train,
        y_test
    )