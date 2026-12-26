---
title: Monotone and continuous functions are integrable
---

Riemann's criterion asks for a partition with a small gap. For two large classes of functions such a partition is easy to find: monotone functions and continuous functions. Both proofs use equal pieces. For a positive integer $n$, let $P_n$ be the partition of $[a, b]$ into $n$ pieces of width $h = (b - a)/n$, with the points $x_k = a + kh$.

## Monotone functions

::: theorem thm:monotone-integrable (Monotone functions are integrable)
Each monotone function on $[a, b]$ is integrable on $[a, b]$.
:::

::: proof
Let $f$ be increasing on $[a, b]$; for a decreasing $f$ the proof is the same with the ends exchanged. Then $f(a) \le f(x) \le f(b)$ for all $x$, so $f$ is bounded. On the piece $[x_{k-1}, x_k]$ the value at the left end is the smallest and the value at the right end is the largest, so $m_k = f(x_{k-1})$ and $M_k = f(x_k)$. Hence
$$ U(f, P_n) - L(f, P_n) = \sum_{k=1}^{n} \big( f(x_k) - f(x_{k-1}) \big) h = h \big( f(b) - f(a) \big) = \frac{(b - a)(f(b) - f(a))}{n} , $$
since the sum telescopes. Given $\varepsilon > 0$, choose $n > (b - a)(f(b) - f(a))/\varepsilon$ by the Archimedean property (@thm:reals-archimedean). Then the gap is less than $\varepsilon$, and @thm:riemann-criterion gives the result.
:::

::: lean thm:monotone-integrable
:::

@fig:ri-monotone-telescoping shows the telescoping sum as a picture. The strips of the gap sit along the graph, one over each piece. Slide them to the right, and they stack into one column of width $h$ whose height is the total rise $f(b) - f(a)$.

::: figure fig:ri-monotone-telescoping {fig=n1-monotone-telescoping width=1}
The increasing function $f(x) = 0.3 + 0.3x + 0.15x^2$ on $[0, 3]$ with six pieces of width $h = 0.5$. The strip over each piece between the lower and the upper rectangle has the height $f(x_k) - f(x_{k-1})$. Moved to the right, the strips stack into one column of width $h$ and height $f(b) - f(a) = 2.25$, so $U - L = 2.25 \cdot 0.5 = 1.125$.
:::

The proof gives a bound that we can use: with $n$ equal pieces, the lower and the upper sum of a monotone function are within $(b - a)|f(b) - f(a)|/n$ of each other, and so of the integral. For $x^2$ on $[0, 1]$ the bound is $\tfrac1n$, as in @ex:ri-x-squared.

The proof never used continuity. A monotone function can jump, and it can jump infinitely often.

::: example ex:ri-infinitely-many-jumps (A staircase with infinitely many steps)
Define $f$ on $[0, 1]$ by $f(0) = 0$ and $f(x) = \frac1n$ when $\frac{1}{n + 1} < x \le \frac1n$, for $n = 1, 2, 3, \dots$. Each $x \in (0, 1]$ lies in exactly one such interval, so $f$ is defined everywhere. It is increasing, and it jumps at each point $\tfrac1n$ with $n \ge 2$. By @thm:monotone-integrable it is integrable. Chapter 5 showed that a monotone function has at most countably many points of discontinuity (@prop:monotone-discontinuities-countable), and this example has infinitely many.
:::

## Continuous functions

A continuous function need not be monotone; it can go up and down infinitely often on $[a, b]$. The proof for continuous functions uses instead that the values of $f$ change little over a short piece, by the same amount on all pieces. This is uniform continuity, and the Heine-Cantor theorem of Chapter 6 gives it on a closed interval.

::: theorem thm:continuous-integrable (Continuous functions are integrable)
Each continuous function on $[a, b]$ is integrable on $[a, b]$.
:::

