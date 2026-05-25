import json
import urllib.request
import urllib.error

URL = 'https://ipinfo.io/json'

try:
    with urllib.request.urlopen(URL, timeout=10) as response:
        data = json.load(response)
        if 'loc' in data and data['loc']:
            latlng = data['loc'].split(',')
            if len(latlng) == 2:
                print([float(latlng[0]), float(latlng[1])])
            else:
                print('Unable to determine location.')
        else:
            print('Unable to determine location.')
except (urllib.error.URLError, urllib.error.HTTPError, ValueError):
    print('Unable to determine location.')

# Removed undefined g variable check
