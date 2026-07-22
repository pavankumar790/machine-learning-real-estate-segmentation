# utils/charts.py

import matplotlib.pyplot as plt


# ==========================================================
# Theme
# ==========================================================

def dark_theme(fig, ax):
    """
    Apply the dashboard dark theme to a matplotlib axis.
    """

    fig.set_facecolor("#0E1117")
    ax.set_facecolor("#0E1117")

    # Axis labels
    ax.xaxis.label.set_color("white")
    ax.yaxis.label.set_color("white")

    # Tick labels
    ax.tick_params(colors="white")

    # Title
    ax.title.set_color("white")

    # Remove top/right borders
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    # Remaining borders
    for spine in ax.spines.values():
        spine.set_color("white")

    # Legend
    legend = ax.get_legend()

    if legend:
        legend.get_frame().set_facecolor("#111827")
        legend.get_frame().set_edgecolor("white")

        for text in legend.get_texts():
            text.set_color("white")

        if legend.get_title():
            legend.get_title().set_color("white")


# ==========================================================
# Utilities
# ==========================================================

def add_bar_labels(ax, color="white", fontsize=10):
    """
    Display labels on top of bars.
    """

    for container in ax.containers:
        ax.bar_label(
            container,
            color=color,
            fontsize=fontsize
        )


def finish_chart(
    fig,
    ax,
    title=None,
    xlabel=None,
    ylabel=None
):
    """
    Apply common formatting to a chart.
    """

    if title:
        ax.set_title(
            title,
            fontsize=12,
            fontweight="bold",
            color="white"
        )

    if xlabel:
        ax.set_xlabel(xlabel)

    if ylabel:
        ax.set_ylabel(ylabel)

    dark_theme(fig, ax)


# ==========================================================
# Theme Colors
# ==========================================================

PRIMARY_BLUE = "#2563EB"
SECONDARY_GREY = "#6B7280"
BACKGROUND = "#0E1117"
CARD = "#111827"
WHITE = "white"