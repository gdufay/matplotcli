from typing import Callable


def plot_option_title(title: str) -> str:
    return f"plt.title('{title}')"


def plot_option_xlim(lims: str) -> str:
    a, b = map(float, lims.split(","))
    return f"plt.xlim({min(a, b)}, {max(a, b)})"


def plot_option_ylim(lims: str) -> str:
    a, b = map(float, lims.split(","))
    return f"plt.ylim({min(a, b)}, {max(a, b)})"


def plot_option_xlabel(label: str) -> str:
    return f"plt.xlabel('{label}')"


def plot_option_ylabel(label: str) -> str:
    return f"plt.ylabel('{label}')"


def plot_option_grid(visible: str) -> str:
    return f"plt.grid(visible={visible})"


PLOT_OPTION_MAP: dict[str, Callable[[str], str]] = {
    "title": plot_option_title,
    "xlim": plot_option_xlim,
    "ylim": plot_option_ylim,
    "xlabel": plot_option_xlabel,
    "ylabel": plot_option_ylabel,
    "grid": plot_option_grid,
}
