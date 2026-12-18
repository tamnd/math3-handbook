---
title: Period three and Li and Yorke
---

The period $3$ is the first in the Sharkovskii order, and it appears last in the logistic family, at $\mu = 1 + \sqrt8$. This section looks at the window that opens there, and at the theorem of Li and Yorke. They found the case of period three eleven years after Sharkovskii, without knowing his work, and drew from it a notion of chaos.

## The window of period three

The $3$-cycles of $f_\mu$ are fixed points of $f_\mu^3$ that $f_\mu$ does not fix. The polynomial $f_\mu^3(x) - x$ has degree $8$, and dividing out the factor $x (\mu x - (\mu - 1))$ of the fixed points leaves a polynomial $Q_\mu$ of degree $6$, whose roots are the points of the $3$-cycles. A computer algebra system finds its discriminant with respect to $x$:
$$ \mu^{30} (\mu^2 - 5\mu + 7)^2 (\mu^2 + \mu + 1)^2 (\mu^2 - 2\mu - 7)^3 . $$
The roots of $Q_\mu$ move continuously with $\mu$, and real roots can appear or disappear only in pairs, where two roots meet and the discriminant vanishes. The first two quadratic factors have no real roots, so for $\mu > 0$ this happens only at $\mu^2 - 2\mu - 7 = 0$, that is, at $\mu = 1 + \sqrt8 = 3.828427$. At $\mu = 3$ the polynomial $Q_\mu$ has no real root, and at $\mu = 4$ all six roots are real. They are the images under the conjugacy of @prop:orb-tent-logistic of the two $3$-cycles $\{ \frac27, \frac47, \frac67 \}$ and $\{ \frac29, \frac49, \frac89 \}$ of the tent map. A real root outside $[0, 1]$ cannot lie on a cycle, since its orbit tends to $-\infty$. So $f_\mu$ has no $3$-cycle for $\mu < 1 + \sqrt8$ and two $3$-cycles for $1 + \sqrt8 < \mu \le 4$.

At $\mu = 1 + \sqrt8$ the graph of $f_\mu^3$ touches the diagonal at three points, and as $\mu$ grows each touching point splits into two crossings. One of the two new cycles has a multiplier greater than $1$ and repels. The other starts with the multiplier $1$, which falls as $\mu$ grows, and it attracts. Chapter 5 calls this event a saddle-node bifurcation. By @thm:logi-sharkovskii the map has cycles of every period from then on.

@fig:logi-window magnifies the window. Slightly below $1 + \sqrt8$ the orbit of $\frac12$ wanders over bands. Slightly above, it settles on the attracting $3$-cycle. Then the $3$-cycle goes through its own cascade of flips, to periods $6$, $12$, $24$ and so on, with the same proportions as the main cascade, and near $3.857$ the bands return. Each of the three branches of the window is a small copy of the whole diagram.

::: figure fig:logi-window {fig=n10-logi-window panels=2 width=1.0}
The window of period three. (a) The bifurcation diagram for $3.82 \le \mu \le 3.86$, computed as in @fig:logi-opening, with $1 + \sqrt8$ marked (dashed). The attracting $3$-cycle appears there, doubles to period $6$ near $3.8415$, and the bands return near $3.857$. (b) The middle branch, $0.44 \le x \le 0.56$, magnified. It repeats the cascade of @fig:logi-opening on a small scale.
:::

Windows of other periods are everywhere beyond $\mu_\infty$. The tests of the package `logistic` find a $5$-cycle at $\mu = 3.74$, in a window of period $5$ that opens near $3.738$. It is a theorem of Graczyk, Świątek and Lyubich, from 1997, that the parameters with an attracting cycle are dense in $[0, 4]$.

## Scrambled sets

Inside the window, $f_\mu$ has cycles of every period, by @thm:logi-period-three, but the picture shows only the attracting $3$-cycle. The other cycles repel, and orbits pass near them only for a while. Li and Yorke showed that a map with period three always has a large set of orbits that never settle, although these orbits may be invisible in a picture [@li1975].

::: definition def:logi-scrambled (Scrambled set)
Let $f$ be a continuous map of an interval $I$ into itself. A set $S \subseteq I$ is a **scrambled set** for $f$ if for all $x \ne y$ in $S$
$$ \limsup_{n \to \infty} |f^n(x) - f^n(y)| > 0 \quad \text{and} \quad \liminf_{n \to \infty} |f^n(x) - f^n(y)| = 0 . $$
:::

Two orbits from a scrambled set come arbitrarily close together, and then separate again, without end. At most one point of a scrambled set has an orbit that tends to a cycle. Two orbits that tend to the same cycle in phase have $|f^n(x) - f^n(y)| \to 0$. Two orbits that tend to different cycles, or to one cycle out of phase, stay apart, so the $\liminf$ is positive.

::: theorem thm:logi-li-yorke (Li and Yorke)
Let $f$ be a continuous map of an interval $I$ into itself with a point of period $3$. Then

1. $f$ has a point of prime period $n$ for every $n \ge 1$;
2. there is an uncountable scrambled set $S \subseteq I$, and for every $x \in S$ and every periodic point $p$
$$ \limsup_{n \to \infty} |f^n(x) - f^n(p)| > 0 . $$
:::

The first part is @thm:logi-period-three. The proof of the second uses the same covering intervals $I$ and $J$. For each sequence in a large family of loops through the covering graph, it builds a point whose orbit follows the loop; @exr:logi-li-yorke-chaos follows it. Li and Yorke called the conclusion chaos, and the title of their paper, "Period three implies chaos", gave the word its mathematical use.

The theorem says nothing about how many orbits are scrambled. When $f_\mu$ has an attracting cycle, as at $\mu = 3.835$, the orbit of almost every point of $[0, 1]$, in the sense of length, tends to it [@demelo1993]. The scrambled set exists, but it has length $0$, and a computer that picks points at random never sees it. Chapter 10 takes up the stronger notions of chaos that measure how many orbits separate.

::: check chk:logi-li-yorke
1. Which periods does $f_\mu$ have for $\mu = 3.835$? Which of its cycles attract?
2. Is the set $\{ x, y \}$, where $x$ and $y$ are the two points of the $2$-cycle of $f_{3.2}$, a scrambled set?
3. Does a map of an interval with a point of prime period $5$ satisfy the hypothesis of @thm:logi-li-yorke?
:::
