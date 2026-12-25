import requests
import os
from dotenv import load_dotenv

def retrieve_next_img():
    try:
        print(">> Retrieving the name of the new daily image")
        with open("next_img.txt","r") as file:
            return file.readlines()[0]
    except:
        return None

def build_lua_request(imgtitle):
    if imgtitle is None:
        return
    print(">> Building Lua return statement")
    CHS = [
        "-- Ce module est essentiel pour la section Image du jour de l'Accueil",
        "",
        "-- ATTENTION ! Ce module est modifié automatiquement par un bot",
        "-- MERCI DE NE PAS ÉDITER CE MODULE au risque de casser la logique automatique !!!",
        "--",
        "-- En cas de besoin, se référer au repo : https://github.com/HiAbdounour/dailybot",
        "",
        "return {",
        f"[[{imgtitle}]]",
        "}"
    ]
    return "\n".join(CHS)

# // apparently we need a special character-treatment for Lua requests

def get_token(session:requests.Session,url,tktyp):
    try:
        resp = session.get(url,params={
            "action":"query",
            "meta":"tokens",
            "type":tktyp,
            "format":"json"
        })
        return resp.json()["query"]["tokens"]["logintoken"]
    except:
        return "ThisIsNotAValidToken"

def open_img_session(session:requests.Session):
    load_dotenv()
    target = os.getenv("WIKIAPI_URL")
    botname = os.getenv("IMGBOT_NAME")
    passwrd = os.getenv("IMGBOT_PASSWORD")
    if target is None or botname is None or passwrd is None:
        print(">> Cannot retrieve credentials. Image not updated.")
        return
    return session.post(target,data={
        "action":"login",
        "lgname":botname,
        "lgpassword":passwrd,
        "lgtoken":get_token(session,target,"login"),
        "format":"json"
    })


if __name__=="__main__":
    print(">> Configuring session for DailyImagesUpdater")
    s = requests.session()
    s.headers.update({
        "User-Agent": "dailybot/1.0 (https://github.com/HiAbdounour/dailybot IvecoClasse on Miraheze)"
    })
    resp = open_img_session(s)
    if resp is None or resp.status_code!=200:
        print(">> Something bad happened")
    else:
        print(">> Ongoing update")
        load_dotenv()
        url = os.getenv("WIKIAPI_URL")
        if url is not None:
            upd = s.post(url,data={
                "action": "edit",
                "title": "Module:DailyImages",
                "text": build_lua_request(retrieve_next_img()),
                "summary": "MàJ Image du Jour",
                "bot": "true",
                "format": "json",
                "token": get_token(s,url,"csrf")
            })
            if upd is None or upd.status_code!=200:
                print(">> Cannot push changes to the wiki")
            else:
                print(">> Successfully pushed changes to the wiki")
        else:
            print("--") # normally don't go there if resp works