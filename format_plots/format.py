"""
################################################################################
                            Plot
################################################################################

This file contains all functions which relate to the plotting of scenario
outputs and analsyes. This includes functions for fomratting plots, setting
plot colors, and creating diverse types of plots.
"""

from matplotlib import category as mcat
import matplotlib.ticker as ticker
from matplotlib.axes import Axes

def colorpalette():
    """
    Creates a dictionary of colors for use in plotting.

    The colors are taken from the ETH template and include various shades
    of blue, green, olive, red, magenta, and black.

    Returns:
        dict: A dictionary of color codes keyed by color names (e.g., 'blue100').
    """

    colors = dict()

    # Black
    colors["black"] = "#0D0D0D"

    # Blues
    colors["blue120"] = "#08407E"
    colors["blue100"] = "#215CAF"
    colors["blue80"] = "#4D7DBF"
    colors["blue60"] = "#7A9DCF"
    colors["blue40"] = "#A6BEDF"
    colors["blue20"] = "#D3DEEF"
    colors["blue10"] = "#E9EFF7"

    # Blues
    colors["petrol120"] = "#00596D"
    colors["petrol100"] = "#007894"
    colors["petrol80"] = "#3395AB"
    colors["petrol60"] = "#66AFC0"
    colors["petrol40"] = "#99CAD5"
    colors["petrol20"] = "#CCE4EA"
    colors["petrol10"] = "#E7F4F7"

    # Greens
    colors["green120"] = "#365213"
    colors["green100"] = "#627313"
    colors["green80"] = "#818F42"
    colors["green60"] = "#A1AB71"
    colors["green40"] = "#C0C7A1"
    colors["green20"] = "#E0E3D0"
    colors["green10"] = "#EEF1E7"

    # Olive
    # Greens
    colors["bronze120"] = "#704F12"
    colors["bronze100"] = "#8E6713"
    colors["bronze80"] = "#A58542"
    colors["bronze60"] = "#BBA471"
    colors["bronze40"] = "#D2C2A1"
    colors["bronze20"] = "#E8E1D0"
    colors["bronze10"] = "#F4F0E7"

    # Yellow
    colors["yellow120"] = "#8C7C00"
    colors["yellow100"] = "#B39200"
    colors["yellow80"] = "#D4B000"
    colors["yellow60"] = "#E6C74D"
    colors["yellow40"] = "#F0D877"
    colors["yellow20"] = "#F9EBAD"
    colors["yellow10"] = "#FFF7D6"

    # Red
    colors["red120"] = "#96272D"
    colors["red100"] = "#B7352D"
    colors["red80"] = "#C55D57"
    colors["red60"] = "#D48681"
    colors["red40"] = "#E2AEAB"
    colors["red20"] = "#F1D7D5"
    colors["red10"] = "#F8EBEA"

    # Magenta
    colors["purple120"] = "#8C0A59"
    colors["purple100"] = "#A7117A"
    colors["purple80"] = "#B73B92"
    colors["purple60"] = "#CA6CAE"
    colors["purple40"] = "#DC9EC9"
    colors["purple20"] = "#EFD0E3"
    colors["purple10"] = "#F8E8F3"

    # gray
    colors["gray120"] = "#575757"
    colors["gray100"] = "#6F6F6F"
    colors["gray80"] = "#8C8C8C"
    colors["gray60"] = "#A9A9A9"
    colors["gray40"] = "#C5C5C5"
    colors["gray20"] = "#E2E2E2"
    colors["gray10"] = "#F1F1F1"

    return colors


# Function to set label properties
def set_label_properties(axis_label, labelsize, fontfamily, axis_color):
    """
    Sets the properties of an axis label.

    Args:
        axis_label: The matplotlib axis label object to modify.
        labelsize (int): The font size for the label.
        fontfamily (str): The font family for the label.
        axis_color (str): The color for the label (e.g., hex code).
    """
    axis_label.set_color(axis_color)
    axis_label.set_size(labelsize)
    axis_label.set_fontfamily(fontfamily)


