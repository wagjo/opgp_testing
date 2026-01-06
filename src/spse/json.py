import json
import urllib.request

def load_json(url):
    req = urllib.request.Request(url)
    with urllib.request.urlopen(url) as response:
        s = response.read().decode('utf-8')
        parsed = json.loads(s)
        return parsed
