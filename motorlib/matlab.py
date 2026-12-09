"""MATLAB export helpers for simulation graph curves."""

import math
import re


def matlabFunctionName(name):
    """Return a valid MATLAB function name."""
    functionName = re.sub(r"\W+", "_", name).strip("_")
    if not functionName:
        functionName = "openmotor_curves"
    if functionName[0].isdigit():
        functionName = "openmotor_" + functionName
    return functionName


def _matlabNumber(value):
    value = float(value)
    if math.isnan(value):
        return "NaN"
    if math.isinf(value):
        return "Inf" if value > 0 else "-Inf"
    return format(value, ".12g")


def buildMatlabScript(functionName, title, xLabel, series):
    """Build a self-contained MATLAB function for displayed graph curves."""
    functionName = matlabFunctionName(functionName)
    primaryIndex = next(
        (
            index
            for index, curve in enumerate(series, start=1)
            if curve.get("channel") == "force"
        ),
        1,
    )

    def quote(value):
        return str(value).replace("'", "''")

    lines = [
        "function [curve, fig, curves] = {}(opts)".format(functionName),
        "%{} Return a primary [x, y] curve and optionally plot all displayed curves.".format(
            functionName.upper()
        ),
        "%   curve = {}()".format(functionName),
        "%   [curve, fig, curves] = {}(plot=true, path='curves.png')".format(
            functionName
        ),
        "%   The primary output is the displayed thrust curve when available.",
        "",
        "    arguments",
        "        opts.plot (1,1) logical = false",
        "        opts.path = []",
        "    end",
        "",
        "    curves = struct('data', {}, 'label', {}, 'x_unit', {}, 'y_unit', {});",
    ]
    for index, curve in enumerate(series, start=1):
        lines.extend(
            [
                "    curves({}).data = single([ ...".format(index),
                *[
                    "        {}, {}; ...".format(
                        _matlabNumber(xValue),
                        _matlabNumber(yValue),
                    )
                    for xValue, yValue in zip(curve["x"], curve["y"])
                ],
                "    ]);",
                "    curves({}).label = '{}';".format(
                    index, quote(curve["label"])
                ),
                "    curves({}).x_unit = '{}';".format(
                    index, quote(curve["x_unit"])
                ),
                "    curves({}).y_unit = '{}';".format(
                    index, quote(curve["y_unit"])
                ),
            ]
        )

    lines.extend(
        [
            "",
            "    curve = curves({}).data;".format(primaryIndex),
            "",
            "    fig = [];",
            "    if opts.plot || ~isempty(opts.path)",
            "        vis = 'on';",
            "        if ~isempty(opts.path), vis = 'off'; end",
            "        fig = figure('Visible', vis, 'Color', 'w');",
            "        try, fig.Theme = 'light'; catch, end",
            "        ax = axes(fig);",
            "        hold(ax, 'on');",
            "        for i = 1:numel(curves)",
            "            plot(ax, curves(i).data(:, 1), curves(i).data(:, 2), ...",
            "                'LineWidth', 2.0, 'DisplayName', curves(i).label);",
            "        end",
            "        hold(ax, 'off');",
            "        grid(ax, 'on');",
            "        xlabel(ax, '{}');".format(quote(xLabel)),
            "        ylabel(ax, 'Displayed values');",
            "        title(ax, '{}');".format(quote(title)),
            "        legend(ax, 'Location', 'best');",
            "",
            "        if ~isempty(opts.path)",
            "            exportgraphics(fig, char(opts.path), 'Resolution', 150);",
            "            close(fig);",
            "            fig = [];",
            "        end",
            "    end",
            "end",
            "",
        ]
    )
    return "\n".join(lines)
