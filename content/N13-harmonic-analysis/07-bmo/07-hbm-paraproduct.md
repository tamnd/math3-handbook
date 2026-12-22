---
title: The paraproduct
---

A function $b \in \mathrm{BMO}$ need not be bounded, so $f \mapsto b f$ need not map $L^2$ to $L^2$. We cut $b$ and $f$ into the Littlewood-Paley pieces of Chapter 5 and ask which part of the product is responsible. The answer is the part where the frequencies of $b$ are lower than those of $f$. All the rest has a bound with $\lVert b \rVert_{\mathrm{BMO}}$.

For $b \in \mathrm{BMO}(\mathbb{R}^n)$ we define $\Delta_j b = b * \psi_{2^{-j}}$ as in @eq:hlp-pieces. The integral converges by @eq:hbm-growth. As $\int \psi \, dx = 0$, the pieces of a constant are $0$, so $\Delta_j b$ depends only on the class of $b$. Let $Q$ be the cube with the center $x$ and the side $2^{-j}$. We have $|\psi_{2^{-j}}(w)| \le C 2^{jn}$ and $|\psi_{2^{-j}}(w)| \le C 2^{-j} |w|^{-n-1}$. The first bound on $Q$, and the second with @lem:hbm-tail outside $Q$, give
$$ |\Delta_j b(x)| = \Big| \int \psi_{2^{-j}}(x - y) \, (b(y) - b_Q) \, dy \Big| \le C \, \lVert b \rVert_{\mathrm{BMO}} . $$ {#eq:hbm-piece-bound}
So each piece is a bounded function. The next lemma says more. It is @thm:hbm-bmo-carleson for the scales $t = 2^{-j}$.

::: lemma lem:hbm-discrete-carleson (Pieces and Carleson measures) {lean="none: new; Mathlib has neither BMO nor Littlewood-Paley pieces"}
For $b \in \mathrm{BMO}(\mathbb{R}^n)$ let $\mu_b$ be the measure on the half-space that has the density $|\Delta_j b(x)|^2$ on each plane $t = 2^{-j}$, $j \in \mathbb{Z}$, and lives on these planes:
$$ \int F \, d\mu_b = \sum_{j \in \mathbb{Z}} \int_{\mathbb{R}^n} F(x, 2^{-j}) \, |\Delta_j b(x)|^2 \, dx \qquad (F \ge 0) . $$ {#eq:hbm-discrete-measure}
Then $\mu_b$ is a Carleson measure with the constant $C \lVert b \rVert_{\mathrm{BMO}}^2$, where $C$ depends only on $n$.
:::

::: proof
Let $B = B_r(x_0)$, and let $Q$, $f_1$ and $f_2$ be as in the proof of @thm:hbm-bmo-carleson. Then $\Delta_j b = \Delta_j f_1 + \Delta_j f_2$. By @eq:hlp-l2 and @cor:hbm-lp-norms the part of $f_1$ is at most
$$ \sum_j \lVert \Delta_j f_1 \rVert_2^2 \le \lVert f_1 \rVert_2^2 \le C |B| \, \lVert b \rVert_{\mathrm{BMO}}^2 . $$
For $x \in B$ and $z \notin Q$ we have $|x - z| \ge \frac12 |z - x_0|$. So the second bound of $\psi_{2^{-j}}$ and @lem:hbm-tail give $|\Delta_j f_2(x)| \le C 2^{-j} r^{-1} \lVert b \rVert_{\mathrm{BMO}}$. The tent over $B$ contains only points with $2^{-j} \le r$, and
$$ \sum_{2^{-j} \le r} \int_B |\Delta_j f_2|^2 \, dx \le C^2 |B| \, \lVert b \rVert_{\mathrm{BMO}}^2 \sum_{2^{-j} \le r} \frac{2^{-2j}}{r^2} \le \frac{4 C^2}{3} \, |B| \, \lVert b \rVert_{\mathrm{BMO}}^2 . $$
:::

::: definition def:hbm-paraproduct (Paraproduct) {lean="none: Mathlib has no paraproducts"}
Let $b \in \mathrm{BMO}(\mathbb{R}^n)$. The **paraproduct** with $b$ is the operator
$$ \Pi_b f = \sum_{j \in \mathbb{Z}} \Delta_j b \cdot \Delta_{<j-2} f \qquad (f \in L^2(\mathbb{R}^n)) . $$ {#eq:hbm-paraproduct}
:::

::: theorem thm:hbm-paraproduct (Bound of the paraproduct) {lean="none: new; Mathlib has no paraproducts"}
Let $b \in \mathrm{BMO}(\mathbb{R}^n)$ and $f \in L^2(\mathbb{R}^n)$. The sum in @eq:hbm-paraproduct converges in $L^2$, in every order. There is $C$ that depends only on $n$ with
$$ \lVert \Pi_b f \rVert_2 \le C \, \lVert b \rVert_{\mathrm{BMO}} \lVert f \rVert_2 . $$ {#eq:hbm-paraproduct-bound}
:::

The idea has two halves. The terms are almost orthogonal, because each one has its frequencies in one annulus. So the square of the norm is at most a constant times $\sum_j \int |\Delta_j b|^2 \, |\Delta_{<j-2} f|^2 \, dx$. This is an integral against the Carleson measure $\mu_b$.

::: proof
Let $h_j = \Delta_j b \cdot \Delta_{<j-2} f$. By @eq:hbm-piece-bound $h_j \in L^2$.

*Frequencies.* We show that $\hat h_j(\xi) = 0$ for almost every $\xi$ outside the annulus
$$ 2^{j-2} \le |\xi| \le 2^{j+2} . $$ {#eq:hbm-annulus}
Let first $b \in L^2$ and let $f$ be a Schwartz function. The transform of $\Delta_j b$ lives in $2^{j-1} \le |\xi| \le 2^{j+1}$ and that of $\Delta_{<j-2} f$ in $|\xi| \le 2^{j-2}$. By @prop:plch-product $\hat h_j$ is the convolution of the two. So it lives in $2^{j-1} - 2^{j-2} \le |\xi| \le 2^{j+1} + 2^{j-2}$, which is inside @eq:hbm-annulus.

Now let $b \in \mathrm{BMO}$, and let $b_R = b \, 1_{B_R(0)}$. This is in $L^2$ by @cor:hbm-lp-norms. By dominated convergence $\Delta_j b_R \to \Delta_j b$ at each point for $R \to \infty$. Also $|\Delta_j b_R(x)| \le \int |\psi_{2^{-j}}(x - y)| \, |b(y)| \, dy \le C_{j, b} \, (1 + |x|)^{n+1}$, because $(1 + |x - y|)^{-n-1} \le (1 + |x|)^{n+1} (1 + |y|)^{-n-1}$. The function $\Delta_{<j-2} f$ is a Schwartz function. So the products converge in $L^2$, and the claim holds for the limit. For $f \in L^2$ take Schwartz functions $f_i \to f$ in $L^2$ (@prop:ftr-schwartz-dense). As $\Delta_j b$ is bounded, the products converge in $L^2$ again.

*Almost orthogonal terms.* A point $\xi \ne 0$ lies in at most $5$ of the annuli @eq:hbm-annulus. For a finite set $J$ of indices Plancherel's theorem and the Cauchy-Schwarz inequality give
$$ \Big\lVert \sum_{j \in J} h_j \Big\rVert_2^2 = \int \Big| \sum_{j \in J} \hat h_j \Big|^2 d\xi \le 5 \sum_{j \in J} \lVert h_j \rVert_2^2 . $$ {#eq:hbm-almost-orthogonal}

*The Carleson measure.* Let $F(y, t) = \Delta_{<j-2} f(y)$ for $t = 2^{-j}$, and $F = 0$ for the other $t$. Then $\sum_j \lVert h_j \rVert_2^2 = \int |F|^2 \, d\mu_b$. We have $\Delta_{<j-2} f = f * \Phi_{8t}$ with $t = 2^{-j}$, and $|\Phi| \le c P_1$. So for $|y - x| < t$
$$ |F(y, t)| \le c \int P_{8t}(y - z) \, |f(z)| \, dz \le 2^{n+1} c \, Mf(x) , $$
by @eq:hmx-cone-maximal, because $|y - x| < 8t$. Hence $NF \le C Mf$. With @thm:hbm-carleson and @lem:hbm-discrete-carleson
$$ \sum_j \lVert h_j \rVert_2^2 \le C \, \lVert b \rVert_{\mathrm{BMO}}^2 \int (Mf)^2 \, dx \le C' \, \lVert b \rVert_{\mathrm{BMO}}^2 \lVert f \rVert_2^2 . $$
The series on the left converges. So by @eq:hbm-almost-orthogonal the partial sums of $\sum_j h_j$ are a Cauchy sequence in every order, and the limit satisfies @eq:hbm-paraproduct-bound.
:::

## A product in three parts

We multiply the two decompositions $b = \sum_j \Delta_j b$ and $f = \sum_k \Delta_k f$. The pairs $(j, k)$ with $k \le j - 3$ give $\Pi_b f$, those with $j \le k - 3$ give $\Pi_f b$, and the others are near the diagonal (@fig:hbm-paraproduct).

::: figure fig:hbm-paraproduct {fig=n13-hbm-paraproduct width=0.95}
Left: the pairs $(j, k)$ of the three parts. Light: $\Pi_b f$. Dark: $\Pi_f b$. Between them: the diagonal part $R(b, f)$. Right: the frequencies that two terms can have for $n = 2$ and $j = 0$. The annulus belongs to $\Delta_0 b \cdot \Delta_{<-2} f$ and stays away from $0$. The disc belongs to $\Delta_0 b \cdot \Delta_0 f$.
:::

::: proposition prop:hbm-product (Three parts of a product) {lean="none: new; Mathlib has no paraproducts"}
Let $R(b, f) = \sum_{|j - k| \le 2} \Delta_j b \cdot \Delta_k f$.

1. For $b \in \mathrm{BMO}(\mathbb{R}^n)$ and $f \in L^2(\mathbb{R}^n)$ the sum for $R(b, f)$ converges in $L^2$, and $\lVert R(b, f) \rVert_2 \le C \lVert b \rVert_{\mathrm{BMO}} \lVert f \rVert_2$ with $C$ that depends only on $n$.
2. If $b$ and $f$ are Schwartz functions, then
$$ b f = \Pi_b f + \Pi_f b + R(b, f) . $$ {#eq:hbm-three-parts}
:::

::: proof
*Part 1.* Fix $i$ with $|i| \le 2$, and let $J$ be a finite set of indices. The frequencies of $\Delta_j b \cdot \Delta_{j+i} f$ lie in $|\xi| \le 2^{j+1} + 2^{j+3} \le 2^{j+4}$, by the argument of the last proof. There the symbol of $\Delta_{<j+5}$ is $1$. So for $g \in L^2$ the integral of $\Delta_j b \cdot \Delta_{j+i} f \cdot g$ does not change if we replace $g$ by $\Delta_{<j+5} g$, and
$$ \Big| \int \sum_{j \in J} \Delta_j b \cdot \Delta_{j+i} f \cdot g \, dx \Big| \le \Big( \sum_{j \in J} \lVert \Delta_{j+i} f \rVert_2^2 \Big)^{1/2} \Big( \sum_j \lVert \Delta_j b \cdot \Delta_{<j+5} g \rVert_2^2 \Big)^{1/2} . $$
As before the last factor is at most $C \lVert b \rVert_{\mathrm{BMO}} \lVert g \rVert_2$. Only the constant in @eq:hmx-cone-maximal changes, because now $|y - x| < 2^{-j} = 16 \cdot 2^{-4-j}$. So the norm of the sum over $J$ is at most $C \lVert b \rVert_{\mathrm{BMO}} (\sum_{j \in J} \lVert \Delta_{j+i} f \rVert_2^2)^{1/2}$. By @eq:hlp-l2 this gives the convergence and the bound.

*Part 2.* By @prop:hlp-decomposition $\Delta_{<N} b \cdot \Delta_{<N} f \to b f$ in $L^2$ for $N \to \infty$, since $\Delta_{<N} b$ is bounded by $C \lVert b \rVert_\infty$ and converges to $b$ almost everywhere. Also $\Delta_{<-N} b \to 0$ uniformly, because $|\Delta_{<-N} b| \le \lVert \Phi_{2^{1+N}} \rVert_\infty \lVert b \rVert_1$. The same holds for $f$. So $b f$ is the limit in $L^2$ of
$$ \Delta_{<N} b \cdot \Delta_{<N} f - \Delta_{<-N} b \cdot \Delta_{<-N} f = \sum_{-N \le j, k < N} \Delta_j b \cdot \Delta_k f + S_N , $$
where $S_N = \Delta_{<-N} b \, (\Delta_{<N} f - \Delta_{<-N} f) + \Delta_{<-N} f \, (\Delta_{<N} b - \Delta_{<-N} b) \to 0$ in $L^2$.

In the square the pairs near the diagonal give $R(b, f)$ in the limit. The pairs with $k \le j - 3$ give $\sum_{j=3-N}^{N-1} \Delta_j b \, (\Delta_{<j-2} f - \Delta_{<-N} f)$. The terms with $\Delta_{<j-2} f$ tend to $\Pi_b f$. The rest is $(\Delta_{<N} b - \Delta_{<3-N} b) \, \Delta_{<-N} f$, and it tends to $0$ in $L^2$. By symmetry the pairs with $j \le k - 3$ give $\Pi_f b$.
:::

So for a bounded multiplication by $b$ on $L^2$ only the part $\Pi_f b = \sum_k \Delta_k f \cdot \Delta_{<k-2} b$ needs that $b$ is bounded. There $|\Delta_{<k-2} b| \le C \lVert b \rVert_\infty$, and @eq:hbm-almost-orthogonal gives the bound $C \lVert b \rVert_\infty \lVert f \rVert_2$.

For $f = 1$ we have $\Delta_{<j-2} f = 1$. So formally $\Pi_b 1 = \sum_j \Delta_j b$, which is $b$ up to a constant. This is why paraproducts appear in the proof of the T1 theorem of @rem:hcz-t1. From an operator $T$ one subtracts paraproducts with $T1$ and $T'1$, and the rest sends $1$ to $0$. In N37 paraproducts split the product of an unknown function and its derivative in nonlinear equations.

::: check chk:hbm-paraproduct
1. Which hypothesis on $\psi$ makes $\Delta_j b$ independent of the constant in $b$?
2. The terms of $R(b, f)$ are not almost orthogonal in the sense of @eq:hbm-almost-orthogonal. Why?
3. Let $n = 1$, $f \in L^2$ and $b = \operatorname{sgn}$. Is $\Pi_b f \in L^2$? Is $\Pi_f b \in L^2$?
:::
