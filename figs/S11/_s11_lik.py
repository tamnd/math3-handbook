"""Helpers for the figures of S11, Chapter 3 (tag lik). The label -x is wider than a vertical x tile (TU cm), so
small_neg sets it in script size to keep it inside the dashed border."""


def small_neg(code: str) -> str:
    """The same TikZ code with each tile label $-x$ in script size."""
    return code.replace("{$-x$}", "{$\\scriptstyle -x$}")
