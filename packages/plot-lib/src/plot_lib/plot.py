from dataclasses import dataclass
from datetime import datetime
import inspect
from pathlib import Path
from typing import Self

from plot_lib.fit import FIT_FUNCTION_MAP
from plot_lib.plot_option import PLOT_OPTION_MAP

template = """
# Generated: {created_at}

# imports
import matplotlib.pyplot as plt
{imports}

# variables
{variables}

# fit
{fits}

# pyplot
{instructions}

plt.show()
"""


@dataclass
class Data:
    x: list[float]
    y: list[float]
    x_err: list[float] | None = None
    y_err: list[float] | None = None


@dataclass(frozen=True)
class Plot:
    imports: list[str]
    variables: list[str]
    fits: list[str]
    instructions: list[str]

    def render(self) -> str:
        imports = "\n".join(self.imports)
        variables = "\n".join(self.variables)
        instructions = "\n".join(self.instructions)
        fits = "\n".join(self.fits)

        return template.format(
            created_at=datetime.now(),
            imports=imports,
            variables=variables,
            fits=fits,
            instructions=instructions,
        )


class PlotBuilder:
    def __init__(self) -> None:
        self._data = Data([1, 2, 3, 4], [1, 4, 9, 16])
        self._imports = []
        self._variables = []
        self._fits = []
        self._instructions: list[str] = []

        self._has_labels = False
        self._has_fits = False

    def add_import(self) -> Self:
        return self

    def add_option(self, name: str, value: str) -> Self:
        option_fn = PLOT_OPTION_MAP[name]
        self._instructions.append(option_fn(value))
        return self

    def add_data(self, marker: str = "o", label: str | None = None) -> Self:
        self._variables.append(f"x = np.array({self._data.x})")
        self._variables.append(f"y = np.array({self._data.y})")

        if not label:
            self._instructions.append(f"plt.plot(x, y, '{marker}')")
        else:
            self._has_labels = True
            self._instructions.append(f"plt.plot(x, y, '{marker}', label='{label}')")
        return self

    def add_fit(self, name: str) -> Self:
        fit_fn = FIT_FUNCTION_MAP[name]
        self._fits.append(inspect.getsource(fit_fn))
        self._fits.append(
            f"popt, pcov = curve_fit({fit_fn.__name__}, x, y, p0=[1, 0, 0])"
        )
        self._has_fits = True

        self._has_labels = True
        self._instructions.append(
            f"plt.plot(x, {fit_fn.__name__}(x, *popt), label='fit')"
        )

        # TODO: plot fit
        return self

    def add_savefig(self, file: Path | str = "out.pdf") -> Self:
        self._instructions.append(f"plt.savefig('{file}')")
        return self

    def build(self) -> Plot:
        if self._has_fits:
            self._imports.append("from scipy.optimize import curve_fit")
            self._imports.append("import numpy as np")
        if self._has_labels:
            self._instructions.append("plt.legend()")

        return Plot(
            imports=self._imports,
            variables=self._variables,
            fits=self._fits,
            instructions=self._instructions,
        )
