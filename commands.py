from myauto_source import get_myauto_cars
from parser import parse_myauto_ads
from notifier import send_tg_messages
from storage import get_new_cars, save_new_cars
from config_reader import read_config
import json


def start():
    config = read_config()

    myauto_config = config["myauto"]
    telegram_config = config["telegram"]

    data = get_myauto_cars(myauto_config=myauto_config)
    cars = parse_myauto_ads(data=data)

    new_cars = get_new_cars(cars)

    send_tg_messages(telegram_config=telegram_config, data=new_cars)

    save_new_cars(new_cars)


def show_requests():
    pass


def add_reuest(link):
    # https://myauto.ge/ru/s/prodaetsya-mashini-%D0%92%D0%BD%D0%B5%D0%B4%D0%BE%D1%80%D0%BE%D0%B6%D0%BD%D0%B8%D0%BA-2007-2012
    # ?vehicleType=0&bargainType=0&mansNModels=12.1490&vehicleCats=5
    # &yearFrom=2007&yearTo=2012&engineFrom=2.4
    # &engineTo=2.5&currId=1&mileageType=1&fuelTypes=8.9.2
    # &driveTypes=3&customs=1&page=1&layoutId=1
    
    all_params = link.split("?")

    if len(all_params) > 1:
        params = all_params[1].split("&")
        for param in params:
            key, value = param.split("=")
            print(f"{key} {value}")
            # index = [i for i, char in enumerate(key) if char.isupper()]

            # # if len(index) > 0:
            # #     print(f"{key[:index[0]]}_{(key[index[0]:]).lower()}") 


def delete_request():
    pass


def help():
    width = 20
    print(f"""
        {"start":<{width}} send ads to telegram
        {"show requests":<{width}} show current request to myauto.ge
        {"add request":<{width}} add new request to myauto.ge
        {"add delete_request id1, id2, ...":<{width}} delete request to myauto.ge
        {"help":<{width}} show all commands
        {"exit":<{width}} stop cli and exit programm
""")
    

# add_reuest("https://myauto.ge/ru/s/prodaetsya-mashini-%D0%92%D0%BD%D0%B5%D0%B4%D0%BE%D1%80%D0%BE%D0%B6%D0%BD%D0%B8%D0%BA-2007-2012?vehicleType=0&bargainType=0&mansNModels=12.1490&vehicleCats=5&yearFrom=2007&yearTo=2012&engineFrom=2.4&engineTo=2.5&currId=1&mileageType=1&fuelTypes=8.9.2&driveTypes=3&customs=1&page=1&layoutId=1")


def debug_request():
    config = read_config()

    myauto_config = config["myauto"]
    file_name = "debug.json"

    data = get_myauto_cars(myauto_config=myauto_config)
    with open(file_name, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
    print(f"wrote {len(data)} object to the file {file_name}") 