---
title: Coarse thresholds and local structure
---

@sec:shth-friedgut-kalai left the triangle and connectivity open. This section settles both, finds what the coarse examples share, and states what is known about the cause.

## The triangle is coarse

For $n \ge 3$ let $T_n$ be the property "the graph contains a triangle", an up-set on $N = \binom{n}{2}$ bits. Let $M = \binom{n}{3}$, the number of triples of vertices.

::: proposition prop:shth-triangle (The triangle has a coarse threshold) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
For $0 < t < 1$ let $c_t = (6 \ln(1/(1 - t)))^{1/3}$.

1. For each $n \ge 3$ and $0 \le p \le 1$, $\mu_p(T_n) \le 1 - (1 - p^3)^M$, and $n \, p_t(T_n) \ge c_t \, (1 + c_t^3/n^3)^{-1/3}$.
2. $n \, p_t(T_n) \to c_t$ as $n \to \infty$.
3. For $0 < \varepsilon < \frac{1}{2}$, $W(\varepsilon)/\lambda_c \to (c_{1 - \varepsilon} - c_\varepsilon)/c_{1/2} > 0$. So $(T_n)$ has a coarse threshold.
:::

::: proof
Part 1. For a triple $U$ of vertices, let $D_U$ be the set of graphs in which $U$ is not a triangle. Each $D_U$ is a down-set, and an intersection of down-sets is a down-set. So Harris's inequality (@thm:corr-harris), used $M - 1$ times, gives
$$ 1 - \mu_p(T_n) = \mu_p\Big(\bigcap_U D_U\Big) \ge \prod_U \mu_p(D_U) = (1 - p^3)^M . $$
By continuity $\mu_{p_t} = t$. Put $L = \ln(1/(1 - t)) = c_t^3/6$. Then $(1 - p_t^3)^M \le 1 - t = e^{-L}$, so $p_t^3 \ge 1 - e^{-L/M} \ge L/(M + L)$, since $1 - e^{-x} \ge x/(1 + x)$ for $x \ge 0$. With $M \le n^3/6$ this gives $p_t^3 \ge c_t^3/(n^3 + c_t^3)$.

Part 2. Let $F(c) = 1 - e^{-c^3/6}$. By @prop:gnp-cycles-poisson, $\mu_{c/n}(T_n) \to F(c)$ for each $c > 0$. The function $F$ is continuous and increasing, and $F(c_t) = t$. Fix $0 < \delta < c_t$. For large $n$, $\mu_{(c_t - \delta)/n} < t < \mu_{(c_t + \delta)/n}$. Since $\mu_p$ does not decrease in $p$, this gives $(c_t - \delta)/n \le p_t \le (c_t + \delta)/n$.

Part 3. By part 2, $p_c \to 0$, so $\lambda_c = p_c$ for large $n$, and $W(\varepsilon)/p_c = (n p_{1 - \varepsilon} - n p_\varepsilon)/(n p_{1/2})$. The limit is positive since $c_t$ increases in $t$.
:::

The numbers are $c_{0.1} = 0.8582$, $c_{1/2} = 1.6081$ and $c_{0.9} = 2.3995$, so $W(0.1)/p_c \to 0.9584$. This is the $0.958$ of @sec:shth-opening. The bound of part 1 is exact in the limit: at $p = c/n$, $(1 - p^3)^M \to e^{-c^3/6}$. Harris gives only one side of the window at each $n$. The second moment gives the other side (@exr:shth-triangle-second).

The influences show why the window is wide. An edge $\{u, v\}$ is a pivotal coordinate only if some third vertex is joined to both $u$ and $v$. So $\operatorname{Inf}_e^{(p)}[T_n] \le (n - 2) p^2$ for each edge $e$, and
$$ p \, \mathbf{I}^{(p)}[T_n] \le N (n - 2) p^3 = 3 M p^3 \le \tfrac{1}{2} (np)^3 . $$
At $p = c_{1/2}/n$ the right side is $3 \ln 2 = 2.08$, for every $n$. The next lemma shows that a coarse window always contains such a point.

::: lemma lem:shth-coarse-point (A wide window has a point of small influence) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Let $A$ be a nontrivial up-set, $0 < \varepsilon < \frac{1}{2}$ and $\gamma > 0$, with $W_A(\varepsilon) \ge \gamma p_c$. Then some $p \in (p_\varepsilon, p_{1 - \varepsilon})$ has $p \, \mathbf{I}^{(p)}[A] < 1 + 1/\gamma$.
:::

