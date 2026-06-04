<div align="center">
  
# 🌋 VULCAN Enterprise Suite

**Plataforma Profissional de Auditoria de Credenciais e Avaliação de Segurança**

![Version](https://img.shields.io/badge/version-4.0.0-red?style=for-the-badge)
![Python](https://img.shields.io/badge/python-3.10%2B-blue?style=for-the-badge)
![React](https://img.shields.io/badge/react-18-cyan?style=for-the-badge)
![Docker](https://img.shields.io/badge/docker-ready-blue?style=for-the-badge)
![License](https://img.shields.io/badge/license-MIT-green?style=for-the-badge)

O **VULCAN Enterprise** é uma evolução maciça da clássica ferramenta de força-bruta "Cyberghost", agora reescrita do zero utilizando **Clean Architecture**, **Domain-Driven Design (DDD)**, e **AsyncIO**. Focado em alta performance e escalabilidade, ele permite que Red Teams e Auditores de Segurança testem a resiliência de infraestruturas utilizando seus próprios dicionários de forma distribuída.

</div>

---

## ✨ Principais Funcionalidades

- ⚡ **Alta Performance (I/O Assíncrono):** Diferente de scripts tradicionais baseados em `paramiko` e `requests`, o Vulcan usa `asyncssh` e `aiohttp` com Semáforos para realizar milhares de requisições de rede simultâneas.
- 🎯 **CLI Cirúrgica:** A interface de linha de comando agora aceita exclusivamente wordlists fornecidas pelo usuário, otimizando o workflow ofensivo para ambientes enterprise.
- 📊 **Dashboard Web Premium:** Uma interface rica e responsiva em React/TailwindCSS (Modo Escuro nativo) para gerenciamento de campanhas.
- 🔌 **API RESTful:** Backend impulsionado por FastAPI, permitindo a orquestração de ataques e extração de relatórios via integrações de terceiros.
- 🐳 **Pronto para Produção:** Ambientes dockerizados com banco de dados PostgreSQL e integração para Observabilidade (Prometheus/Grafana).

---

## 💻 Como Instalar

Existem duas formas de utilizar o Vulcan Enterprise: via **Docker (Recomendado para uso do Dashboard)** ou via **Instalação Local (Recomendado para uso puramente CLI)**.

### Método 1: Utilizando Docker Compose (Web + API + DB + CLI)
Este método vai subir todo o ecossistema empresarial.

1. Clone o repositório:
```bash
git clone https://github.com/SeuUsuario/Vulcan.git
cd Vulcan/vulcan
```

2. Suba a infraestrutura:
```bash
docker-compose up -d --build
```

- **Dashboard Web:** Acesse `http://localhost:3000`
- **API Swagger:** Acesse `http://localhost:8000/swagger`
- **Grafana (Monitoramento):** Acesse `http://localhost:3001`

### Método 2: Instalação Local (Apenas CLI)
Para operadores focados no terminal que desejam usar a engine de força-bruta localmente.

1. Navegue para o diretório e crie um ambiente virtual:
```bash
cd vulcan
python -m venv venv
```

2. Ative o ambiente virtual:
- **Windows:** `venv\Scripts\activate`
- **Linux/Mac:** `source venv/bin/activate`

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

---

## 🛠️ Como Utilizar (Interface de Linha de Comando)

O uso pelo terminal é simples e direto. O parâmetro `-w` (wordlist) é **obrigatório**.

### Auditoria de Rede (SSH / HTTP)
Ataca um serviço ativo utilizando máxima concorrência assíncrona.
```bash
python -m src.cli.main --target 192.168.0.100 --service ssh --username admin -w minha_wordlist.txt --threads 100
```
*(O parâmetro `--threads` define o limite máximo de conexões simultâneas).*

### Quebra de Hashes Offline
Audita hashes vazados ou dumps do Active Directory localmente.
```bash
python -m src.cli.main --hash 5f4dcc3b5aa765d61d8327deb882cf99 -w rockyou.txt
```

---

## 🏗️ Arquitetura do Projeto

O código-fonte segue estritamente os princípios SOLID:
- `src/core/`: Configurações centrais do sistema.
- `src/domain/`: Modelos de banco de dados (SQLAlchemy) e regras de negócios.
- `src/attacks/`: Interfaces de alto desempenho que conversam com os protocolos de rede.
- `src/api/` e `src/dashboard/`: Camadas de Apresentação (Web).
- `src/cli/`: Camada de Apresentação (Terminal `rich`).

---

## ⚠️ Aviso Legal (Disclaimer)

O Vulcan Enterprise foi projetado **estritamente para uso autorizado**, auditorias de segurança corporativas, pesquisas acadêmicas (TCC) e exercícios formais de Red Team/Pentest.
O uso não autorizado contra sistemas que você não possui ou não tem permissão explícita para testar é **ilegal e antiético**. O criador não se responsabiliza por quaisquer danos causados por operadores imprudentes.

---
<div align="center">
Desenvolvido com 🔴 por Leonardo Pereira
</div>
