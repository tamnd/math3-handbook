---
title: "Waves: the graphs of sine and cosine"
---

The big wheel of Chapter 5 has the radius 10 m, and its centre is 12 m above the ground. Let it make one full turn in 8 minutes. A seat starts at the height of the centre and goes up. After $t$ minutes the wheel has turned through $\frac{t}{8}$ of a full turn, which is the angle $\frac{2\pi t}{8} = \frac{\pi t}{4}$ in radians. By Chapter 5, the seat is then at the height
$$ h(t) = 12 + 10\sin\frac{\pi t}{4} $$
metres. @fig:wav-opening shows this height for the first 16 minutes.

::: figure fig:wav-opening {fig=s19-wav-opening width=0.85}
The height of a seat on the wheel. It rises from 12 m to 22 m, falls to 2 m and comes back to 12 m in 8 minutes. Then the same wave repeats.
:::

The graph is a wave. It repeats every 8 minutes, it swings 10 m above and below the line $h = 12$, and it has the same shape as the graph of $y = \sin x$. In this chapter we draw the graphs of the sine, the cosine and the tangent, and we prove their properties. Then we stretch and move the graph of the sine, as in S17, and we get every wave of this kind. Waves of this shape describe the tides, the hours of daylight, sound and alternating current.

::: note {for=teachers}
Section 1 draws $y = \sin x$ and $y = \cos x$ from the unit circle, defines periodic functions, and proves that $2\pi$ is the smallest period and that the values fill $[-1, 1]$. Section 2 studies $y = A\sin Bx$, with the amplitude $|A|$ and the period $\frac{2\pi}{B}$. Section 3 adds the shifts and reads a formula from a graph. Section 4 draws the tangent and proves the vertical asymptotes with the definition of S17. Section 5 builds models from data. The most common error is the phase shift of $\sin(Bx - c)$: the graph moves by $\frac{c}{B}$, not by $c$. Let students check every formula at two points of the graph.
:::

## Goals

After this chapter you can:

1. draw the graphs of $y = \sin x$, $y = \cos x$ and $y = \tan x$, and read from them the zeros, the largest and smallest values and the intervals where they increase;
2. explain what a periodic function and its period are, and prove that the period of the sine is $2\pi$;
3. find the amplitude, the period, the midline and the phase shift of $y = A\sin\big(B(x - h)\big) + D$, and draw its graph;
4. find a formula for a wave from its graph or from a table of data;
5. prove that the lines $x = \frac{\pi}{2} + k\pi$ are vertical asymptotes of the graph of the tangent.

## What you need

From Chapter 6 you need the sine, the cosine and the tangent of a real number (@def:rad-trig), the rules for $t + 2k\pi$ (@prop:rad-repeat) and the symmetry rules of @prop:rad-symmetry. From Chapter 1 you need @prop:rtt-increasing: for acute angles, a larger angle has a larger sine and a larger tangent. From S17 you need the moves of graphs (@thm:tr-horizontal, @thm:tr-vertical-stretch, @thm:tr-horizontal-stretch, @thm:tr-combined), [[odd-function|odd]] and [[even-function|even]] functions (@def:eo-odd, @def:eo-even), and vertical asymptotes (@def:rfn-vertical).
