import json
from urllib.request import urlopen

def get_location():
    try:
        with urlopen('https://ipinfo.io/json', timeout=5) as response:
            data = json.load(response)
            loc = data.get('loc')
            if loc:
                lat, lng = loc.split(',')
                return f"https://www.google.com/maps?q={lat},{lng}"
    except Exception:
        pass

    return "Location Not Found"