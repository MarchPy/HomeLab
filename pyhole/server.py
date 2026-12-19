import os
import json
import socket
import hashlib
from dnslib import DNSRecord, RR, A


PORT = 5300 # Porta que o servidor DNS irá escutar
hash_blacklist = None # Variável global para armazenar o hash da blacklist
last_change_file = None # Variável global para armazenar a data da última modificação do arquivo blacklist.json


def check_hash():
    global hash_blacklist
    current_hash = hashlib.sha256(open("blacklist.json", "rb").read()).hexdigest() # Calcula o hash da blacklist.json
    if current_hash != hash_blacklist: # Verifica se o hash da blacklist.json mudou desde a última verificação
        hash_blacklist = current_hash # Atualiza o hash da blacklist.json
        return True # Retorna True se o hash mudou
    else:
        return False # Retorna False se o hash não mudou

    
def check_file_change():
    global last_change_file
    
    try:
        current_change_file = os.path.getmtime("blacklist.json") # Obtém a data da última modificação do arquivo blacklist.json
        
        if last_change_file is None or current_change_file != last_change_file: # Verifica se o arquivo foi modificado desde a última verificação
            last_change_file = current_change_file # Atualiza a data da última modificação do arquivo blacklist.json
            return True # Retorna True se o arquivo foi modificado
        return False # Retorna False se o arquivo não foi modificado

    except FileNotFoundError:
        print("Arquivo blacklist.json não encontrado. Nenhum domínio será bloqueado.")
        return False
        

def load_blacklist():
    global hash_blacklist
    global last_change_file
    
    try:
        with open("blacklist.json", "r") as f:
            blocked_domains = set(json.load(f)["urls"]) # Carrega a lista de domínios bloqueados do arquivo blacklist.json
            last_change_file = os.path.getmtime("blacklist.json") # Obtém a data da última modificação do arquivo blacklist.json
            hash_blacklist = hashlib.sha256(open("blacklist.json", "rb").read()).hexdigest() # Calcula o hash da blacklist.json
           
            return blocked_domains
    
    
    except FileNotFoundError:
        print("Arquivo blacklist.json não encontrado. Nenhum domínio será bloqueado.")
        return set()


def main():
    blocked_domains = load_blacklist() # Carrega a lista de domínios bloqueados
    
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM) # AF_INET = IPv4, SOCK_DGRAM = UDP
    sock.bind(("0.0.0.0", PORT)) # Abre a porta 5300 para escutar requisições DNS
    print(f"DNS ouvindo na porta {PORT}...")

    while True:
        data, client = sock.recvfrom(512) # Recebe a requisição DNS do cliente
        if check_file_change(): # Verifica se o arquivo blacklist.json foi modificado
            if check_hash(): # Verifica se o hash da blacklist.json mudou
                blocked_domains = load_blacklist() # Recarrega a lista de domínios bloqueados
                print("Blacklist atualizada.")

        
        
        query = DNSRecord.parse(data) # Analisa a requisição DNS recebida
        domain = str(query.q.qname).rstrip('.') # Obtém o domínio solicitado na requisição DNS
        print(f"Requisição DNS recebida para o domínio: {domain} do cliente: {client[0]}:{client[1]}") # Imprime o domínio solicitado e o endereço do cliente
        
        
        if domain in blocked_domains: # Verifica se o domínio solicitado está na lista de domínios bloqueados
            print(f"Domínio {domain} está bloqueado.")
            reply = query.reply() # Cria uma resposta DNS para o cliente
            reply.add_answer(RR(domain, rdata=A("0.0.0.0"), ttl=60)) # Adiciona uma resposta DNS com o endereço IP
            sock.sendto(reply.pack(), client) # Envia a resposta de volta para o cliente
            continue 
            
        
        up = socket.socket(socket.AF_INET, socket.SOCK_DGRAM) # Cria um novo socket para enviar a requisição para o servidor DNS real
        up.settimeout(10) # Define um timeout de 5 segundos para a resposta do servidor DNS real
        up.sendto(data, ("8.8.8.8", 53)) # Envia a requisição para o servidor DNS real (Cloudflare)
        response, _ = up.recvfrom(4096) # Recebe a resposta do servidor DNS real
        up.close() # Fecha o socket que enviou a requisição para o servidor DNS real
        sock.sendto(response, client) # Envia a resposta de volta para o cliente
        
        
if __name__ == "__main__":
    main()
