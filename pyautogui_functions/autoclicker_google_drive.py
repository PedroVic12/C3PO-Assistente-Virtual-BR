import argparse
import time
import pyautogui
from rich.console import Console
from rich.live import Live
from rich.panel import Panel
from rich.progress import track

console = Console()

# Failsafe: mover o mouse rapidamente para o canto superior esquerdo aborta o script
pyautogui.FAILSAFE = True


def main():
    # Configura os argumentos da linha de comando
    parser = argparse.ArgumentParser(
        description="CLI de AutoClicker com Rich e PyAutoGUI"
    )
    parser.add_argument(
        "-c",
        "--cliques",
        type=int,
        default=10,
        help="Quantidade de cliques (padrão: 10)",
    )
    parser.add_argument(
        "-i",
        "--intervalo",
        type=float,
        default=0.1,
        help="Intervalo em segundos entre cliques (padrão: 0.1)",
    )
    parser.add_argument(
        "-t",
        "--tempo",
        type=int,
        default=3,
        help="Tempo em segundos para posicionar o mouse (padrão: 3)",
    )
    args = parser.parse_args()

    console.print(
        Panel(
            "[bold yellow]Posicione o mouse onde deseja clicar![/bold yellow]\n"
            "[dim](Dica: jogue o mouse no canto superior esquerdo da tela para cancelar a qualquer momento)[/dim]",
            title="AutoClicker CLI",
            border_style="cyan",
        )
    )

    # Fase 1: Monitorar X e Y ao vivo durante o tempo definido
    inicio = time.time()
    x, y = 0, 0

    with Live(console=console, refresh_per_second=15) as live:
        while True:
            decorrido = time.time() - inicio
            restante = args.tempo - decorrido

            if restante <= 0:
                break

            x, y = pyautogui.position()
            live.update(
                f"⏳ Iniciando em [bold red]{restante:.1f}s[/bold red] | "
                f"Posição atual -> [bold green]X: {x}[/bold green], [bold green]Y: {y}[/bold green]"
            )
            time.sleep(0.05)

    # Captura a posição final exata após os 3 segundos
    x, y = pyautogui.position()
    console.print(
        f"\n🎯 [bold cyan]Posição travada em X={x}, Y={y}[/bold cyan]\n"
    )

    # Fase 2: Executar os cliques na mesma posição com barra de progresso
    try:
        for _ in track(
            range(args.cliques), description="[green]Clicando...[/green]"
        ):
            pyautogui.click(x, y)
            time.sleep(args.intervalo)

        console.print(
            f"\n✅ [bold green]Concluído! {args.cliques} cliques realizados.[/bold green]"
        )

    except pyautogui.FailSafeException:
        console.print(
            "\n🛑 [bold red]Execução abortada pelo usuário (Fail-Safe ativado)![/bold red]"
        )


if __name__ == "__main__":
    main()


