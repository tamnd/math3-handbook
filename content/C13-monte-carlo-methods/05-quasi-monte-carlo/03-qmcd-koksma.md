---
title: The inequalities of Koksma and Hlawka
---

A rule with points of small discrepancy integrates indicators of boxes well. The inequalities of this section extend this to all functions of bounded variation: the error is at most the variation times the star discrepancy. The bound splits the error into a factor of the function and a factor of the points, so we can choose the points without knowing the function.

## One dimension

::: theorem thm:qmcd-koksma (Koksma's inequality) {lean="none: not in Mathlib; BoundedVariationOn and eVariationOn are there, but no discrepancy"}
Let $f : [0, 1] \to \mathbb{R}$ have bounded variation $V(f)$ on $[0, 1]$ (@def:bv-bounded-variation), and let $x_0, \dots, x_{n-1} \in [0, 1)$. Then

$$ \Big\lvert \frac{1}{n} \sum_{i < n} f(x_i) - \int_0^1 f(x) \, dx \Big\rvert \le V(f) \, D^*_n . $$
:::

::: proof
By the theorem of Jordan (@thm:bv-jordan), $f = f(0) + p - q$, where $p$ and $q$ are increasing, $p(0) = q(0) = 0$ and $p(1) + q(1) = V(f)$. The rule is exact on constants, so the error of $f$ is the error of $p$ minus the error of $q$. It suffices to show that an increasing $g$ with $g(0) = 0$ has an error of at most $g(1) D^*_n$.

Let $G = g(1)$, so $0 \le g \le G$. For each $x$, $g(x) = \int_0^G \mathbb{1}\{g(x) > t\} \, dt$. The set $U_t = \{x : g(x) > t\}$ contains every $y \ge x$ when it contains $x$, so it is $(c, 1]$ or $[c, 1]$ for some $c$, or empty. The function $(x, t) \mapsto \mathbb{1}\{g(x) > t\}$ is Borel on $[0, 1] \times [0, G]$, because $g$ is monotone, and it is bounded. By Tonelli's theorem (@thm:fub-tonelli) for the integral, and by linearity for the finite sum,

$$ Q_n(g) - \int_0^1 g = \int_0^G \Big( Q_n(\mathbb{1}_{U_t}) - \lambda(U_t) \Big) \, dt . $$

If $U_t = (c, 1]$, then $\mathbb{1}_{U_t} = 1 - \mathbb{1}_{[0, c]}$ on $[0,1]$. The indicators of $[0, a)$ decrease to the indicator of $[0, c]$ as $a$ decreases to $c$. (For $c = 1$, all points and all of $[0,1)$ lie in $[0, c]$, and the error is $0$.) So the error of $\mathbb{1}_{[0, c]}$ is a limit of local discrepancies, and its absolute value is at most $D^*_n$. If $U_t = [c, 1]$, the error of $\mathbb{1}_{U_t}$ is $-\delta(c)$. In each case the integrand above is at most $D^*_n$ in absolute value, so $\lvert Q_n(g) - \int g \rvert \le G D^*_n$.
:::

The inequality cannot be improved. For $0 < a < 1$ the indicator of $[0, a)$ has the variation $1$ and the error $\delta(a)$, so the supremum of the error over the functions with $V(f) \le 1$ is exactly $D^*_n$.

## The identity of Hlawka and Zaremba

In $d$ dimensions the variation of Jordan has several analogues. The one that fits the star discrepancy measures each mixed derivative on the face of the cube where the other coordinates are $1$. For $u \subseteq \{1, \dots, d\}$ we write $(x_u; 1)$ for the point with the coordinates $x_j$ for $j \in u$ and $1$ for $j \notin u$. The derivative $\partial^u f$ is taken once in each coordinate of $u$, in the order of decreasing index. By Schwarz's theorem the order does not matter, but we do not need this.

::: definition def:qmcd-hardy-krause (Variation in the sense of Hardy and Krause) {lean="none: a definition of this chapter; not in Mathlib"}
Let $f$ have continuous derivatives $\partial^u f$ on $[0, 1]^d$ for all $u \subseteq \{1, \dots, d\}$. The variation in the sense of Hardy and Krause, or **Hardy-Krause variation**, of $f$ is

$$ V_{\mathrm{HK}}(f) = \sum_{\emptyset \ne u \subseteq \{1, \dots, d\}} \int_{[0, 1]^{\lvert u \rvert}} \lvert \partial^u f(x_u; 1) \rvert \, dx_u . $$
:::

For general $f$ the definition uses the variation of Vitali on each face with the anchor $1$. It is a supremum over grids of sums of alternating sums of $f$ at the corners of the cells. For $f$ as above the two definitions agree [@dick2013, Section 3.5]. Before the general identity, here is the smallest case. Take $d = 2$, $f(x) = x_1 x_2$ with $\theta = 1/4$, and the four points

$$ (0, 0), \quad (1/2, 1/3), \quad (1/4, 2/3), \quad (3/4, 1/9) . $$

The rule gives $Q_4(f) = \frac{1}{4}(0 + \frac{1}{6} + \frac{1}{6} + \frac{1}{12}) = \frac{5}{48}$, so the error is $-\frac{7}{48}$. The derivatives $\partial_1 f(x_1, 1) = 1$, $\partial_2 f(1, x_2) = 1$ and $\partial_{12} f = 1$ are constant, so $V_{\mathrm{HK}}(f) = 3$. Now integrate the local discrepancy over the two edges and the square:

$$ I_1 = \int_0^1 \delta(x_1, 1) \, dx_1 = \frac{1}{8}, \qquad I_2 = \int_0^1 \delta(1, x_2) \, dx_2 = \frac{2}{9}, \qquad I_{12} = \int_{[0,1]^2} \delta = \frac{29}{144} . $$

For example $I_1 = \frac{1}{4} \sum_i (1 - x_{i1}) - \frac{1}{2}$, since the point $x_i$ lies in $[0, a_1) \times [0, 1)$ for $a_1 > x_{i1}$. Then $-I_1 - I_2 + I_{12} = \frac{-18 - 32 + 29}{144} = -\frac{7}{48}$, the error. The **Koksma-Hlawka inequality** below says that this is no accident.

::: theorem thm:qmcd-koksma-hlawka (Koksma-Hlawka inequality) {lean="none: not in Mathlib"}
Let $f$ have continuous derivatives $\partial^u f$ on $[0, 1]^d$ for all $u \subseteq \{1, \dots, d\}$, and let $x_0, \dots, x_{n-1} \in [0, 1)^d$. Then the error is

$$ Q_n(f) - \pi(f) = \sum_{\emptyset \ne u \subseteq \{1, \dots, d\}} (-1)^{\lvert u \rvert} \int_{[0, 1]^{\lvert u \rvert}} \delta(x_u; 1) \, \partial^u f(x_u; 1) \, dx_u , $$

and so $\lvert Q_n(f) - \pi(f) \rvert \le V_{\mathrm{HK}}(f) \, D^*_n$.
:::

::: proof
*Plan.* Write $f(y) = \sum_u (-1)^{\lvert u \rvert} \int_{[y_u, 1]} \partial^u f(x_u; 1) \, dx_u$ by the fundamental theorem of calculus in each coordinate. Average over the points and subtract the integral. Exchange the sum over $u$ with the integral by Fubini's theorem. The error becomes a sum of integrals of the local discrepancy against $\partial^u f$ on the faces, and $\lvert \delta \rvert \le D^*_n$.

*Step 1.* For each $y \in [0, 1]^d$,

$$ f(y) = \sum_{u \subseteq \{1, \dots, d\}} (-1)^{\lvert u \rvert} \int_{[y_u, 1]} \partial^u f(x_u; 1) \, dx_u , \tag{1} $$

where $[y_u, 1] = \prod_{j \in u} [y_j, 1]$ and the term of $u = \emptyset$ is $f(1, \dots, 1)$. For $d = 1$ this is $f(y) = f(1) - \int_y^1 f'(x) \, dx$. For $d > 1$, first $f(y) = f(y', 1) - \int_{y_d}^1 \partial_d f(y', x_d) \, dx_d$ with $y' = (y_1, \dots, y_{d-1})$. Apply (1) in $d - 1$ variables to $y' \mapsto f(y', 1)$ and, for each fixed $x_d$, to $y' \mapsto \partial_d f(y', x_d)$. Their derivatives $\partial^v$ for $v \subseteq \{1, \dots, d-1\}$ are $\partial^v f$ and $\partial^{v \cup \{d\}} f$, which are continuous, because $\partial^{v \cup \{d\}}$ takes $\partial_d$ first. The second family is integrated over $x_d \in [y_d, 1]$, and Fubini's theorem (@thm:fub-fubini) for a continuous function on a box merges the integrals. The sets $v$ and $v \cup \{d\}$ run over all $u$, with the right signs.

