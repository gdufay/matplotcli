from rich import print

from cli.registry import register_command


@register_command("plot", "multi")
def multi_plot() -> None:
    print("[red]Hello [bold]multi plot![/bold]")
