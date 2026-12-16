"""C1, helpers shared by the figure programs of C1: axes in powers of ten for plots of errors."""


def pow10(k):
    """The label of the tick at 10^k."""
    if k == 0:
        return "1"
    if k == 1:
        return "10"
    return f"10^{{{k}}}"


def logaxes(c, x0, x1, y0, y1, xlabel="", ylabel="", xticks=None, yticks=None, xlog=True, ylog=True, grid=True,
            xticklabels=None, yticklabels=None, over=0.3):
    """Axes over [x0, x1] x [y0, y1] in the units of the plot. On a log axis the unit is log10 of the value, the
    ticks are whole powers and the labels are 10^k."""
    xt = list(xticks) if xticks is not None else list(range(int(x0), int(x1) + 1))
    yt = list(yticks) if yticks is not None else list(range(int(y0), int(y1) + 1))
    xl = xticklabels or ([pow10(k) for k in xt] if xlog else None)
    yl = yticklabels or ([pow10(k) for k in yt] if ylog else None)
    c.axes(x0, x1, y0, y1, xlabel=xlabel, ylabel=ylabel, xticks=xt, yticks=yt, xticklabels=xl, yticklabels=yl,
           origin=(x0, y0), zero="", grid=grid, over=over)
