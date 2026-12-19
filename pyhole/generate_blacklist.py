import json
import requests

with open("blacklist.json", "r") as f:
    data = set(json.load(f)["urls"]) # Carrega a lista de domínios bloqueados do arquivo blacklist.json


def main():
    domain = set()
    for line in requests.get(url="https://raw.githubusercontent.com/StevenBlack/hosts/master/alternates/fakenews-gambling-social/hosts", allow_redirects=True, timeout=10)\
        .content.decode("utf-8")\
            .splitlines():
        
        if line.startswith("0.0.0.0"):
            domain.add(line.split()[1])
            
        
    data.update(domain)

    with open("blacklist.json", "w") as f:
        json.dump({"urls": list(sorted(data))}, f, indent=4)

if __name__ == "__main__":
    main()
    