::: proof
By continuity $\mu_{p_\varepsilon} = \varepsilon$ and $\mu_{p_{1 - \varepsilon}} = 1 - \varepsilon$, so $p_\varepsilon < p_{1 - \varepsilon}$. By the mean value theorem and @thm:shth-margulis-russo, some $p$ between them has $\mathbf{I}^{(p)}[A] = (1 - 2\varepsilon)/W(\varepsilon)$. Since $p_\varepsilon \le p_c$, $p < p_{1 - \varepsilon} \le p_c + W(\varepsilon) \le (1/\gamma + 1) W(\varepsilon)$. So $p \, \mathbf{I}^{(p)}[A] < 1 + 1/\gamma$.
:::

Let a sequence with $p_c \le \frac{1}{2}$ have a coarse threshold. Then for some $\varepsilon$ and $\gamma > 0$, $W(\varepsilon) \ge \gamma p_c$ for infinitely many $m$. The lemma gives points $p_m$ in the windows where $p_m \mathbf{I}^{(p_m)}[A_m]$ stays bounded.

## Connectivity is sharp

Let $C_n$ be the property "the graph is connected". For $0 < t < 1$ let $d_t = -\ln \ln(1/t)$, so that $e^{-e^{-d_t}} = t$. By @thm:gnp-connectivity, $\mu_p(C_n) \to e^{-e^{-d}}$ at $p = (\ln n + d)/n$. The argument of part 2 above, with $(\ln n + d)/n$ in place of $c/n$, gives $n p_t - \ln n \to d_t$. So $n W(\varepsilon) \to d_{1 - \varepsilon} - d_\varepsilon$ and $n p_c/\ln n \to 1$. Hence
$$ \frac{W(\varepsilon)}{p_c} \cdot \ln n \to d_{1 - \varepsilon} - d_\varepsilon , $$
and the threshold is sharp. This is @cor:gnp-connectivity-sharp in the language of this chapter. For $\varepsilon = 0.1$ the limit is $2.2504 + 0.8340 = 3.0844$, the $3.08/\ln n$ of @sec:shth-opening.

By the mean value theorem and @thm:shth-margulis-russo, some $p$ in the window has $p \, \mathbf{I}^{(p)}[C_n] = p(1 - 2\varepsilon)/W(\varepsilon) \ge p_\varepsilon (1 - 2\varepsilon)/W(\varepsilon)$. Since $p_\varepsilon/W(\varepsilon) \to \infty$, this tends to $\infty$. So $p \, \mathbf{I}^{(p)}$ grows for connectivity at such points, and it stays bounded for the triangle.

## Local structure

The coarse examples share one feature: a small part of the input decides them. The OR needs one bit, and the triangle needs three edges. @fig:shth-local shows a sample near $p_c$ of the triangle.

::: figure fig:shth-local {fig=d9-shth-local width=0.55}
A sample of $G(30, p)$ with $p = 1.6/30$, near the critical probability of the triangle. It has $23$ edges. Its one triangle, shaded, decides the property; the other $20$ edges play no part.
:::

The tribes of fixed width $w$ are a third example. With $s$ blocks and $s \to \infty$, $W(0.1)/p_c$ tends to $(\log_2 10)^{1/w} - (\log_2 (10/9))^{1/w}$, which is $3.1699$, $1.4327$ and $0.9584$ for $w = 1$, $2$ and $3$ (@exr:shth-tribes). For $w = 3$ this is the number of the triangle. In the same way, "the circle of $n$ bits has three ones in a row" has $p_c$ of order $n^{-1/3}$ and a coarse threshold [@odonnell2014, Example 10.45].

When the run must be long, the threshold is sharp. Let $r = \lceil \log_2 n \rceil$, and let $A$ be the set of points of the circle with $r$ ones in a row. Rotations keep $A$, so $A$ is transitive, and @exr:shth-runs shows $\frac{1}{4} < p_c < \frac{3}{4}$ for large $n$. So @cor:shth-sharp applies. An exact count gives $W(0.1) = 0.2916$, $0.1716$ and $0.1189$ for $n = 2^6$, $2^{10}$ and $2^{14}$. Then $W(0.1) \ln n$ is $1.21$, $1.19$ and $1.15$. These numbers suggest a window of order $1/\ln n$, the order of the bound @eq:shth-fk.

