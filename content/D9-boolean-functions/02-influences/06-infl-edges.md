---
title: The edge isoperimetric inequality
---

Take a set $A$ of points of the cube, and let $f$ be $-1$ on $A$ and $1$ outside. An edge of $Q_n$ with two values of $f$ has one end in $A$ and one end outside. These edges form the *edge boundary* $\partial A$. By @sec:infl-influence, $\mathbf{I}[f] = 2 |\partial A| / 2^n$, so a lower bound for the total influence is a lower bound for the boundary. The inequality of Poincaré gives one: with $\alpha = \mu(A)$, $\operatorname{Var}(f) = 4 \alpha (1 - \alpha)$, so $\mathbf{I}[f] \ge 4 \alpha (1 - \alpha)$. For small sets this is weak.

::: example ex:infl-three-eighths (A set of measure 3/8)
In $\{-1, 1\}^3$ take the three points $(1, 1, 1)$, $(-1, 1, 1)$, $(-1, -1, 1)$, a path of two edges. Each point has $3$ edges, so $9$ ends of edges lie in $A$. The two edges inside $A$ use $4$ of them, and $|\partial A| = 9 - 4 = 5$. So $\mathbf{I}[f] = \frac{2 \cdot 5}{8} = \frac{5}{4}$. Poincaré gives only $4 \cdot \frac{3}{8} \cdot \frac{5}{8} = \frac{15}{16}$. A full search over the $56$ sets of three points finds no boundary below $5$. Three points with no edge between them have $9$.
:::

The example shows the rule: a set with many edges inside has few edges out. Let $e(A)$ be the number of edges with both ends in $A$. Each point has $n$ edges, so

$$ n |A| = 2 e(A) + |\partial A| . $$ {#eq:infl-degree-count}

A subcube has many inside edges. Fix $k$ coordinates to given signs, and let $A$ be the set of the $2^{n-k}$ points that agree with them. Each point of $A$ has $n - k$ neighbours in $A$, and $k$ neighbours outside. So $|\partial A| = k \, 2^{n-k}$ and $2 e(A) = (n - k) 2^{n-k} = |A| \log_2 |A|$.

The **edge isoperimetric inequality** says that no set of the same size has more inside edges.

::: theorem thm:infl-edge-isoperimetry (Edge isoperimetric inequality) {lean="none: planned for Math3/D9/Ch02Influence.lean, which is not written yet"}
Let $A$ be a nonempty set of points of $\{-1, 1\}^n$ with $a = |A|$ points. Then

$$ 2 e(A) \le a \log_2 a , \qquad |\partial A| \ge a \, (n - \log_2 a) . $$

Equality holds for each subcube. In terms of $\alpha = \mu(A) = a / 2^n$ and the function $f$ that is $-1$ on $A$ and $1$ outside,

$$ \mathbf{I}[f] \ge 2 \alpha \log_2 \frac{1}{\alpha} . $$ {#eq:infl-isoperimetry}
:::

The plan of the proof, in four lines:

1. The two bounds are the same, by @eq:infl-degree-count.
2. Cut the cube into two halves by the last coordinate, and use induction on each half.
3. The edges between the halves join a point of the smaller part to its copy, so there are at most as many as the smaller part has points.
4. What is left is an inequality for one real number $t \in [0, 1]$, and a concave function proves it.

::: proof
By @eq:infl-degree-count, $|\partial A| = n a - 2 e(A)$, so the second bound follows from the first. Also $\mathbf{I}[f] = 2 |\partial A| / 2^n \ge 2 \alpha (n - \log_2 a) = 2 \alpha \log_2 (2^n / a)$, which is @eq:infl-isoperimetry. We prove $2 e(A) \le a \log_2 a$ by induction on $n$.

For $n = 1$ the cube has two points and one edge. If $a = 1$, both sides are $0$. If $a = 2$, both sides are $2$.

Let $n \ge 2$. For $b \in \{-1, 1\}$ let $A_b$ be the set of the points $x' \in \{-1, 1\}^{n-1}$ with $(x', b) \in A$, and $a_b = |A_b|$. The map $x_n \mapsto -x_n$ is a symmetry of the cube, so we may assume $a_1 \ge a_{-1}$. Then $a_1 \ge 1$. An edge inside $A$ lies in one of the two halves, or it joins $(x', 1)$ and $(x', -1)$ with $x' \in A_1 \cap A_{-1}$. There are at most $a_{-1}$ edges of the third kind. The induction hypothesis holds for $A_1$, and for $A_{-1}$ if it is nonempty. With $0 \log_2 0 = 0$,

$$ 2 e(A) \le a_1 \log_2 a_1 + a_{-1} \log_2 a_{-1} + 2 a_{-1} . $$

It remains to show that the right side is at most $(a_1 + a_{-1}) \log_2 (a_1 + a_{-1})$. If $a_{-1} = 0$, the two sides are equal. Otherwise put $t = a_{-1} / a_1 \in (0, 1]$. Then $a_{-1} \log_2 a_{-1} = a_1 t (\log_2 a_1 + \log_2 t)$ and $(a_1 + a_{-1}) \log_2 (a_1 + a_{-1}) = a_1 (1 + t)(\log_2 a_1 + \log_2 (1 + t))$. The terms with $\log_2 a_1$ are the same on both sides. After division by $a_1$ it remains to show $g(t) \ge 0$ for

$$ g(t) = (1 + t) \log_2 (1 + t) - t \log_2 t - 2t , \qquad 0 < t \le 1 . $$

We have $g(1) = 2 - 0 - 2 = 0$, and $g(t) \to 0$ as $t \to 0$, since $t \log_2 t \to 0$. Put $g(0) = 0$, so $g$ is continuous on $[0, 1]$. For $0 < t < 1$,

$$ g''(t) = \frac{1}{\ln 2} \Big( \frac{1}{1 + t} - \frac{1}{t} \Big) < 0 . $$

So $g$ is concave on $[0, 1]$. A concave function lies above the chord between its end values. Both ends are $0$, so $g \ge 0$ on $[0, 1]$. The equality for subcubes was computed before the theorem.
:::

Where did the proof use the structure of the cube? In step 3: each half is again a cube, and the edges between the two halves form a perfect matching. Equality needs $\log_2 a = 2 e(A) / a$, a rational number, so $a$ is a power of $2$. For these sizes @exr:infl-subcube-equality shows that subcubes are the only sets with equality.

For $\frac{1}{2} < \alpha < 1$ apply it to the complement of $A$, which has the same boundary. So $\mathbf{I}[f] \ge 2 \alpha' \log_2 (1/\alpha')$ with $\alpha' = \min(\alpha, 1 - \alpha)$. The table compares the two bounds at $\alpha = 2^{-k}$.

