import typer
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.rule import Rule
from src.debate import run_debate

load_dotenv()
app = typer.Typer()
console = Console()


@app.command()
def main(
    topic: str = typer.Option(..., "--topic", "-t", help="Debate topic"),
    rounds: int = typer.Option(3, "--rounds", "-r", help="Number of rounds"),
):
    console.print(f"\n[bold cyan]TOPIC:[/bold cyan] {topic}")
    console.print(f"[bold cyan]ROUNDS:[/bold cyan] {rounds}\n")

    result = run_debate(topic, rounds)
    verdict = result["verdict"]

    for i, (pro, con) in enumerate(
        zip(result["pro_transcript"].split("\n\n"), result["con_transcript"].split("\n\n"))
    ):
        console.print(Rule(f"Round {i+1}"))
        console.print(Panel(pro, title="[green]PRO[/green]"))
        console.print(Panel(con, title="[red]CON[/red]"))

    console.print(Rule("VERDICT"))
    console.print(f"[green]PRO score:[/green] {verdict.pro_score:.1f} / 10")
    console.print(f"[red]CON score:[/red]  {verdict.con_score:.1f} / 10")
    console.print(f"[bold]Winner:[/bold] {verdict.winner.upper()}")
    console.print(f"\n[italic]{verdict.reasoning}[/italic]")


if __name__ == "__main__":
    app()
