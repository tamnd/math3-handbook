"""S11, Chapter 5, fig:bal-opening. Three bags of x kilograms and 4 kilograms balance one bag and 10 kilograms: the
balance of 3x + 4 = x + 10, drawn level because the program checks that x = 3 makes both sides 13."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

A, B, C, D, X = 3, 4, 1, 10, 3


def tikz() -> str:
    assert A * X + B == C * X + D == 13
    return balance_eq(A, B, C, D, "x", value=X, half=2.4, pan=2.9)
