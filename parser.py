GEAR_TYPES = {
    1: "механика",
    2: "автомат",
    3: "типтроник",
    4: "вариатор",
}

def parse_myauto_ads(data):
    cars = []
    
    for car in data:
        gear_type = GEAR_TYPES.get(car["gear_type_id"], "неизвестно")

        try:
            engine_volume = car["engine_volume"] / 1000
        except:
            engine_volume = "не указан"

        cars.append({
            "id": car["car_id"],
            "photo": car["photo"],
            "pic_number": car["pic_number"],
            "year": car["prod_year"],
            "price": car["price_usd"],
            "gear_type": gear_type,
            "mileage_km": car["car_run_km"],
            "engine_volume": engine_volume,
            "title": f"{car['man_name']} {car['model_name']}",
            "url": f"https://myauto.ge/ru/pr/{car['car_id']}",
        })

    return cars
