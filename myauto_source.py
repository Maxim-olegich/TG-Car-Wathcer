import requests

def get_myauto_cars(myauto_config):
    all_data = []

    optional_params = (
        "PriceTo",
        "ProdYearFrom",
        "ProdYearTo",
        "EngineVolumeFrom"
    )

    for maker in myauto_config["cars"].values():
        params = {
            "TypeID": 0,
            "ForRent": 0,
            "Mans": maker["Mans"],
            "MileageType": 1,
            "Customs": 1,
            "MansByIds": maker["MansByIds"],
            "ModelsByIds": maker["ModelsByIds"],
        }
        
        for param_name in optional_params:
            value = maker.get(param_name)

            if value:
                params[param_name] = value
        
        page = 1
        while True:
            params["Page"] = page
            data = request(myauto_config["url"], params=params).json()["data"]

            all_data.extend(data["items"])

            if page >= data["meta"]["last_page"]:
                break
            
            page += 1


    print(f"Recieved {len(all_data)} cars from myauto.ge")

    return all_data



def request(url, params):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:150.0) Gecko/20100101 Firefox/150.0",
        "Accept": "*/*",
    }

    return requests.get(url, params=params, headers=headers)