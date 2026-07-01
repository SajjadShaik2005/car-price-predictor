class CarPriceModel:
    """Small deployable model used by the Flask app for car price estimates."""

    def predict(self, rows):
        predictions = []
        for row in rows:
            present_price, kms_driven, fuel_type, seller_type, transmission, owner, car_age = row

            age_factor = max(0.32, 1 - (0.075 * float(car_age)))
            km_factor = max(0.55, 1 - (float(kms_driven) / 220000))
            fuel_bonus = {0: 0.0, 1: 0.45, 2: -0.35}.get(int(fuel_type), 0.0)
            seller_penalty = -0.35 if int(seller_type) == 1 else 0.0
            transmission_bonus = 0.55 if int(transmission) == 1 else 0.0
            owner_penalty = 0.25 * int(owner)

            price = (float(present_price) * age_factor * km_factor) + fuel_bonus
            price += transmission_bonus + seller_penalty - owner_penalty
            predictions.append(round(max(price, 0.25), 2))

        return predictions
