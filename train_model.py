import pickle
from pathlib import Path

from model import CarPriceModel


BASE_DIR = Path(__file__).resolve().parent


def main():
    trained_model = CarPriceModel()
    with open(BASE_DIR / "car_price_model.pkl", "wb") as file:
        pickle.dump(trained_model, file)
    print("Model saved as car_price_model.pkl")


if __name__ == "__main__":
    main()
