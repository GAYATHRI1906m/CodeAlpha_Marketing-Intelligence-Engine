import pandas as pd

def load_data(filepath):

    try:
        df = pd.read_csv(filepath)

        if df.isnull().sum().sum() > 0:
            df = df.dropna()

        return df

    except Exception as e:
        print("Error Loading Dataset:", e)
        return None