from telethon import TelegramClient
import time

def send_tg_messages(telegram_config, data):
    api_id = telegram_config["api_id"]
    api_hash = telegram_config["api_hash"]
    
    messages = get_messages(data)

    with TelegramClient('anon', api_id=api_id, api_hash=api_hash) as client:
        # client.send_message(chat, "It's me!", file='/my/photos/me.jpg')
        for message in messages:
            client.loop.run_until_complete(client.send_message(
                'GetAdsByPriceChannel',
                message["car_info"],
                link_preview=False, 
                file=message["photos"]
            ))
            time.sleep(3)

def get_messages(data):
    messages = []
    for car in data:
        photos = get_photos(car)

        price = f"{car["price"]} usd" or "не указана"

        car_info = "\n".join([
            f"**{car["title"]}**",
            f"**Год**: {car["year"]}",
            f"**Цена**: {price}",
            f"**Двигатель**: {car["engine_volume"]}",
            f"**Коробка**: {car["gear_type"]}",
            f"",
            f"[Открыть myauto.ge]({car["url"]})",
        ])

        messages.append({
            "car_info": car_info,
            "photos": photos,
        })
    return messages

def get_photos(car):
    photos = []
    for i in range(car["pic_number"]):
        photo_link = f"https://static.my.ge/myauto/photos/{car["photo"]}/large/{car["id"]}_{i + 1}.jpg"
        photos.append(photo_link)
        
        if i == 9:
            break # больше 10 фоток не лезет в одно сообщение
    return photos