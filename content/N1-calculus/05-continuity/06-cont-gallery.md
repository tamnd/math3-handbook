---
title: A gallery of functions
---

The picture of a continuous function as a graph drawn without lifting the pen is a good guide for the functions of school. The definition with $\varepsilon$ and $\delta$ allows much stranger functions, and this section shows three of them. Each one tests the definition in a different way, and each returns later in the book.

The first is the Dirichlet function of @ex:cont-sequential-no-limit, with $D(x) = 1$ for rational $x$ and $D(x) = 0$ for irrational $x$. @fig:cont-dirichlet tries to draw it. A drawing can show only finitely many points, so it shows two dotted lines. The true graph has no gaps in either line that we could see, because each interval contains points of both kinds.

::: figure fig:cont-dirichlet {fig=n1-dirichlet width=0.8}
The Dirichlet function on $[0, 1]$: the value 1 at the rationals (here the fractions with denominator at most 30) and 0 at the irrationals (here 120 multiples of $\sqrt2$, reduced to $[0, 1]$). Each interval contains points of both lines, so the function has no limit at any point.
:::

::: proposition prop:cont-dirichlet (The Dirichlet function is nowhere continuous)
The Dirichlet function is discontinuous at each real number.
:::

::: proof
@ex:cont-sequential-no-limit gives, for each $a$, sequences $x_n \to a$ of rationals and $y_n \to a$ of irrationals, with $D(x_n) = 1$ and $D(y_n) = 0$ for all $n$. At most one of the two constant sequences tends to $D(a)$, so @cor:cont-sequential fails.
:::

::: lean prop:cont-dirichlet
:::

Multiply $D$ by $x$, and the function $x D(x)$ is continuous at the one point 0 and nowhere else (@exr:cont-one-point). A smaller change gives a function that is continuous at many points. Write each rational number $x$ as a fraction $p/q$ in lowest terms with $q \ge 1$, and let **Thomae's function** be
$$ T(x) = \begin{cases} 1/q & \text{if } x = p/q \text{ in lowest terms}, \\ 0 & \text{if } x \text{ is irrational}. \end{cases} $$
So $T(0) = T(1) = 1$, $T(\tfrac12) = \tfrac12$, $T(\tfrac13) = T(\tfrac23) = \tfrac13$, and $T(\tfrac{7}{10}) = \tfrac1{10}$. @fig:cont-thomae shows why the graph is called the popcorn function. The large values are few: above any level $\varepsilon$ there are only finitely many points in $[0, 1]$.

::: figure fig:cont-thomae {fig=n1-thomae width=0.8}
Thomae's function on $[0, 1]$, drawn at the fractions with denominator at most 40. Above the dashed level $\varepsilon = \tfrac15$ there are only seven points, the fractions with $q \le 4$ (drawn larger). Near any $a$ other than these seven, all values are at most $\varepsilon$.
:::

::: proposition prop:cont-thomae (Thomae's function)
For each real number $a$, $\lim_{x \to a} T(x) = 0$. So $T$ is continuous at each irrational number and discontinuous at each rational number.
:::

::: proof
The function has period 1, because $p/q$ and $p/q + 1 = (p + q)/q$ have the same denominator in lowest terms. So it is enough to take $a$ with $0 < a < 1$; the other points need only small changes. Let $\varepsilon > 0$, and choose an integer $m$ with $1/m < \varepsilon$. The fractions in $[0, 1]$ with denominator $q \le m$ are finitely many, at most $2 + 3 + \dots + (m + 1)$. So among those different from $a$ there is one closest to $a$, at a distance $\delta > 0$. Each $x \ne a$ with $|x - a| < \delta$ is then either irrational, with $T(x) = 0$, or a fraction with denominator $q > m$, with $T(x) = 1/q < 1/m < \varepsilon$. So $|T(x) - 0| < \varepsilon$, and the limit is 0.

If $a$ is irrational, then $T(a) = 0$ equals the limit, and $T$ is continuous at $a$. If $a = p/q$ is rational, then $T(a) = 1/q > 0$ differs from the limit, and $T$ has a removable discontinuity at $a$.
:::

::: lean prop:cont-thomae
:::

Thomae's function is continuous at the irrationals and nowhere else. The opposite is impossible: no function is continuous at the rationals and discontinuous at the irrationals. This is @exr:cont-thomae-volterra, at level 4.

The third function oscillates, but less and less. It uses $\sin$, which Chapter 16 defines; here we need only that $\sin$ is defined on $\mathbb{R}$ and that $|\sin t| \le 1$. Let
$$ g(x) = x \sin(1/x) \text{ for } x \ne 0 , \qquad g(0) = 0 . $$
The graph in @fig:cont-x-sin-inv-x crosses the axis at the points $1/(k\pi)$, infinitely often near 0. It meets the lines $y = x$ and $y = -x$ infinitely often near 0, where $\sin(1/x) = \pm 1$, and it never leaves the region between them.

::: figure fig:cont-x-sin-inv-x {fig=n1-x-sin-inv-x width=0.8}
The graph of $x \sin(1/x)$ (Chapter 16 defines $\sin$) between the dashed lines $y = x$ and $y = -x$. The oscillations near 0 are infinitely many, but their size shrinks with $|x|$, so the function is continuous at 0 with the value 0.
:::

::: example ex:cont-x-sin (Oscillation that dies out)
Since $|\sin(1/x)| \le 1$, we have $-|x| \le g(x) \le |x|$. Both bounds tend to 0, so @prop:cont-squeeze gives $\lim_{x \to 0} g(x) = 0 = g(0)$, and $g$ is continuous at 0. At $x \ne 0$ it is continuous by @thm:continuity-algebra and @thm:composition-continuous, once Chapter 16 proves that $\sin$ is continuous. Compare $\sin(1/x)$ of @ex:cont-sequential-no-limit: it has no limit at 0, so no value at 0 makes it continuous. The factor $x$ squeezes the oscillation down to 0.
:::

The gallery returns in later chapters. Chapter 7 shows that $x \sin(1/x)$ has no derivative at 0, while $x^2 \sin(1/x)$ has one. Chapter 10 shows that Thomae's function has a Riemann integral and the Dirichlet function has none. Both facts come from the same difference: $T$ is small except at a few points, and $D$ is never close to a single value.

::: pitfall pit:cont-pen-picture
The picture of a graph drawn without lifting the pen can mislead in both directions. Thomae's function is continuous at each irrational, but no piece of its graph can be drawn with a pen. And $1/x$ on $\mathbb{R} \setminus \{0\}$ is a continuous function whose graph needs two strokes. Continuity is a property at each point, defined by $\varepsilon$ and $\delta$. The pen picture matches it for functions on an interval, and Chapter 6 proves the part of the picture that survives: the intermediate value theorem.
:::

::: check chk:cont-gallery
1. Compute $T(0.75)$, $T(\tfrac{6}{9})$ and $T(\sqrt2 - 1)$.
2. For $\varepsilon = \tfrac14$, find a $\delta$ that works in the proof of @prop:cont-thomae at $a = 1/\sqrt2 \approx 0.7071$.
3. Is $x^2 D(x)$ continuous at 0? Is it continuous at 1?
:::