| $k$ | $\alpha$ | Poincaré $4 \alpha (1 - \alpha)$ | isoperimetry $2 \alpha \log_2 (1/\alpha)$ | quotient |
| --- | --- | --- | --- | --- |
| $1$ | $\frac{1}{2}$ | $1$ | $1$ | $1$ |
| $2$ | $\frac{1}{4}$ | $0.75$ | $1$ | $1.33$ |
| $3$ | $\frac{1}{8}$ | $0.4375$ | $0.75$ | $1.71$ |
| $4$ | $\frac{1}{16}$ | $0.2344$ | $0.5$ | $2.13$ |
| $6$ | $\frac{1}{64}$ | $0.0615$ | $0.1875$ | $3.05$ |
| $10$ | $2^{-10}$ | $0.00390$ | $0.01953$ | $5.00$ |
| $20$ | $2^{-20}$ | $3.81 \cdot 10^{-6}$ | $3.81 \cdot 10^{-5}$ | $10.00$ |

The quotient is $\frac{k}{2(1 - 2^{-k})}$, about $\frac{1}{2} \log_2 \frac{1}{\alpha}$. So for small sets the isoperimetric bound is better by a factor that grows without bound. @fig:infl-isoperimetry shows both curves with all Boolean functions on four bits.

::: figure fig:infl-isoperimetry {fig=d9-infl-isoperimetry width=0.9}
The total influence against $\alpha = \Pr[f = -1]$ for all $2^{16}$ Boolean functions on four bits: $80$ distinct points. The solid curve is $2 \alpha \log_2 (1/\alpha)$ and the dashed curve is $4 \alpha (1 - \alpha)$. The larger dots are the subcubes, at $\alpha = \frac{1}{16}, \frac{1}{8}, \frac{1}{4}, \frac{1}{2}$, on the solid curve. No point lies below either curve. For $\alpha > \frac{1}{2}$ the complement gives a larger bound, so the solid curve is weak there.
:::

::: check chk:infl-edges

1. Find $|\partial A|$ for a set $A$ of two neighbours in $Q_4$, and compare it with the bound.
2. Why is the bound $a(n - \log_2 a)$ never sharp when $a = 3$?
3. For $\alpha = \frac{3}{4}$, which of the two bounds of the table is larger?
:::
