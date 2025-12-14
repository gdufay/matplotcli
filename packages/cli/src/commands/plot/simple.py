from pathlib import Path
from typing import Annotated

import rich
from rich.syntax import Syntax
import typer

from cli.registry import register_command
from plot_lib.plot import PlotBuilder

ValidPath = Annotated[
    Path,
    typer.Argument(
        exists=True,
        file_okay=True,
        dir_okay=False,
        writable=False,
        readable=True,
        resolve_path=True,
        allow_dash=True,
    ),
]

# Types for basic options
ExecCodeOptionType = Annotated[
    bool,
    typer.Option("--exec", "-x", help="Execute generated code.", show_default="false"),
]
PrintCodeOptionType = Annotated[
    bool,
    typer.Option("--print", "-p", help="Print generated code.", show_default="false"),
]

# Types for data options
# TODO: use enum or related for json, csv, data, regex, ...
FromOptionType = Annotated[str, typer.Option(help="Origin format of the data.")]
# FilterOptionType = Annotated[str, typer.Option(help="Origin format of the data.")]
FitOptionType = Annotated[
    str | None,
    typer.Option(help="Name of the function to fit", rich_help_panel="Data options"),
]

# Types for plot options
SaveOptionType = Annotated[
    Path | None,
    typer.Option(
        help="Path where to save figure.",
        show_default="none",
        rich_help_panel="Plot options",
    ),
]
PlotOptionsOptionType = Annotated[
    list[str],
    typer.Option(
        "--option",
        "-o",
        help="List of matplotlib plot options. You can chain option by using the flag multiple times. Option has the form [bold]opt_name=opt_value[/bold]",
        rich_help_panel="Plot options",
        show_default="[]",
    ),
]


@register_command("plot", "simple")
def simple_plot(
    data: ValidPath,
    exec_code: ExecCodeOptionType = False,
    print_code: PrintCodeOptionType = False,
    fit_fn: FitOptionType = None,
    plot_opts: PlotOptionsOptionType = [],
    save: SaveOptionType = None,
) -> None:
    """Simple plot"""

    builder = PlotBuilder()

    builder.add_data(label="Test")

    if fit_fn:
        builder.add_fit(fit_fn)

    for opt in plot_opts:
        builder.add_option(*opt.split("="))

    if save:
        builder.add_savefig(save)

    plot = builder.build()

    if exec_code:
        exec(plot.render())

    if print_code:
        rich.print(Syntax(plot.render(), "python", background_color="default"))
