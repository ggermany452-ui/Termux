import os
import subprocess
import time
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table

console = Console()

def run_localhost(port):
    if int(port) < 1024:
        console.print(f"\n[bold yellow][!] Port {port} is restricted! Automatically switching to 8080...[/bold yellow]")
        port = "8080"
    console.print(f"\n[bold green][+] Starting Localhost Server on port {port}...[/bold green]")
    try:
        os.system(f"python3 -m http.server {port}")
    except KeyboardInterrupt:
        console.print("\n[red][-] Server stopped.[/red]")

def run_serveo(port):
    if int(port) < 1024:
        port = "8080"
    console.print(f"\n[bold green][+] Starting Serveo Port Forwarding for port {port}...[/bold green]")
    try:
        command = f"ssh -R 80:localhost:{port} serveo.net"
        os.system(command)
    except KeyboardInterrupt:
        console.print("\n[red][-] Serveo tunnel closed.[/red]")

def run_cloudflared(port):
    if int(port) < 1024:
        port = "8080"
    console.print(f"\n[bold green][+] Starting Cloudflared Tunnel for port {port}...[/bold green]")
    try:
        command = f"cloudflared tunnel --url http://localhost:{port}"
        os.system(command)
    except KeyboardInterrupt:
        console.print("\n[red][-] Cloudflared tunnel closed.[/red]")

def main():
    console.clear()
    console.print(Panel.fit(
        "[bold blink white on red] 🚀 [SERVERS] MULTI-FORWARDING MANAGER 🚀 [/bold blink white on red]\n"
        "[bold cyan]Select your preferred tunnel server to host your project[/bold cyan]", 
        border_style="red"
    ))

    table = Table(title="Available Servers Options")
    table.add_column("ID", style="yellow", no_wrap=True)
    table.add_column("Server Type", style="magenta")
    table.add_column("Description", style="green")

    table.add_row("1", "Localhost", "Run server only on your local network.")
    table.add_row("2", "Serveo", "Public URL using SSH port forwarding.")
    table.add_row("3", "Cloudflared", "Secure tunnel by Cloudflare.")
    
    console.print(table)

    choice = Prompt.ask("\n[bold white]Choose the server ID[/bold white]", choices=["1", "2", "3"])
    port = Prompt.ask("[bold white]Enter the Local Port to forward[/bold white]", default="8080")

    if choice == "1":
        run_localhost(port)
    elif choice == "2":
        run_serveo(port)
    elif choice == "3":
        run_cloudflared(port)

if __name__ == "__main__":
    main()
