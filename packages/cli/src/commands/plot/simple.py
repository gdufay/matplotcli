from rich import print

from cli.registry import register_command

from plot_lib import hello


@register_command("plot", "simple")
def simple_plot() -> None:
    print(f"[green]{hello()} [bold]simple plot![/bold]")
