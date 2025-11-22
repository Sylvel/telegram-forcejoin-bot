# utils.py
from config import REQUIRED_CHANNELS

def format_channels_links():
    links = ""
    for cid in REQUIRED_CHANNELS:
        links += f"https://t.me/c/{str(cid)[4:]}\n"
    return links
