import os
from dotenv import load_dotenv
load_dotenv()

WIKI_URL = os.getenv("WIKI_URL")
PARAMS = {
    "action":"query",
    "list":"categorymembers",
    "cmtitle":"Cat%C3%A9gorie%3APhotos",
    "cmlimit":"max",
    "format":"json"
}