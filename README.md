# 🏠 HomeLab — Ambiente Centralizado de Ferramentas e Serviços

O **HomeLab** é um projeto pessoal de infraestrutura desenvolvido com o objetivo de reunir e executar diferentes ferramentas e serviços em um ambiente centralizado, utilizando Docker e conteinerização.

A estrutura do projeto é baseada em uma arquitetura modular, na qual cada aplicação possui sua própria implementação e configuração, permitindo que os serviços sejam executados e gerenciados de maneira independente.

O ambiente utiliza Docker e Docker Compose para organizar a execução dos containers, padronizar configurações e simplificar o gerenciamento das aplicações.

O HomeLab também funciona como um laboratório prático de desenvolvimento e infraestrutura, permitindo aplicar conhecimentos em Python, Docker, redes, administração de sistemas e gerenciamento de serviços.

Cada ferramenta integrada ao ambiente possui uma finalidade específica e pode ser utilizada de forma independente, mantendo a organização e a separação entre os componentes do projeto.

**Objetivo:** desenvolver e manter um ambiente pessoal de serviços conteinerizados, centralizando ferramentas úteis em uma infraestrutura organizada, modular e de fácil gerenciamento.

---


# 🛡️ PyHole — Bloqueador de Anúncios via DNS Local

O **PyHole** é um serviço de filtragem DNS desenvolvido em Python e executado em um container Docker. Seu objetivo é bloquear anúncios, rastreadores e domínios indesejados por meio de uma lista de bloqueio personalizável.

O serviço atua como um servidor DNS local: recebe as consultas realizadas pelas aplicações do sistema, verifica se o domínio solicitado está presente na blacklist e toma uma decisão com base nessa verificação.

Quando um domínio é identificado como bloqueado, o servidor retorna o endereço `0.0.0.0`, impedindo sua resolução normal. Caso contrário, a consulta é encaminhada ao DNS público do Google (`8.8.8.8`), que retorna a resolução do domínio solicitado.

### ⚙️ Funcionamento

1. Uma aplicação solicita a resolução de um domínio.
2. A consulta é encaminhada ao servidor DNS local.
3. O PyHole verifica o domínio na lista de bloqueio.
4. Se estiver bloqueado, retorna `0.0.0.0`.
5. Se estiver permitido, encaminha a consulta ao DNS do Google.
6. A resposta recebida é devolvida à aplicação solicitante.

### Gerenciamento da blacklist

O projeto utiliza o arquivo `blacklist.json` como base de domínios bloqueados.

A lista pode ser personalizada manualmente, permitindo adicionar ou remover domínios conforme a necessidade do usuário.

Também acompanha o projeto o script `generate_blacklist.py`, responsável por obter e processar listas de bloqueio externas.

Como fonte inicial, foi utilizado o projeto [StevenBlack/hosts](https://github.com/StevenBlack/hosts), que disponibiliza listas consolidadas de domínios associados a anúncios, rastreadores e outros conteúdos indesejados.

É possível utilizar outras variantes de listas disponibilizadas pelo projeto original ou criar uma blacklist própria.

### Tecnologias utilizadas

- **Python:** implementação da lógica do servidor DNS.
- **dnslib:** biblioteca utilizada para manipulação de mensagens e respostas DNS.
- **Docker:** execução isolada do serviço em container.
- **Docker Compose:** configuração e gerenciamento do ambiente.
- **JSON:** armazenamento e gerenciamento da lista de bloqueio.
- **Google Public DNS:** servidor externo utilizado para encaminhamento das consultas permitidas.

### Estrutura do projeto

```text
PyHole/
│
├── blacklist.json
├── Dockerfile
├── generate_blacklist.py
├── requirements.txt
└── server.py
```

| Arquivo | Descrição |
|---|---|
| `server.py` | Implementação do servidor DNS e da lógica de filtragem. |
| `blacklist.json` | Lista de domínios que devem ser bloqueados. |
| `generate_blacklist.py` | Script de obtenção e processamento de listas externas. |
| `Dockerfile` | Define a construção da imagem Docker. |
| `requirements.txt` | Dependências Python necessárias. |

### Requisitos

- Docker Desktop no Windows ou Docker Engine no Linux.
- Docker Compose.
- Sistema operacional com suporte à configuração de DNS local.

### Instalação e execução

Clone o repositório e acesse o diretório do projeto:

```bash
git clone <URL_DO_REPOSITORIO>
cd HomeLab
```

Inicie o ambiente:

```bash
docker compose up -d --build
```

Verifique o estado do container:

```bash
docker compose ps
```


### Configuração de rede

**Importante: para utilizar o PyHole, é necessário configurar o DNS da interface de rede do próprio computador para `127.0.0.1`.**

Essa configuração direciona as consultas DNS locais para o servidor executado pelo PyHole.

- **Windows:** configure `127.0.0.1` como servidor DNS preferencial nas propriedades IPv4 da conexão de rede.
- **Linux:** configure `127.0.0.1` como servidor DNS da conexão de rede utilizada.

O serviço foi projetado para utilização local, sem necessidade de modificar as configurações do roteador ou interferir nos demais dispositivos da rede.

### Capturas de tela

![Fluxograma do PyHole](https://github.com/user-attachments/assets/17407b89-3095-427c-981f-1e8da9066991)

**Execução e funcionamento do servidor DNS**

![Execução do PyHole](https://github.com/user-attachments/assets/22b9b6e2-f9cd-4212-b468-63547898b4a9)

---

*O PyHole é o primeiro serviço desenvolvido e integrado ao ecossistema HomeLab. Novas ferramentas e funcionalidades serão incorporadas gradualmente ao projeto.*
