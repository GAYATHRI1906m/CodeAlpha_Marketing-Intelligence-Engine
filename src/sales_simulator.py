import pandas as pd

def simulate_growth(model):

    print("\nSALES GROWTH SIMULATOR")

    tv = float(input("Current TV Budget: "))
    radio = float(input("Current Radio Budget: "))
    newspaper = float(input("Current Newspaper Budget: "))

    increase = float(
        input(
            "Increase TV Budget by (%): "
        )
    )

    current_sales = model.predict(
        [[tv, radio, newspaper]]
    )[0]

    new_tv = tv * (1 + increase / 100)

    future_sales = model.predict(
        [[new_tv, radio, newspaper]]
    )[0]

    growth = (
        (future_sales - current_sales)
        / current_sales
    ) * 100

    print("\nRESULTS")
    print(f"Current Sales: {current_sales:.2f}")
    print(f"Future Sales: {future_sales:.2f}")
    print(f"Growth: {growth:.2f}%")
    