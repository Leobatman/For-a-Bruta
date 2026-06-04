"""
VULCAN Enterprise Command Line Interface.
Focused on high-performance execution of user-provided wordlists.
"""
import argparse
import sys
import asyncio
import os
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from src.core.config import config
from src.attacks.network_attacker import NetworkAttacker, TargetConfig
from src.attacks.hash_cracker import HashCracker

console = Console()

def print_banner():
    banner_text = f"""
██╗   ██╗██╗   ██╗██╗      █████╗  ██████╗███╗   ██╗
██║   ██║██║   ██║██║     ██╔══██╗██╔════╝████╗  ██║
██║   ██║██║   ██║██║     ███████║██║     ██╔██╗ ██║
╚██╗ ██╔╝██║   ██║██║     ██╔══██║██║     ██║╚██╗██║
 ╚████╔╝ ╚██████╔╝███████╗██║  ██║╚██████╗██║ ╚████║
  ╚═══╝   ╚═════╝ ╚══════╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═══╝

    VULCAN Enterprise Suite v{config.version}
    High-Performance Credential Auditing Engine
    """
    console.print(Panel.fit(banner_text, style="bold red", border_style="red"))
    console.print("[yellow][!] USE APENAS EM AMBIENTES AUTORIZADOS[/yellow]\n")

async def run_network_attack(args, passwords):
    attacker = NetworkAttacker()
    target = TargetConfig(
        host=args.target,
        port=args.port or (22 if args.service == 'ssh' else 80),
        service=args.service,
        username=args.username,
        max_concurrent=args.threads
    )
        
    with console.status(f"[bold cyan]Atacando {target.host}:{target.port} ({target.service}) com {len(passwords)} senhas...[/bold cyan]"):
        if args.service == 'ssh':
            result = await attacker.run_ssh_brute(target, passwords)
        elif args.service == 'http':
            result = await attacker.run_http_brute(target, passwords)
        else:
            console.print("[red]Serviço não suportado na CLI atual.[/red]")
            return

    if result.success:
        console.print(f"\n[bold green][+] SENHA ENCONTRADA![/bold green]")
        
        table = Table(title="Resultados da Auditoria")
        table.add_column("Host", style="cyan")
        table.add_column("Serviço", justify="center")
        table.add_column("Usuário", style="magenta")
        table.add_column("Senha", style="green", no_wrap=True)
        
        table.add_row(result.host, result.service.upper(), result.username, result.password)
        console.print(table)
    else:
        console.print("\n[red][-][/red] Senha não encontrada no dicionário fornecido.")

def run_hash_attack(args, passwords):
    """Executa ataque contra hashes usando a wordlist fornecida."""
    console.print("[cyan][*][/cyan] Iniciando auditoria offline de Hashes...")
    console.print(f"[cyan][*][/cyan] Hash Alvo: {args.hash}")
    htype = HashCracker.identify_hash(args.hash)
    console.print(f"[cyan][*][/cyan] Algoritmo Detectado/Forçado: {args.algorithm or htype}")
    
    algo = args.algorithm or htype
    if algo == 'unknown' and not args.algorithm:
        console.print("[red]Erro: Não foi possível identificar o hash. Use --algorithm.[/red]")
        sys.exit(1)

    with console.status(f"[bold cyan]Processando {len(passwords)} senhas contra o hash...[/bold cyan]"):
        for pwd in passwords:
            hashed = HashCracker.advanced_hash(pwd, algorithm=algo)
            if hashed == args.hash:
                console.print(f"\n[bold green][+] HASH QUEBRADO![/bold green]")
                console.print(f"[green]Senha Original:[/green] [bold white]{pwd}[/bold white]")
                return
                
    console.print("\n[red][-][/red] Nenhuma senha do dicionário correspondeu ao hash.")

def main():
    parser = argparse.ArgumentParser(description="VULCAN Enterprise - Engine de Força-Bruta Baseada em Dicionário")
    
    parser.add_argument("-w", "--wordlist", required=True, help="Caminho obrigatório para a wordlist do usuário")
    
    # Grupo de Ataque de Rede
    net_group = parser.add_argument_group("Ataques de Rede")
    net_group.add_argument("--target", help="IP ou Host Alvo")
    net_group.add_argument("--service", choices=["ssh", "http"], help="Serviço de rede para atacar")
    net_group.add_argument("--username", help="Nome de usuário para o ataque")
    net_group.add_argument("--port", type=int, help="Porta customizada do alvo")
    net_group.add_argument("--threads", type=int, default=50, help="Nível de concorrência simultânea (async)")
    
    # Grupo de Hash
    hash_group = parser.add_argument_group("Ataques de Hash")
    hash_group.add_argument("--hash", help="Hash alvo para quebra offline")
    hash_group.add_argument("--algorithm", help="Forçar um algoritmo (md5, sha1, sha256, ntlm, etc)")
    
    args = parser.parse_args()
    print_banner()
    
    # Valida e carrega a wordlist do usuário
    if not os.path.exists(args.wordlist):
        console.print(f"[red]Erro: O arquivo de wordlist '{args.wordlist}' não foi encontrado.[/red]")
        sys.exit(1)
        
    try:
        with open(args.wordlist, 'r', encoding='utf-8', errors='ignore') as f:
            passwords = [line.strip() for line in f.readlines() if line.strip()]
    except Exception as e:
        console.print(f"[red]Erro ao ler a wordlist: {e}[/red]")
        sys.exit(1)
        
    if not passwords:
        console.print("[red]Erro: A wordlist fornecida está vazia.[/red]")
        sys.exit(1)

    # Roteamento da Execução
    if args.service:
        # Ataque de Rede
        if not args.target or not args.username:
            console.print("[red]Erro: Para ataques de rede (--service), você deve fornecer --target e --username.[/red]")
            sys.exit(1)
        asyncio.run(run_network_attack(args, passwords))
        
    elif args.hash:
        # Ataque de Hash
        run_hash_attack(args, passwords)
        
    else:
        console.print("[red]Erro: Você deve especificar um alvo de rede (--service) ou um hash (--hash).[/red]")
        parser.print_help()

if __name__ == "__main__":
    main()