## The theorems of Friedgut and Bourgain

A DNF formula (@def:tlrn-dnf) is *monotone* if no literal in it is negated. On $\{0, 1\}^n$ each term then asks that some coordinates are all $1$, so the formula defines an up-set. For a graph property, a term of width $w$ is a graph with at most $w$ edges, and the formula says "the graph contains one of these graphs". The triangle is a monotone DNF of width $3$.

::: theorem thm:shth-friedgut (Friedgut's sharp threshold theorem) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
There is a function $w \colon (0, \infty) \times (0, 1) \to (0, \infty)$ with this property. Let $A$ be an increasing graph property, $0 < p \le \frac{1}{2}$, $K > 0$, and $4p(1 - p) \, \mathbf{I}^{(p)}[A] \le K$. Then for each $\varepsilon \in (0, 1)$ a monotone DNF formula $g$ of width at most $w(K, \varepsilon)$ has $\mu_p(A \mathbin{\triangle} \{g = 1\}) \le \varepsilon$.
:::

We do not prove this theorem. The book of O'Donnell states it in this form, with its total influence $4p(1 - p) \mathbf{I}^{(p)}$ (@pit:shth-normalization), and credits it to Friedgut [@odonnell2014, Section 10.5] [@friedgut1999]. The width does not depend on $n$ or on $p$. With @lem:shth-coarse-point it gives the cause of a coarse threshold. Let increasing graph properties $A_m$ with $p_c \le \frac{1}{2}$ have a coarse threshold. For infinitely many $m$ then $W(\varepsilon) \ge \gamma p_c$, so @eq:shth-fk gives $p_c \le N^{-a}$ with $a = \gamma/(320 \ln(1/\varepsilon))$. So $p_c \to 0$ along these $m$, and by @cor:shth-window the whole window lies below $\frac{1}{2}$ for large $m$. Then at points $p_m$ of infinitely many windows, $A_m$ is close to a property "contains one of these small graphs". So to prove a sharp threshold, it is enough to show that no such formula is close to the property. O'Donnell notes that this step takes some work in random graph theory.

Friedgut also proved a form for hypergraph properties. With it he showed sharp thresholds for "a random $3$-uniform hypergraph has a perfect matching" and for "a random DNF formula of width $3$ is always true". By O'Donnell, $p_c$ was not known precisely for either property; we did not check later work. D18 goes further with random formulas.

Bourgain proved a weaker conclusion that needs no monotone condition [@odonnell2014, Section 10.5]. On the biased cube it says this. Let $4p(1 - p) \, \mathbf{I}^{(p)}[A] \le K$ and $\mu_p(A)(1 - \mu_p(A)) \ge \frac{1}{400}$. Then for some $\tau \ge \exp(-O(K^2))$, with probability at least $\tau$, a point $x \sim \mu_p$ has a set $T$ of $O(K)$ coordinates with this property. To fix them at their values in $x$ moves the probability of $A$ by at least $\tau/2$, in the same direction for all such $x$. The constants in $O(\cdot)$ are absolute. O'Donnell proves this; we do not. Keevash, Lifshitz, Long and Minzer assume that $A$ is monotone, $0 < p \le \frac{1}{2}$, $\mu_p(A)$ is bounded away from $0$ and $1$, and $\mathbf{I}^{(p)}[A] \le K/p$. They find a set $J$ of $O(K)$ coordinates with $\Pr[A \mid x_J = 1] \ge \mu_p(A) + e^{-O(K)}$ [@keevashlifshitzlongminzer2023, Theorem 1.4]. By their account, an example of Ben-Or and Linial shows that $e^{-O(K)}$ cannot be improved.

Hatami went further: for each $\varepsilon > 0$, a function with values $\pm 1$ and total influence at most $K$ is $\varepsilon$-close to an $\exp(O(K^3/\varepsilon^3))$-"pseudo-junta" [@hatami2012] [@odonnell2014, Section 10.5]. A pseudo-junta depends on the measure, so this is not a statement about formulas.

::: check chk:shth-coarse

1. Use part 1 of @prop:shth-triangle to give a lower bound for $p_c(T_{100})$.
2. Why does @lem:shth-coarse-point need $W(\varepsilon) \ge \gamma p_c$ and not $W(\varepsilon) \ge \gamma \lambda_c$, when $p_c > \frac{1}{2}$?
3. Give a monotone DNF of width $2$ for "the graph has a vertex of degree at least $2$".
:::
