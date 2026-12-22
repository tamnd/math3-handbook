---
title: Dyadic cubes
---

Two balls can overlap in many ways, and this is what makes the covering lemma of Vitali necessary. We now choose a family of cubes that never overlap in part. Then the largest cubes on which a mean is high are disjoint by themselves, and no covering lemma is needed.

Let $k$ be an integer. The cubes of generation $k$ are
$$ Q = 2^{-k}\big( j + [0, 1)^n \big) , \qquad j \in \mathbb{Z}^n . $$ {#eq:hmx-dyadic-cube}
A **dyadic cube** is a cube of some generation. Write $\mathcal{D}_k$ for the set of all cubes of generation $k$, and $\mathcal{D}$ for the set of all dyadic cubes. The cubes of $\mathcal{D}_k$ have the side $2^{-k}$, so a larger $k$ means smaller cubes.

::: proposition prop:hmx-dyadic-cubes (Dyadic cubes)
1. For each $k$ the cubes of $\mathcal{D}_k$ are disjoint, and their union is $\mathbb{R}^n$.
2. Each cube of $\mathcal{D}_k$ lies in exactly one cube of $\mathcal{D}_{k-1}$, its parent. A cube is the disjoint union of the $2^n$ cubes of which it is the parent, its children.
3. Two dyadic cubes are disjoint, or one of them lies in the other.
4. Let $\mathcal{F} \subseteq \mathcal{D}$ be a family whose cubes have bounded sides. Each cube of $\mathcal{F}$ lies in a maximal cube of $\mathcal{F}$, that is, in one that lies in no other cube of $\mathcal{F}$. The maximal cubes are disjoint, and their union is the union of $\mathcal{F}$.
:::

::: proof
The point $x$ lies in $2^{-k}(j + [0, 1)^n)$ exactly if $j_i$ is the integer part of $2^k x_i$ for each $i$. This is part 1. The interval $2^{-k}[j_i, j_i + 1)$ lies in $2^{-k+1}[l_i, l_i + 1)$, where $l_i$ is the integer part of $j_i / 2$, and it is one of the two halves of that interval. This gives part 2.

For part 3, let $Q \in \mathcal{D}_k$ and $Q' \in \mathcal{D}_l$ with $l \le k$. By part 2, $Q$ lies in one cube $Q'' \in \mathcal{D}_l$. By part 1, $Q'' = Q'$ or $Q'' \cap Q' = \emptyset$. For part 4, only finitely many dyadic cubes hold a given $Q \in \mathcal{F}$ and have a side below the bound. The largest of them that is in $\mathcal{F}$ is maximal. Two maximal cubes are disjoint by part 3.
:::

## The maximal function

Let $\mu$ be a [[radon-measure|Radon measure]] on $\mathbb{R}^n$. A dyadic cube has compact closure, so its measure is finite. We write $f \in L^1_{\mathrm{loc}}(\mu)$ if $f$ is a Borel function that is integrable for $\mu$ over each bounded set.

::: definition def:hmx-dyadic-maximal (Dyadic maximal function)
Let $f \in L^1_{\mathrm{loc}}(\mu)$. The **dyadic maximal function** of $f$ for the measure $\mu$ is
$$ M_d^\mu f(x) = \sup_{Q \ni x} \frac{1}{\mu(Q)} \int_Q |f| \, d\mu , $$ {#eq:hmx-dyadic-maximal}
where $Q$ runs through the dyadic cubes with $x \in Q$ and $\mu(Q) > 0$. For Lebesgue measure we write $M_d f$. If there is no such cube, the value is $0$.
:::

For $f = 1_{[0, 1)}$ on the line, let $2^{k-1} \le x < 2^k$ with $k \ge 1$. The smallest dyadic interval that holds $x$ and meets the block is $[0, 2^k)$. So $M_d f(x) = 2^{-k}$ there, a number between $\frac{1}{2x}$ and $\frac1x$. For $x < 0$ no dyadic interval holds $x$ and meets the block, so $M_d f(x) = 0$, while $Mf(x) = \frac{1}{2(1 - x)}$.

::: pitfall
There is no constant $C$ with $Mf \le C M_d f$ at each point, as the block shows at each $x < 0$. The two functions can be compared only by the sizes of the sets where they are large. Section 1.4 does this.
:::

## The weak bound and the $L^p$ bound

Fix a height $\alpha$, and look at the dyadic cubes on which the mean of $|f|$ is above $\alpha$. The largest of them are disjoint, and they fill the set where $M_d^\mu f > \alpha$. On each of them the measure is less than the integral divided by $\alpha$. So the sum over the cubes gives the bound, with no loss.

To pass from the sets to the integral of a power we use the layer-cake formula. Let $\mu$ be σ-finite, $g \ge 0$ measurable and $0 < p < \infty$. In $\int g^p \, d\mu = \int_0^\infty \mu\{g^p > t\} \, dt$ (@prop:fub-layer-cake) put $t = \alpha^p$. This gives
$$ \int g^p \, d\mu = p \int_0^\infty \alpha^{p-1} \mu\{g > \alpha\} \, d\alpha . $$ {#eq:hmx-layer-cake}

::: theorem thm:hmx-dyadic (Dyadic maximal theorem)
Let $\mu$ be a Radon measure on $\mathbb{R}^n$.

1. For $f \in L^1_{\mathrm{loc}}(\mu)$ and $\alpha > 0$,
$$ \mu\{M_d^\mu f > \alpha\} \le \frac1\alpha \int_{\{M_d^\mu f > \alpha\}} |f| \, d\mu . $$ {#eq:hmx-dyadic-weak}
In particular $\mu\{M_d^\mu f > \alpha\} \le \frac1\alpha \lVert f \rVert_{L^1(\mu)}$.
2. For $1 < p \le \infty$ and $f \in L^p(\mu)$,
$$ \lVert M_d^\mu f \rVert_{L^p(\mu)} \le p' \, \lVert f \rVert_{L^p(\mu)} , \qquad p' = \frac{p}{p - 1} . $$ {#eq:hmx-dyadic-lp}
:::

::: proof
*Part 1.* There may be no largest cube, so we first bound the sides. For $N \ge 1$ let $\mathcal{F}_N$ be the family of the dyadic cubes $Q$ of side at most $2^N$ with $\mu(Q) > 0$ and $\int_Q |f| \, d\mu > \alpha \mu(Q)$, and let $E_N$ be its union. The maximal cubes $Q_1, Q_2, \dots$ of $\mathcal{F}_N$ are disjoint with union $E_N$, by @prop:hmx-dyadic-cubes. So
$$ \mu(E_N) = \sum_j \mu(Q_j) \le \frac1\alpha \sum_j \int_{Q_j} |f| \, d\mu = \frac1\alpha \int_{E_N} |f| \, d\mu . $$
The sets $E_N$ grow with $N$, and their union is $\{M_d^\mu f > \alpha\}$. This set is a countable union of cubes, so $M_d^\mu f$ is a Borel function. Now let $N \to \infty$. Both sides converge by monotone convergence.

*Part 2.* For $p = \infty$ each mean of $|f|$ is at most $\lVert f \rVert_\infty$, and $p' = 1$. Let $1 < p < \infty$ and write $g = M_d^\mu f$. Suppose first that $f \in L^1(\mu) \cap L^p(\mu)$. For $A > 0$ let $g_A = \min(g, A)$. Then $\{g_A > \alpha\}$ is $\{g > \alpha\}$ for $\alpha < A$, and it is empty for $\alpha \ge A$. By @eq:hmx-layer-cake, part 1 and Tonelli's theorem,
$$ \begin{aligned} \int g_A^p \, d\mu &= p \int_0^A \alpha^{p-1} \mu\{g > \alpha\} \, d\alpha \le p \int_0^A \alpha^{p-2} \int_{\{g > \alpha\}} |f| \, d\mu \, d\alpha \\ &= p \int |f| \int_0^{g_A} \alpha^{p-2} \, d\alpha \, d\mu = p' \int |f| \, g_A^{p-1} \, d\mu . \end{aligned} $$
By Hölder's inequality the last integral is at most $\lVert f \rVert_p \lVert g_A \rVert_p^{p-1}$. We want to divide by $\lVert g_A \rVert_p^{p-1}$, and so we need that this number is finite. It is, because the weak bound gives $\int g_A^p \, d\mu \le p \int_0^A \alpha^{p-2} \lVert f \rVert_1 \, d\alpha < \infty$. Hence $\lVert g_A \rVert_p \le p' \lVert f \rVert_p$, and $A \to \infty$ gives the claim by monotone convergence.

For a general $f \in L^p(\mu)$ let $f_i = |f| \, 1_{B_i(0)}$. Since $\mu(B_i(0)) < \infty$, Hölder's inequality shows that $f_i \in L^1(\mu)$. The $f_i$ grow to $|f|$. So their means over each cube grow to the mean of $|f|$, and $M_d^\mu f_i$ grows to $M_d^\mu f$. Monotone convergence carries the bound over.
:::

The constant $1$ in part 1 is best possible, since for $f = 1_{[0, 1)}$ and $\alpha < 1$ close to $1$ both sides are close to $1$. The constant $p'$ grows like $\frac{1}{p - 1}$ for $p \to 1$, and @exr:hmx-dyadic-constant shows that this growth cannot be avoided.

## The stopping cubes

The maximal cubes of the proof have one more property for Lebesgue measure. Let $f \in L^1(\mathbb{R}^n)$. The mean of $|f|$ over a cube $Q$ is at most $\lVert f \rVert_1 / |Q|$, so the cubes with a mean above $\alpha$ have bounded sides, and the maximal ones exist without the bound $2^N$. We call them the stopping cubes of $f$ at the height $\alpha$: we go down from large cubes to their children, and stop when the mean gets above $\alpha$ for the first time. The parent $Q'$ of a stopping cube $Q$ has a mean of at most $\alpha$, and $|Q'| = 2^n |Q|$. So
$$ \alpha < \frac{1}{|Q|} \int_Q |f| \, dx \le 2^n \alpha . $$ {#eq:hmx-stopping}
Outside the stopping cubes each dyadic cube has a mean of at most $\alpha$. The cubes that hold $x$ shrink nicely to $x$ (@prop:ldiff-nicely), so there
$$ |f(x)| \le \alpha \qquad \text{for almost every } x \text{ outside the stopping cubes.} $$ {#eq:hmx-stopping-outside}
@fig:hmx-dyadic shows the stopping cubes of one function at two heights. The cubes of the larger height lie in those of the smaller height.

::: figure fig:hmx-dyadic {fig=n13-hmx-dyadic width=0.95}
The stopping cubes of a function on $[0, 1)^2$ that is $CAPTION
:::

Chapter 4 cuts a function along these cubes into a good part and a bad part, and proves with this cut the theorem of Calderón and Zygmund.

::: check chk:hmx-dyadic
1. Which dyadic intervals hold the point $\frac13$ and have a side of at least $\frac14$ and at most $2$?
2. Let $\mu$ be the sum of the masses $1$ at $0$ and $3$ at $\frac12$ on the line, and $f = 1_{\{0\}}$. Find $M_d^\mu f(0)$ and $M_d^\mu f(\frac12)$.
3. Where does the proof of part 2 of @thm:hmx-dyadic use $p > 1$?
:::