def beautify(
    ax: Axes,
    axis_color="#0D0D0D",
    axis_linewidth=1,
    labelsize=10,
    xticksize=10,
    tick_linewidth=1,
    xtickangle = 0,
    yticksize=10,
    fontfamily="Calibri",
    legend_fontsize=10,
    legend_color="#0D0D0D",
    xgrid=False,
    ygrid=True,
    grid_style="--",
    xlog_scale=False,
    ylog_scale=False,
):
    """
    Improves the formatting of matplotlib axes for presentations or publications.

    This function adjusts colors, fonts, sizes, and other properties of axis labels,
    ticks, spines, legends, and grids to enhance readability and aesthetics.

    Args:
        ax (matplotlib.axes.Axes): The matplotlib axes object to beautify.
        axis_color (str, optional): Hex code for axis, labels, and ticks color.
            Defaults to "#0D0D0D".
        axis_linewidth (float, optional): Thickness of the axis spines. Defaults to 1.
        labelsize (int, optional): Font size for axis labels. Defaults to 10.
        xticksize (int, optional): Font size for x-axis tick labels. Defaults to 10.
        tick_linewidth (float, optional): Line width for ticks. Defaults to 1.
        yticksize (int, optional): Font size for y-axis tick labels. Defaults to 10.
        fontfamily (str, optional): Font family for labels and ticks. Defaults to "Calibri".
        legend_fontsize (int, optional): Font size for legend text. Defaults to 10.
        legend_color (str, optional): Color for legend text. Defaults to "#0D0D0D".
        xgrid (bool, optional): Whether to display x-axis grid lines. Defaults to False.
        ygrid (bool, optional): Whether to display y-axis grid lines. Defaults to True.
        grid_style (str, optional): Style for grid lines (e.g., '--', '-'). Defaults to "--".
        xlog_scale (bool, optional): Whether to set x-axis to logarithmic scale. Defaults to False.
        ylog_scale (bool, optional): Whether to set y-axis to logarithmic scale. Defaults to False.

    Returns:
        matplotlib.axes.Axes: The modified axes object.
    """

    c = colorpalette()

    # Set properties for x and y axis labels
    set_label_properties(ax.xaxis.label, labelsize, fontfamily, axis_color)
    set_label_properties(ax.yaxis.label, labelsize, fontfamily, axis_color)

    # Set properties for x and y ticks
    ax.tick_params(
        axis="x",
        labelsize=xticksize,
        labelcolor=axis_color,
        width=tick_linewidth,
        direction="inout",
        length=6,
        labelfontfamily=fontfamily,
    )
    ax.tick_params(
        axis="y",
        labelsize=yticksize,
        labelcolor=axis_color,
        width=tick_linewidth,
        direction="inout",
        length=6,
        labelfontfamily=fontfamily
    )
    # Rotate the x-tick labels and set alignment
    if xtickangle != 0:
        labels = ax.get_xticklabels()
        for label in labels:
            label.set_rotation(xtickangle)  # Rotate labels
            label.set_horizontalalignment('right')  # Align to the right, adjust as needed

    # Axis Spines
    # Set properties for axis spines
    for spine in ax.spines.values():
        spine.set_color(axis_color)
        spine.set_linewidth(axis_linewidth)

    # Set legend properties if applicable
    if ax.get_legend() is not None:
        leg = ax.get_legend()
        for text in leg.get_texts():
            text.set_fontsize(legend_fontsize)
            text.set_color(legend_color)

    # Optionally set grid lines
    if xgrid:
        ax.grid(
            True,
            which="major",
            axis="x",
            linestyle=grid_style,
            linewidth=0.5,
            color=c["gray60"],
            alpha=0.7,
            zorder = 0
        )
    if ygrid:
        ax.grid(
            True,
            which="major",
            axis="y",
            linestyle=grid_style,
            linewidth=0.5,
            color=c["gray60"],
            alpha=0.7,
            zorder = 0
        )

    ax.set_axisbelow(True)

    # Scientific notation for axis labels.
    # Keep manually assigned x-tick labels untouched.
    x_major_formatter = ax.xaxis.get_major_formatter()
    x_major_locator = ax.xaxis.get_major_locator()
    has_manual_x_ticks = isinstance(x_major_formatter, ticker.FixedFormatter) or isinstance(
        x_major_locator, ticker.FixedLocator
    )
    if (
        not isinstance(ax.xaxis.converter, mcat.StrCategoryConverter)
        and not has_manual_x_ticks
    ):
        ax.xaxis.set_major_formatter(ticker.ScalarFormatter())

    if not isinstance(ax.xaxis.converter, mcat.StrCategoryConverter):
        ax.yaxis.set_major_formatter(ticker.ScalarFormatter())

    # Optionally apply log scale
    if xlog_scale:
        ax.set_xscale("log")
        x_major_formatter = ax.xaxis.get_major_formatter()
        x_major_locator = ax.xaxis.get_major_locator()
        has_manual_x_ticks = isinstance(
            x_major_formatter, ticker.FixedFormatter
        ) or isinstance(x_major_locator, ticker.FixedLocator)
        if not has_manual_x_ticks:
            ax.xaxis.set_major_formatter(ticker.ScalarFormatter())

    if ylog_scale:
        ax.set_yscale("log")
        ax.yaxis.set_major_formatter(ticker.ScalarFormatter())

    return ax


