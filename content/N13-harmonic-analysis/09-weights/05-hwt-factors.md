---
title: Factors
---

If $w_1$ and $w_2$ are $A_1$ weights, then $w_1 w_2^{1-p}$ is an $A_p$ weight, as we shall see in three lines. Jones proved that all $A_p$ weights have this form. So the class $A_1$, which has the simplest condition, gives all other classes. The proof needs a method to make $A_1$ weights with a prescribed size. The powers of @thm:hwt-coifman-rochberg do this for $M$. The following algorithm does it for every bounded sublinear operator in the place of $M$.

## An algorithm for majorants

::: lemma lem:hwt-algorithm (Rubio de Francia algorithm) {lean="none: new; the series is not in Mathlib"}
Let $\mu$ be a measure and $1 \le p < \infty$. Let $S$ map the functions $h \ge 0$ of $L^p(\mu)$ to functions $Sh \ge 0$ of $L^p(\mu)$, with $S(h_1 + h_2) \le S h_1 + S h_2$ and $S(ch) = c \, S h$ for $c \ge 0$ almost everywhere. Let $\lVert Sh \rVert_p \le B \lVert h \rVert_p$ with $B > 0$. For $h \ge 0$ in $L^p(\mu)$ let
$$ \mathcal{R} h = \sum_{k=0}^\infty \frac{S^k h}{(2B)^k} , \qquad S^0 h = h . $$ {#eq:hwt-algorithm}
The series converges almost everywhere and in $L^p(\mu)$, and

1. $h \le \mathcal{R} h$;
2. $\lVert \mathcal{R} h \rVert_p \le 2 \lVert h \rVert_p$;
3. $S(\mathcal{R} h) \le 2B \, \mathcal{R} h$ almost everywhere.
:::

This is the **Rubio de Francia algorithm**. Property 3 is the aim: up to a factor, $\mathcal{R} h$ is a function that $S$ does not make larger. For $S = M$ it is the condition @eq:hwt-a1-maximal, so $\mathcal{R} h$ is an $A_1$ weight (@fig:hwt-algorithm).

::: proof
We have $\lVert S^k h \rVert_p \le B^k \lVert h \rVert_p$, so the norms of the terms add up to at most $\sum_k 2^{-k} \lVert h \rVert_p = 2 \lVert h \rVert_p$. By Minkowski's inequality and monotone convergence the series converges in $L^p(\mu)$ and almost everywhere. This gives 2, and 1 holds because all terms are $\ge 0$.

For 3 let $h_N$ be the sum of the terms with $k \le N$. As $S$ is subadditive,
$$ S(\mathcal{R} h) \le S(h_N) + S(\mathcal{R} h - h_N) \le \sum_{k=0}^N \frac{S^{k+1} h}{(2B)^k} + S(\mathcal{R} h - h_N) \le 2B \, \mathcal{R} h + S(\mathcal{R} h - h_N) . $$
The norm of the last term is at most $B \lVert \mathcal{R} h - h_N \rVert_p$, which tends to $0$. So a subsequence of these terms tends to $0$ almost everywhere.
:::

::: figure fig:hwt-algorithm {fig=n13-hwt-algorithm width=0.95}
Left: a function $h$ on $[0, 1]$ and the first five partial sums of $\mathcal{R} h$ for the maximal function of a table, with $B = 4$. Right: $\mathcal{R} h$ and the bound $M(\mathcal{R} h) \le 8 \, \mathcal{R} h$. The two curves $\mathcal{R} h$ and $\frac18 M(\mathcal{R} h)$ do not cross.
:::

## Jones's theorem

::: theorem thm:hwt-jones (Jones factorization) {lean="none: new; Mathlib has no classes of weights"}
Let $1 < p < \infty$ and let $w$ be a weight. Then $w \in A_p$ if and only if there are $A_1$ weights $w_1$ and $w_2$ with $w = w_1 w_2^{1 - p}$. For all $A_1$ weights $w_1$ and $w_2$
$$ [w_1 w_2^{1-p}]_{A_p} \le [w_1]_{A_1} \, [w_2]_{A_1}^{p-1} . $$ {#eq:hwt-jones}
:::

This is the **Jones factorization** of $w$. In the proof one function $g$ has to satisfy two conditions of the type $A_1$ at the same time. We put both conditions into one operator $S$ and apply the algorithm once.

::: proof
*Products.* Let $w = w_1 w_2^{1-p}$ and $v = w^{1 - p'} = w_1^{1 - p'} w_2$. On a cube $Q$ we have $\frac{1}{w_i} \le \frac{[w_i]_{A_1}}{(w_i)_Q}$ almost everywhere. So
$$ w_Q \le (w_1)_Q \Big( \frac{[w_2]_{A_1}}{(w_2)_Q} \Big)^{p-1} , \qquad v_Q \le \Big( \frac{[w_1]_{A_1}}{(w_1)_Q} \Big)^{p' - 1} (w_2)_Q . $$
In $w_Q (v_Q)^{p-1}$ all means cancel, and this is @eq:hwt-jones. In particular $w$ is locally integrable.

*Factors for $p \ge 2$.* Let $w \in A_p$ and $s = p - 1 \ge 1$. For $f \ge 0$ in $L^p(dx)$ let
$$ S_1 f = \Big( w^{-1/p} \, M(f^s w^{1/p}) \Big)^{1/s} , \qquad S_2 f = w^{1/p} \, M(f w^{-1/p}) . $$ {#eq:hwt-two-operators}
By @thm:hwt-muckenhoupt, $M$ is bounded on $L^p(w)$, and $\int (S_2 f)^p \, dx = \int M(f w^{-1/p})^p \, w \, dx \le C \int f^p \, dx$. Also $M$ is bounded on $L^{p'}(v)$, because $v \in A_{p'}$. As $\frac ps = p'$ and $w^{-p'/p} = v$, we get
$$ \int (S_1 f)^p \, dx = \int M(f^s w^{1/p})^{p'} \, v \, dx \le C \int f^{s p'} \, w^{p'/p} \, v \, dx = C \int f^p \, dx . $$
Both operators respect factors $c \ge 0$. $S_2$ is subadditive, because $M$ is. For $S_1$ let $u = w^{1/p}$. For each ball $B$ with the center $x$ the number $\big( \frac{1}{|B|} \int_B f^s u \, dy \big)^{1/s}$ is a norm of $f$ in the space $L^s$ of a measure. It is subadditive in $f$ by Minkowski's inequality, because $s \ge 1$. The supremum over $B$ is subadditive too, and so is $S_1 f = w^{-1/(ps)} M(f^s u)^{1/s}$.

So @lem:hwt-algorithm holds for $S = S_1 + S_2$ on $L^p(dx)$ with some bound $B$. Let $h(x) = e^{-|x|^2}$ and $g = \mathcal{R} h$. Then $0 < h \le g < \infty$ almost everywhere, and $Sg \le 2B g$. Hence $S_1 g \le 2B g$ and $S_2 g \le 2B g$, that is,
$$ M(g^{p-1} w^{1/p}) \le (2B)^{p-1} \, g^{p-1} w^{1/p} , \qquad M(g w^{-1/p}) \le 2B \, g w^{-1/p} . $$
Both right sides are finite almost everywhere, so the functions $w_1 = g^{p-1} w^{1/p}$ and $w_2 = g w^{-1/p}$ are locally integrable. By @eq:hwt-a1-maximal they are $A_1$ weights. The powers of $g$ cancel in $w_1 w_2^{1-p}$, and $\frac1p + \frac{p-1}{p} = 1$. So $w_1 w_2^{1-p} = w$.

*Factors for $p < 2$.* Then $p' > 2$, and $v \in A_{p'}$. By the last case $v = u_1 u_2^{1 - p'}$ with $A_1$ weights $u_1, u_2$. As $(1-p)(1-p') = 1$, we get $w = v^{1-p} = u_2 \, u_1^{1-p}$.
:::

The case $p < 2$ needs the dual weight, because for $s < 1$ the operator $S_1$ is not subadditive. For $p = 2$ the theorem says that $w \in A_2$ is a quotient $\frac{w_1}{w_2}$ of two $A_1$ weights.

::: example ex:hwt-factor-power (Factors of a power)
Let $w = |x|^a$ with $0 < a < n(p - 1)$. Then $w = 1 \cdot \big( |x|^{-a/(p-1)} \big)^{1-p}$, and $-\frac{a}{p-1} > -n$. So $w_1 = 1$ and $w_2 = |x|^{-a/(p-1)}$, once we know that $|x|^{-b} \in A_1$ for $0 \le b < n$. For $-n < a \le 0$ take $w_1 = |x|^a$ and $w_2 = 1$. This is the short proof in @exr:hwt-power that $|x|^a \in A_p$.
:::

## The logarithm of a weight

Products of weights become sums for the logarithms. The space for these logarithms is BMO.

::: proposition prop:hwt-log (Weights and BMO) {lean="none: Mathlib has neither BMO nor classes of weights"}
1. Let $w \in A_2$. Then $\log w \in \mathrm{BMO}(\mathbb{R}^n)$ with $\lVert \log w \rVert_{\mathrm{BMO}} \le \log (2 [w]_{A_2})$.
2. Let $b \in \mathrm{BMO}(\mathbb{R}^n)$ be real, and let $c > 0$ with $a = 2^n e \, c \, \lVert b \rVert_{\mathrm{BMO}} < 1$. Then $e^{cb} \in A_2$ with $[e^{cb}]_{A_2} \le \big( 1 + \frac{ea}{1 - a} \big)^2$.
:::

The first part is Jensen's inequality, and the second is the exponential integrability @eq:hbm-exponential. @exr:hwt-log has the proof. For $w \in A_p$ with any $p < \infty$ the logarithm is in BMO too. Indeed, if $p > 2$, then $v \in A_{p'} \subseteq A_2$ and $\log w = -(p - 1) \log v$.

The restriction on $c$ is necessary. For $b = \log |x|$ on the line $e^{cb} = |x|^c$ is in $A_2$ only for $|c| < 1$.

::: check chk:hwt-factors
1. What does @lem:hwt-algorithm give for $S = 0$, and for $Sh = h$ with $B = 1$?
2. Write $|x|^{1/2}$ on the line as a quotient of two $A_1$ weights.
3. Why is $h = 0$ not allowed in the proof of @thm:hwt-jones?
:::
