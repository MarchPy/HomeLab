import json


with open("blacklist.json", "r") as f:
    data = set(json.load(f)["urls"]) # Carrega a lista de domínios bloqueados do arquivo blacklist.json


    

def main():
    file_path = input("Digite o caminho do arquivo de blacklist (ex: blacklist.txt): ")
    try:
        with open(file_path, "r") as f:
            lines = f.readlines()
            domain = set(domain.split()[1] for domain in lines if domain.startswith("0.0.0.0"))
            
    except FileNotFoundError:
        print("Arquivo não encontrado.")
        return

    data.update(domain)

    with open("blacklist.json", "w") as f:
        json.dump({"urls": list(sorted(data))}, f, indent=4)

if __name__ == "__main__":
    main()
    