def beautify_presentation(
    ax: Axes,
    base_color: str,
    axis_color=None,
    axis_linewidth=1,
    labelsize=15,
    xticksize=15,
    yticksize=15,
    xtickangle = 0,
    legend_fontsize=15,
    tick_linewidth=1,
    fontfamily="Calibri",
    legend_color=None,
    xgrid=False,
    ygrid=True,
    grid_style="--",
    xlog_scale=False,
    ylog_scale=False,
):
    """
    Beautifies matplotlib axes for presentation purposes with a custom color theme.

    This function is a wrapper around `beautify` that sets default colors based on
    a base color, making it easier to apply a consistent theme for presentations.

    Args:
        ax (matplotlib.axes.Axes): The matplotlib axes object to beautify.
        base_color (str): The base color (e.g., hex code) used for axis and legend
            if not specified separately.
        axis_color (str, optional): Color for axis, labels, and ticks. Defaults to base_color.
        axis_linewidth (float, optional): Thickness of the axis spines. Defaults to 1.
        labelsize (int, optional): Font size for axis labels. Defaults to 15.
        xticksize (int, optional): Font size for x-axis tick labels. Defaults to 15.
        yticksize (int, optional): Font size for y-axis tick labels. Defaults to 15.
        legend_fontsize (int, optional): Font size for legend text. Defaults to 15.
        tick_linewidth (float, optional): Line width for ticks. Defaults to 1.
        fontfamily (str, optional): Font family for labels and ticks. Defaults to "Calibri".
        legend_color (str, optional): Color for legend text. Defaults to base_color.
        xgrid (bool, optional): Whether to display x-axis grid lines. Defaults to False.
        ygrid (bool, optional): Whether to display y-axis grid lines. Defaults to True.
        grid_style (str, optional): Style for grid lines (e.g., '--', '-'). Defaults to "--".
        xlog_scale (bool, optional): Whether to set x-axis to logarithmic scale. Defaults to False.
        ylog_scale (bool, optional): Whether to set y-axis to logarithmic scale. Defaults to False.

    Returns:
        matplotlib.axes.Axes: The modified axes object.
    """
    # overwrite defaults if not specified
    if not axis_color:
        axis_color = base_color
    if not legend_color:
        legend_color = base_color

    # reformat
    return beautify(
        ax,
        axis_color=axis_color,
        axis_linewidth=axis_linewidth,
        labelsize=labelsize,
        xticksize=xticksize,
        yticksize=yticksize,
        xtickangle=xtickangle,
        legend_fontsize=legend_fontsize,
        tick_linewidth=tick_linewidth,
        fontfamily=fontfamily,
        legend_color=legend_color,
        xgrid=xgrid,
        ygrid=ygrid,
        grid_style=grid_style,
        xlog_scale=xlog_scale,
        ylog_scale=ylog_scale,
    )
