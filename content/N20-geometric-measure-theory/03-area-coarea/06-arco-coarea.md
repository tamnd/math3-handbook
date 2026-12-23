---
title: The coarea formula
---

Let $f$ map $\mathbb{R}^n$ to a space of smaller dimension $k$. The *slices* $f^{-1}(y)$ fill $\mathbb{R}^n$, and in general they have dimension $n - k$. For the projection $f(x) = (x_1, \dots, x_k)$ Fubini's theorem says that the volume of $A$ is the integral of the measures of its slices. If $f$ is any Lipschitz map, the slices are curved, and they lie close together where $f$ changes slowly. The Jacobian measures this density of the slices.

## Slices of a measurable set

::: lemma lem:arco-slices (Almost all slices are measurable)
Let $1 \le k \le n$, let $f \colon \mathbb{R}^n \to \mathbb{R}^k$ be Lipschitz, and let $A \subset \mathbb{R}^n$ be Lebesgue measurable.

1. If $|A| = 0$, then $\mathcal{H}^{n-k}(A \cap f^{-1}(y)) = 0$ for almost every $y \in \mathbb{R}^k$.
2. For almost every $y$ the set $A \cap f^{-1}(y)$ is $\mathcal{H}^{n-k}$-measurable.
3. The function $y \mapsto \mathcal{H}^{n-k}(A \cap f^{-1}(y))$ is Lebesgue measurable on $\mathbb{R}^k$.
:::

::: proof
Part 1 is @thm:arco-eilenberg with $s = n$, since $\mathcal{H}^n(A) = |A|$.

*Compact sets.* Let $A = K$ be compact. All slices are compact, which is part 2. For $\delta > 0$ let $h_\delta(y)$ be the infimum of $\omega_{n-k} 2^{-(n-k)} \sum_i (\operatorname{diam} W_i)^{n-k}$ over the countable covers of $K \cap f^{-1}(y)$ by nonempty *open* sets $W_i$ with diameters at most $\delta$. Each set $U$ lies in open sets whose diameter is as close to $\operatorname{diam} U$ as we like. So $\mathcal{H}^{n-k}_\delta \le h_\delta$ and $h_{2\delta} \le \mathcal{H}^{n-k}_\delta$ on the slices, and $h_\delta(y)$ increases to $\mathcal{H}^{n-k}(K \cap f^{-1}(y))$ for $\delta \to 0$.