*Step 2.* Write $\int_{[y_u, 1]} g(x_u) \, dx_u = \int_{[0,1]^{\lvert u \rvert}} \mathbb{1}\{y_u \le x_u\} g(x_u) \, dx_u$, where $y_u \le x_u$ holds in each coordinate of $u$. Put $y = x_i$ in (1) and average over $i$. Then integrate (1) over $y \in [0, 1]^d$, and exchange the integrals by Fubini's theorem; the integrand is bounded and measurable on a product of cubes. Since $\int \mathbb{1}\{y_u \le x_u\} \, dy = \prod_{j \in u} x_j$, the terms of $u = \emptyset$ cancel and

$$ Q_n(f) - \pi(f) = \sum_{u \ne \emptyset} (-1)^{\lvert u \rvert} \int_{[0,1]^{\lvert u \rvert}} \Big( \frac{1}{n} \sum_i \mathbb{1}\{x_{i,u} \le x_u\} - \prod_{j \in u} x_j \Big) \partial^u f(x_u; 1) \, dx_u . $$

*Step 3.* The bracket is $\delta(x_u; 1)$ except that it uses $\le$ where $\delta$ uses $<$; for $j \notin u$ the condition $x_{ij} < 1$ always holds. The two differ only where $x_j = x_{ij}$ for some $i$ and some $j \in u$, a finite union of hyperplanes, which has measure zero. This proves the identity. Last, $\lvert \delta(x_u; 1) \rvert \le D^*_n$, so the absolute value of the term of $u$ is at most $D^*_n \int \lvert \partial^u f(x_u; 1) \rvert \, dx_u$, and the sum over $u$ gives $V_{\mathrm{HK}}(f) D^*_n$.
:::

The inequality holds for every $f$ of bounded variation in the sense of Hardy and Krause, with the general definition. This is due to Hlawka [@hlawka1961], and the volume does not prove it [@dick2013, Section 3.5, (3.15)]. For the four points above, the program finds $D^*_4 = 0.5$, so the bound is $3 D^*_4 = 1.5$ against the error $7/48 = 0.145833$.

::: pitfall pit:qmcd-infinite-variation (Many simple functions have infinite variation)
The indicator of the triangle $\{x_1 + x_2 \le 1\}$ has $V_{\mathrm{HK}} = \infty$ (@exr:qmcd-hk-variation). So does every indicator of a set whose boundary is not made of faces parallel to the axes. For such functions the inequality says nothing, although quasi-Monte Carlo rules often still work well on them.
:::

::: check chk:qmcd-koksma

1. What is $V(f)$ for $f(x) = e^x$ on $[0, 1]$, and what does Koksma's inequality give for the midpoints $(2i - 1)/(2n)$?
2. Compute $V_{\mathrm{HK}}$ of $f(x) = x_1 + x_2$ on $[0, 1]^2$.
3. In the identity, why does the term of $u = \emptyset$ disappear?
:::
