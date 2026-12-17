---
title: "Link: flows on the torus and continued fractions"
---

This section returns to Poincaré's question about flows on the torus, and it finds the closest returns of an irrational rotation from the continued fraction of the rotation number, as in T1. The later chapters do not depend on it.

## Flows on the torus {#sec:rotn-torus-flows link=T1}

Let $v(x, y)$ be a $C^1$ function with the period $1$ in $x$ and in $y$, and consider the system $x' = 1$, $y' = v(x, y)$ on the torus $\mathbb{R}^2/\mathbb{Z}^2$. A solution with $x(0) = 0$ has $x(t) = t$, and $y(t)$ solves $y' = v(t, y)$. Let $F(s)$ be the value at $t = 1$ of the solution with $y(0) = s$. Then $F$ is the lift of the return map to the circle $\{ x = 0 \}$. It is continuous and increasing, since solutions cannot cross, and $F(s + 1) = F(s) + 1$, since $y + 1$ is a solution whenever $y$ is. So $F$ is the lift of a circle homeomorphism, as in the Prüfer map of @sec:rotn-homeomorphisms, and in fact of a $C^1$ diffeomorphism. Its rotation number is the mean slope of the orbits,
$$ \rho(F) = \lim_{t \to \infty} \frac{y(t)}{t} . $$
By @thm:rotn-rational the torus carries a closed orbit when $\rho$ is rational, and by Denjoy's theorem every orbit is dense when $\rho$ is irrational and $v$ is $C^2$. This answers the question of Poincaré that opened the subject [@poincare1885; @denjoy1932].

The simplest case is the linear flow with $v = \alpha$ constant. Its return map is the rotation $R_\alpha$, as in @sec:orb-flows-maps. @fig:rotn-torus-flow shows an orbit and its crossings of the section.

::: figure fig:rotn-torus-flow {fig=n10-rotn-torus-flow panels=2 width=1.0}
The linear flow $x' = 1$, $y' = \alpha$ on the torus, drawn on the unit square with opposite sides glued, for the golden ratio $\alpha = (\sqrt5 - 1)/2$. (a) The orbit of $(0, 0)$ for $0 \le t \le 8$; it crosses the left side at the points $y_n = n\alpha \bmod 1$. (b) The points $y_0, \ldots, y_8$ of the section, the first steps of an orbit of $R_\alpha$; the closest returns to $y_0 = 0$ come at $n = 1, 2, 3, 5, 8$.
:::

## Closest returns and convergents

Let $\rho$ be irrational, with the continued fraction $\rho = [a_0; a_1, a_2, \ldots]$ of @def:cfr-continued-fraction and the convergents $p_k/q_k$ of @def:cfr-convergent. A closest return time of $\rho$ was defined in @sec:rotn-denjoy: a $q \ge 1$ with $\| q\rho \| < \| j\rho \|$ for $1 \le j < q$. The continued fraction lists them.

::: proposition prop:rotn-closest-returns (Closest returns are the denominators of the convergents)
Let $\rho$ be irrational, with the convergents $p_k/q_k$.

1. Every denominator $q_k$ with $k \ge 1$ is a closest return time of $\rho$, and $\| q_k \rho \| = |q_k \rho - p_k|$.
2. Every closest return time $q \ge 2$ is one of the $q_k$.
3. The differences $q_k \rho - p_k$ alternate in sign, so the closest returns of the orbit of $0$ under $R_\rho$ approach $0$ from the two sides in turn.
:::

::: proof
1. Let $k \ge 1$ and $1 \le j < q_k$. For any integer $p$ the fraction $p/j$ differs from $p_k/q_k$, since $p_k/q_k$ is in lowest terms and $j < q_k$. @thm:cfr-best-approximation, applied with $n = k$, gives $|j\rho - p| > |q_k\rho - p_k|$ for every $p$, so $\| j\rho \| > |q_k \rho - p_k|$. By @thm:cfr-error, $|q_k\rho - p_k| < 1/q_{k+1} \le \frac12$ for $k \ge 1$, so this number is $\| q_k\rho \|$.
2. This is the statement that every best approximation is a convergent, @exr:cfr-best-converse of T1, in the language of the circle.
3. By @thm:cfr-error, $\rho - p_k/q_k$ has the sign of $(-1)^k$.
:::

For the golden ratio all partial quotients are $1$, and the $q_k$ are the Fibonacci numbers. For $\sqrt2 = [1; 2, 2, 2, \ldots]$ they are $1, 2, 5, 12, 29, 70, \ldots$. The function `ClosestReturns` of the package `rotation` finds the closest returns of an orbit directly and checks both lists. A large partial quotient $a_{k+1}$ means a long wait from $q_k$ to $q_{k+1} = a_{k+1} q_k + q_{k-1}$, and a close return at $q_k$, since $\| q_k \rho \| < 1/q_{k+1}$. So the numbers $\rho$ with bounded partial quotients, such as the golden ratio, are the ones that rational numbers approximate worst, and the orbits of $R_\rho$ spread most evenly. These are the numbers of Arnold's and Herman's theorems on smooth conjugacy.

## The three distance theorem

The points $0, \rho, 2\rho, \ldots, (N - 1)\rho$ cut the circle into $N$ arcs. The closest returns control their lengths, and the result was conjectured by Steinhaus and proved by Vera Sós, Stanisław Świerczkowski and others in the late 1950s [@swierczkowski1958].

::: proposition prop:rotn-three-distance (The three distance theorem)
For every real $\rho$ and every $N \ge 1$, the points $j\rho \bmod 1$, $0 \le j < N$, cut the circle into arcs of at most three different lengths. When there are three, the largest is the sum of the other two.
:::

We do not prove it here. The shortest length is easy to find: two of the points differ by $d\rho$ with $1 \le d < N$. So the shortest arc has the length $\| q\rho \|$ for the largest closest return time $q < N$, which is a $q_k$ by @prop:rotn-closest-returns. @exr:rotn-three-gaps works out the other lengths for $\rho = \sqrt2 - 1$ and small $N$. @fig:rotn-three-distance plots the lengths for the golden ratio. The function `Gaps` of the package `rotation` computes them, and its test checks the theorem for $N \le 400$.

::: figure fig:rotn-three-distance {fig=n10-rotn-three-distance panels=1 width=0.8}
The lengths of the arcs cut out by the points $j\alpha \bmod 1$, $0 \le j < N$, for the golden ratio $\alpha = (\sqrt5 - 1)/2$ and $2 \le N \le 40$, on a logarithmic scale. For each $N$ there are at most three lengths, and there are two exactly when $N$ is a Fibonacci number $2, 3, 5, 8, 13, 21, 34$. All the lengths are powers $\alpha^j$ of $\alpha$.
:::

::: check chk:rotn-link-t1
1. Find the first five closest return times of $\rho = \sqrt3 - 1 = [0; 1, 2, 1, 2, \ldots]$.
2. The flow $x' = 1$, $y' = \frac25$ on the torus has closed orbits. How many times does each one wind around in the $x$ direction before it closes?
3. How many different lengths do the points $0, \frac13, \frac23$ cut out of the circle?
:::