::: proof
By the extreme value theorem (@thm:extreme-value) $f$ is bounded. Let $\varepsilon > 0$. By the Heine-Cantor theorem (@thm:heine-cantor) $f$ is uniformly continuous on $[a, b]$, so there is a $\delta > 0$ with
$$ |f(x) - f(y)| < \frac{\varepsilon}{b - a} \qquad\text{for all } x, y \in [a, b] \text{ with } |x - y| < \delta . $$
Choose $n$ with $h = (b - a)/n < \delta$. On the piece $[x_{k-1}, x_k]$ the function is continuous, so by @thm:extreme-value it takes its supremum and its infimum: $M_k = f(s_k)$ and $m_k = f(t_k)$ for points $s_k, t_k$ of the piece. Then $|s_k - t_k| \le h < \delta$, so $M_k - m_k < \varepsilon/(b - a)$. Hence
$$ U(f, P_n) - L(f, P_n) = \sum_{k=1}^{n} (M_k - m_k) \, h < \frac{\varepsilon}{b - a} \sum_{k=1}^{n} h = \varepsilon , $$
and @thm:riemann-criterion gives the result.
:::

::: lean thm:continuous-integrable
:::

@fig:ri-continuous-integrable shows the proof. Each box over a piece holds the graph over that piece, and its height $M_k - m_k$ is less than the given bound. The boxes have the total width $b - a$, so their total area is less than the bound times $b - a$.

::: figure fig:ri-continuous-integrable {fig=n1-continuous-integrable width=0.8}
The function $f(x) = 1 + 0.8x - 0.35x^2 + 0.04x^3$ on $[0, 4]$ with eight pieces of width $\delta = 0.5$. Over each piece the box $[x_{k-1}, x_k] \times [m_k, M_k]$ holds the graph. Since $|f(x) - f(y)| \le 0.8|x - y|$ on $[0, 4]$, each box has a height less than $0.4$, below the bar $\varepsilon = 0.5$ on the right.
:::

::: example ex:ri-how-many-pieces (How many pieces are enough)
Let $f(x) = x^2$ on $[0, 3]$, and suppose that we want $U - L < 0.01$. For $x, y \in [0, 3]$,
$$ |x^2 - y^2| = |x + y| \, |x - y| \le 6 |x - y| . $$
The proof asks for $|f(x) - f(y)| < 0.01/3$ when $|x - y| < \delta$, so $\delta = 0.01/18$ works. Then $n > 3/\delta = 5400$ pieces suffice. The function is increasing, so the proof of @thm:monotone-integrable also applies, and it gives the gap $3 \cdot 9/n$, which is less than $0.01$ for $n > 2700$. The bound for continuous functions is cruder, since it does not use the order of the values.
:::

The two theorems cover most functions of a first course: polynomials, $\sqrt x$, and the functions $\exp$, $\ln$, $\sin$ and $\cos$ of Chapter 16 on closed intervals of their domains. They also combine with the rules of the next section. A function that is continuous except for finitely many jumps is integrable (@exr:ri-finitely-many-discontinuities), and so is a step function (@exr:ri-step-functions).

::: pitfall pit:ri-continuity-needs-closed
The proof of @thm:continuous-integrable needs $f$ to be continuous on the closed interval $[a, b]$, ends included. The function $1/x$ is continuous on $(0, 1]$, and on $[0, 1]$, with any value at 0, it is unbounded and so not integrable. A function that is continuous on $(a, b)$ and bounded is integrable on $[a, b]$, but this needs a further argument (@exr:ri-finitely-many-discontinuities).
:::

::: check chk:ri-integrable-classes
1. For $f(x) = \sqrt x$ on $[0, 4]$ and $n$ equal pieces, bound $U(f, P_n) - L(f, P_n)$ by the proof of @thm:monotone-integrable. How large must $n$ be for a gap below $10^{-3}$?
2. For $f(x) = x^3$ on $[-1, 1]$, find a $\delta$ that works in the proof of @thm:continuous-integrable for $\varepsilon = 0.1$.
3. Is the function of @ex:ri-infinitely-many-jumps continuous at 0? Is it integrable on $[0, 1]$?
:::