The set $\{h_\delta < t\}$ is open. Indeed, let $h_\delta(y) < t$, and let $W$ be the union of the sets of a cover of $K \cap f^{-1}(y)$ whose sum is less than $t$. We claim $K \cap f^{-1}(y') \subset W$ for all $y'$ near $y$. If not, there are $y_j \to y$ and $x_j \in K \setminus W$ with $f(x_j) = y_j$. A limit point $x$ of the $x_j$ lies in the compact set $K \setminus W$, and $f(x) = y$, a contradiction. So $h_\delta$ is a Borel function, and so is the limit.

*Measurable sets.* Write $A = K_1 \cup K_2 \cup \dots \cup Z$ with compact sets $K_1 \subset K_2 \subset \dots$ and $|Z| = 0$. For almost every $y$ the slice of $Z$ has measure $0$ by part 1. For these $y$ the slice of $A$ is measurable, and its measure is the limit of the measures of the slices of $K_j$.
:::

## A formula for determinants

::: lemma lem:arco-split (Splitting off the kernel)
Let $1 \le k < n$, and let $L \colon \mathbb{R}^n \to \mathbb{R}^k$ and $P \colon \mathbb{R}^n \to \mathbb{R}^{n-k}$ be linear. Suppose that $M = (L, P) \colon \mathbb{R}^n \to \mathbb{R}^k \times \mathbb{R}^{n-k}$ is invertible. Let $G_0(w) = M^{-1}(0, w)$ for $w \in \mathbb{R}^{n-k}$. Then
$$ J_L = J_{G_0} \, |\det M| . $$ {#eq:arco-split}
:::

::: proof
Let $Q = (Q_1, Q_2)$ be an orthogonal matrix such that the $n - k$ columns of $Q_2$ are a basis of $\ker L$. Then $L Q_2 = 0$, and
$$ M Q = \begin{pmatrix} L Q_1 & 0 \\ P Q_1 & P Q_2 \end{pmatrix} , \qquad |\det M| = |\det L Q_1| \, |\det P Q_2| . $$
Since $L L^{\mathsf T} = (LQ)(LQ)^{\mathsf T} = (L Q_1)(L Q_1)^{\mathsf T}$, we have $J_L = |\det L Q_1|$. The vector $x = G_0(w)$ is the element of $\ker L$ with $Px = w$. So $G_0 = Q_2 (P Q_2)^{-1}$. The columns of $Q_2$ are orthonormal, hence $J_{G_0} = |\det P Q_2|^{-1}$.
:::

The proof shows what $J_L$ means for $m \ge N$. The matrix $L Q_1$ is the map $L$ on the orthogonal complement of its kernel, and $J_L$ is its volume factor.

## The theorem

::: theorem thm:arco-coarea (Coarea formula)
Let $1 \le k \le n$, let $f \colon \mathbb{R}^n \to \mathbb{R}^k$ be Lipschitz, and let $A \subset \mathbb{R}^n$ be Lebesgue measurable. Then
$$ \int_A Jf(x) \, dx = \int_{\mathbb{R}^k} \mathcal{H}^{n-k} \big( A \cap f^{-1}(y) \big) \, dy . $$ {#eq:arco-coarea}
:::

This is the **coarea formula**. For $k = n$ both sides are those of the area formula with $m = N = n$, since $\mathcal{H}^n$ is Lebesgue measure on $\mathbb{R}^n$. So we assume $k < n$.

::: proof
Call the right side $\mu(A)$. By @lem:arco-slices both sides are countably additive on disjoint measurable sets, and both are $0$ if $|A| = 0$. So we may assume that $f$ is differentiable at each point of $A$. We may also treat the sets $\{Jf > 0\}$ and $\{Jf = 0\}$ one after the other, and cut each into countably many pieces.

*Step 1: $Jf > 0$ on $A$.* For $x \in A$ the $k$ rows of $Df(x)$ are linearly independent. We can complete them to a basis with $n - k$ unit vectors. So there is a projection $P$ of $\mathbb{R}^n$ onto $n - k$ of its coordinates such that $(Df(x), P)$ is invertible. There are finitely many such $P$, and we can assume that one of them works for all $x \in A$. The map
$$ h \colon \mathbb{R}^n \to \mathbb{R}^k \times \mathbb{R}^{n-k} , \qquad h(x) = (f(x), Px) , $$ {#eq:arco-straighten}
is Lipschitz, and $Dh(x)$ is invertible for $x \in A$. By @lem:lipf-linearization we can cut $A$ further, so that $h$ is injective on $A$ and the inverse map $h(A) \to A$ is Lipschitz. By @thm:lipf-kirszbraun the inverse has a Lipschitz extension $G \colon \mathbb{R}^n \to \mathbb{R}^n$. Let $C = h(A)$, a measurable set.

The map $h$ straightens the slices (@fig:arco-coarea shows curved ones). A point $x \in A$ has $f(x) = y$ if and only if $h(x) = (y, w)$ for some $w$. With $C_y = \{ w : (y, w) \in C \}$ and $G_y(w) = G(y, w)$ this reads
$$ A \cap f^{-1}(y) = G_y(C_y) , \qquad G_y \text{ is injective on } C_y . $$
By Tonelli's theorem $C_y$ is measurable for almost every $y$ (@thm:fub-complete). The area formula for $G_y \colon \mathbb{R}^{n-k} \to \mathbb{R}^n$ gives
$$ \mathcal{H}^{n-k}(A \cap f^{-1}(y)) = \int_{C_y} JG_y(w) \, dw . $$ {#eq:arco-slice-area}

We compute $JG_y$. The Lipschitz maps $G \circ h$ and $x \mapsto x$ are equal on $A$, so they have the same derivative at almost every point of $A$ (@exr:lipf-level). The set of the $z \in C$ where $G$ is not differentiable has measure $0$, and so has its image under $G$. By the chain rule $DG(h(x)) \, Dh(x) = I$ for almost every $x \in A$. Since $h$ maps null sets to null sets, for almost every $z = (y, w) \in C$ and with $x = G(z)$
$$ DG(z) = Dh(x)^{-1} = (Df(x), P)^{-1} , \qquad JG_y(w) = \frac{Jf(x)}{Jh(x)} , $$
where the second formula is @lem:arco-split. By Tonelli's theorem this holds, for almost every $y$, at almost every $w \in C_y$. We integrate @eq:arco-slice-area over $y$ and then use @cor:arco-change for the injective map $h$ on $A$:
$$ \mu(A) = \int_C \frac{Jf(G(z))}{Jh(G(z))} \, dz = \int_A \frac{Jf(x)}{Jh(x)} \, Jh(x) \, dx = \int_A Jf \, dx . $$

*Step 2: $Jf = 0$ on $A$.* We must show $\mu(A) = 0$, and we can assume $|A| < \infty$. Let $L$ be a constant of $f$, let $B$ be the closed unit ball of $\mathbb{R}^k$, and $0 < \varepsilon \le 1$. We add $k$ new variables $w$ and put
$$ F \colon \mathbb{R}^n \times \mathbb{R}^k \to \mathbb{R}^k , \qquad F(x, w) = f(x) + \varepsilon w . $$ {#eq:arco-new-variables}
Then $DF \, DF^{\mathsf T} = Df \, Df^{\mathsf T} + \varepsilon^2 I$. The smallest eigenvalue is $\varepsilon^2$, and the others are at most $L^2 + 1$. So $0 < JF \le \varepsilon \, (L^2 + 1)^{(k-1)/2}$ on $A \times B$. Step 1 applies to $F$ on this set. With $S_y = (A \times B) \cap F^{-1}(y)$ and $c = (L^2 + 1)^{(k-1)/2}$
$$ \int_{\mathbb{R}^k} \mathcal{H}^n(S_y) \, dy = \int_{A \times B} JF \le \varepsilon \, c \, \omega_k \, |A| . $$ {#eq:arco-small-slices}
Now fix $y$ and use Eilenberg's inequality for $S_y$, the dimension $n$ and the projection $(x, w) \mapsto w$, which has the constant $1$. The slice of $S_y$ over $w \in B$ is $\{ x \in A : f(x) = y - \varepsilon w \} \times \{w\}$. With $\varphi(y) = \mathcal{H}^{n-k}(A \cap f^{-1}(y))$ and $C = \frac{\omega_{n-k} \omega_k}{\omega_n}$ we get
$$ \int_B \varphi(y - \varepsilon w) \, dw \le C \, \mathcal{H}^n(S_y) $$
for every $y$. The left side is an ordinary integral, because $\varphi$ is Lebesgue measurable. We integrate over $y$. For each $w$ the integral of $\varphi(y - \varepsilon w)$ over $y$ is $\mu(A)$. So Tonelli's theorem and @eq:arco-small-slices give $\omega_k \, \mu(A) \le C \, \varepsilon \, c \, \omega_k \, |A|$. For $\varepsilon \to 0$ we get $\mu(A) = 0$.
:::

::: figure fig:arco-coarea {fig=n20-arco-coarea width=0.95}
Level lines of $u(x, y) = (x^2 - 1)^2 + y^2$. (a) The levels $\frac14$, $1$ and $4$. (b) The strips between the levels $t$ and $t + \frac1{10}$ for the same $t$. The strip is wide where $|Du|$ is small and thin where $|Du|$ is large. Its width at a point is about $\frac{1}{10 |Du|}$, so the integral of $|Du|$ over the strip is about $\frac{1}{10}$ times the length of the line.
:::

## Change of variables

::: corollary cor:arco-coarea-change (Integration over slices)
Let $1 \le k \le n$, and let $f \colon \mathbb{R}^n \to \mathbb{R}^k$ be Lipschitz. Let $g \colon \mathbb{R}^n \to [0, \infty]$ be Lebesgue measurable. Then for almost every $y$ the restriction of $g$ to $f^{-1}(y)$ is $\mathcal{H}^{n-k}$-measurable, its integral is a measurable function of $y$, and
$$ \int_{\mathbb{R}^n} g \, Jf \, dx = \int_{\mathbb{R}^k} \Big( \int_{f^{-1}(y)} g \, d\mathcal{H}^{n-k} \Big) dy . $$ {#eq:arco-coarea-change}
If $g$ is real and integrable on $\mathbb{R}^n$, then for almost every $y$ the restriction of $g$ to $f^{-1}(y)$ is $\mathcal{H}^{n-k}$-integrable, and the formula holds.
:::

::: proof
Write $g = \sum_j c_j 1_{A_j}$ with $c_j > 0$ and measurable $A_j$. By @lem:arco-slices there is one null set such that for all other $y$ and all $j$ the slices of $A_j$ are measurable. Multiply @eq:arco-coarea for $A_j$ by $c_j$, add, and use monotone convergence. If $g$ is integrable, then so is $g \, Jf$, because $Jf$ is bounded by @eq:arco-jacobian-bound. Apply the first part to $g^+$ and $g^-$. Both inner integrals are finite for almost every $y$, and we can subtract.
:::

At the exceptional points $y$ nothing is said. The integral over the slice may not exist, and even for a continuous $g$ a slice can have infinite measure. The second part needs only that $g \, Jf$ is integrable, as the proof shows.

::: example ex:arco-line-distance (The distance from a line)
In $\mathbb{R}^3$ let $f(x) = \sqrt{x_1^2 + x_2^2}$, the distance from the $x_3$-axis. It has the constant $1$, and $|Df| = 1$ outside the axis. The level set $f^{-1}(r)$, $r > 0$, is a cylinder of radius $r$. For a function $g \ge 0$ the coarea formula gives
$$ \int_{\mathbb{R}^3} g \, dx = \int_0^\infty \Big( \int_{f = r} g \, d\mathcal{H}^2 \Big) dr . $$
For the part $\{ f \le a , \ 0 \le x_3 \le h \}$ the inner areas are $2 \pi r h$, and the volume is $\int_0^a 2\pi r h \, dr = \pi a^2 h$.
:::

::: check chk:arco-coarea
1. Which theorem do you get for $f(x) = (x_1, \dots, x_k)$?
2. For which $f \colon \mathbb{R}^n \to \mathbb{R}$ is the right side of @eq:arco-coarea equal to $0$ for every $A$?
3. Step 2 uses Eilenberg's inequality in $\mathbb{R}^{n+k}$. Would a constant ten times as large do?
:::
