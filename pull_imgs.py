import json
from random import choice as ch

def open_json():
    print(f">> Opening imgs.json file")
    try:
        with open("imgs.json","r") as file:
            data = json.load(file)
    except Exception as e:
        print(">> An error occurred : cannot open imgs.json")
        print(f"Traceback : {e.__traceback__}")
        return None
    else:
        print(">> Successfully retrieved images")
        return data

def pick_random_image(data):
    if data is None:
        print(">> Cannot pick random image because of empty data")
        return
    print(">> Picking a random image")
    elem = ch(data['query']['categorymembers'])
    return elem['title'] # access to the title of the image



if __name__=="__main__":
    with open("next_img.txt","w") as file:
        print(">> Saving the image to push")
        img = pick_random_image(open_json())
        if img is not None:
            file.write(img)
        else:
            print(">> WARNING : No image to send")

