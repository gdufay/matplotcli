from plot_lib.plot_option import (
    plot_option_grid,
    plot_option_title,
    plot_option_xlabel,
    plot_option_xlim,
    plot_option_ylabel,
    plot_option_ylim,
)


def test_plot_option_title():
    assert plot_option_title("test") == "plt.title('test')"


def test_plot_option_xlabel():
    assert plot_option_xlabel("test") == "plt.xlabel('test')"


def test_plot_option_ylabel():
    assert plot_option_ylabel("test") == "plt.ylabel('test')"


def test_plot_option_xlim():
    assert plot_option_xlim("2, 2") == "plt.xlim(2.0, 2.0)"
    assert plot_option_xlim("-2, 2") == "plt.xlim(-2.0, 2.0)"
    assert plot_option_xlim("2, -2") == "plt.xlim(-2.0, 2.0)"


def test_plot_option_ylim():
    assert plot_option_ylim("2, 2") == "plt.ylim(2.0, 2.0)"
    assert plot_option_ylim("-2, 2") == "plt.ylim(-2.0, 2.0)"
    assert plot_option_ylim("2, -2") == "plt.ylim(-2.0, 2.0)"


def test_plot_option_grid():
    assert plot_option_grid("True") == "plt.grid(visible=True)"
    assert plot_option_grid("False") == "plt.grid(visible=False)"
