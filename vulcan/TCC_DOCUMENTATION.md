# Documentação de TCC - VULCAN Enterprise

**Título:** VULCAN Enterprise: Uma Abordagem Moderna e Distribuída para Auditoria de Credenciais e Avaliação de Exposição
**Autor:** Leonardo Pereira

## 1. Introdução e Justificativa Técnica
A segurança da informação atual exige ferramentas que consigam avaliar de forma eficaz a exposição de credenciais através de múltiplos vetores de ataque. O VULCAN original operava como um script monolítico bloqueante (I/O Bound). Esta nova arquitetura resolve o problema da escalabilidade ao adotar o **Domain-Driven Design (DDD)** e programação assíncrona profunda (`asyncio`), permitindo milhares de avaliações simultâneas de rede.

## 2. Arquitetura de Software
O projeto foi refatorado utilizando os princípios da **Clean Architecture**. A divisão ocorreu da seguinte forma:
- **Core:** Configurações centralizadas e gestão de estado.
- **Domain:** Entidades (`TargetProfile`, `GeneratorRules`, Modelos SQLAlchemy).
- **Attacks (Infrastructure Adapters):** Interfaces de alto desempenho (`aiohttp`, `asyncssh`) para testar vetores de rede.
- **Intelligence:** Algoritmos complexos combinatórios (`itertools`) para geração de dicionários baseados em OSINT.

### Padrões Adotados
1. **Repository Pattern:** Via SQLAlchemy ORM para isolar lógicas de acesso a dados.
2. **Strategy Pattern:** Utilizado internamente pelos módulos de ataque (HashCracker).
3. **Builder Pattern:** Para construção de wordlists direcionadas.

## 3. Melhorias de Desempenho
A alteração de `paramiko` e `requests` tradicionais para `asyncssh` e `aiohttp` junto com `asyncio.Semaphore` reduziu o overhead de bloqueio de thread de SO. Isso significa que, em vez de aguardar a resposta de rede (RTT - Round Trip Time) passivamente, a thread executa as próximas conexões pendentes, aumentando o "Throughput" de senhas testadas por segundo em ordens de magnitude.

## 4. Segurança e Engenharia Contínua
Foi implementado **Type Hinting** (`pydantic`) agressivo para eliminar "Type Errors" em runtime. Além de validação de dados limpos no endpoint de API (`FastAPI`), impedindo injeções e DoS. A integração contínua conta com `Ruff`, `Black`, `Bandit` e `Pytest`.

## 5. Casos de Uso
1. **Red Team:** Geração de dicionários "Spear-phishing" via profiling e ataque velado.
2. **Blue Team:** Auditoria de políticas de senha do Active Directory corporativo através do crackeamento de dumps NTLM usando a inteligência de mutações.
