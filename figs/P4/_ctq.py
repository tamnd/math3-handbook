"""Helpers of the figures of P4, Chapter 6: simulated chains in continuous time, their step paths, and boxes."""

import math


def birth_death(rng, up, down, x0, end, top=10**9):
    """The jump times (0 first) and the states of the birth and death chain with the rates up(k) and down(k), until
    the time end or the state top. Each step takes one exponential and one uniform number."""
    t, x, times, states = 0.0, x0, [0.0], [x0]
    while x < top:
        a, b = up(x), down(x)
        t += rng.exponential(1 / (a + b))
        if t > end:
            break
        x += 1 if rng.random() * (a + b) < a else -1
        times.append(t)
        states.append(x)
    return times, states


def corners(times, states, end):
    """The corners of the step path up to the time end."""
    pts = [(times[0], states[0])]
    for t, y, z in zip(times[1:], states, states[1:]):
        pts += [(t, y), (t, z)]
    return pts + [(end, states[-1])]


def queue_law(a, c, n):
    """The stationary probabilities of 0, ..., n - 1 in the M/M/c queue with the offered load a < c."""
    w = [1.0]
    for k in range(1, n):
        w.append(w[-1] * a / min(k, c))
    total = sum(a ** k / math.factorial(k) for k in range(c)) + a ** c / math.factorial(c) / (1 - a / c)
    return [x / total for x in w]


def erlang_c(c, a):
    """The probability C(c, a) of waiting, by the recursion for B_k."""
    b = 1.0
    for k in range(1, c + 1):
        b = a * b / (k + a * b)
    return b / (1 - a / c * (1 - b))


def bar(p, x0, x1, h, color, k=0.7, width=0.4):
    """A bar from 0 to h over [x0, x1], in the tint k of the colour (0 is the full colour), with an edge."""
    p.region([(x0, 0), (x1, 0), (x1, h), (x0, h)], color=color, k=k, edge=color, width=width)
