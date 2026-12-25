---
title: Siegel sets
---

For $n = 2$ we know a set that meets almost each orbit once, up to the sign. For larger $n$ such a set is complicated. For a finite volume we need less: a set of finite measure that meets each orbit at least once. By @lem:mahl-count this is enough.

::: definition def:mahl-siegel-set (Siegel set)
The [[siegel-set|**Siegel set**]] of $SL(n, \mathbb{R})$ is the set $\mathfrak{S}$ of the products $g = kan$ with $k \in K$, $a \in A$, $n \in N$ and
$$ \frac{a_i}{a_{i + 1}} \le \frac{2}{\sqrt3} \quad (1 \le i < n) , \qquad |n_{ij}| \le \frac12 \quad (i < j) . $$ {#eq:mahl-siegel-set}
:::

::: lean def:mahl-siegel-set
:::

The conditions are independent of each other. This makes $\mathfrak{S}$ easy to integrate over. In terms of the basis $v_1, \dots, v_n$ in the columns of $g$, the number $a_i$ is the distance from $v_i$ to the span of $v_1, \dots, v_{i - 1}$. The first condition says that these distances do not decrease too fast.

::: theorem thm:mahl-siegel (Reduction of bases) {lean="none: Siegel sets are not in Mathlib"}
$SL(n, \mathbb{R}) = \mathfrak{S} \cdot SL(n, \mathbb{Z})$. In other words, each lattice of covolume $1$ in $\mathbb{R}^n$ has a positively oriented basis with @eq:mahl-siegel-set.
:::

::: proof
Let $\Lambda$ be a lattice of any covolume in a Euclidean space $E$ of dimension $n$. We show by induction on $n$ that $\Lambda$ has a basis with @eq:mahl-siegel-set, whose first vector is a shortest nonzero vector. Here $a_i$, $n_{ij}$ are the numbers in @eq:mahl-gram. For $n = 1$ there is nothing to show.

Let $n \ge 2$, and let $v_1$ be a shortest nonzero vector, with $a_1 = |v_1|$. Let $p$ be the orthogonal projection of $E$ to $E' = v_1^\perp$. Let $w \in \Lambda$ with $p(w) \ne 0$. We add a multiple of $v_1$ to $w$ such that $w = xv_1 + p(w)$ with $|x| \le \frac12$. As $|w| \ge |v_1|$,
$$ |p(w)|^2 = |w|^2 - x^2|v_1|^2 \ge \tfrac34|v_1|^2 . $$ {#eq:mahl-projection}
So the nonzero elements of $\Lambda' = p(\Lambda)$ have length at least $\frac{\sqrt3}{2}a_1$. Hence $\Lambda'$ is discrete, and it spans $E'$, so it is a lattice in $E'$ by @lem:gexp-discrete. By induction it has a basis $v_2', \dots, v_n'$ with @eq:mahl-siegel-set, and $a_2 = |v_2'| \ge \frac{\sqrt3}{2}a_1$.

Choose $v_j \in \Lambda$ with $p(v_j) = v_j'$ for $j \ge 2$. The elements of $\Lambda$ in the kernel of $p$ are the multiples of $v_1$, because $v_1$ is a shortest vector. So $v_1, \dots, v_n$ is a basis of $\Lambda$. We can still add multiples of $v_1$ to $v_j$, and we do this such that $|n_{1j}| \le \frac12$. The other numbers $a_i$, $n_{ij}$ with $i \ge 2$ are those of the basis $v_2', \dots, v_n'$. This ends the induction.

If the basis has the wrong orientation, replace $v_n$ by $-v_n$. Then only $k_n$ and the signs of the $n_{in}$ change. For covolume $1$ the matrix $g$ with these columns is in $SL(n, \mathbb{R})$ and in $\mathfrak{S}$.
:::

::: corollary cor:mahl-hermite (Hermite's bound) {lean="none: the proof needs the reduction to a Siegel set, which this library has not stated yet"}
Each lattice of covolume $1$ in $\mathbb{R}^n$ has a nonzero vector of length at most $(4/3)^{(n - 1)/4}$.
:::

::: proof
Take the basis of the last proof. From $a_i \ge (\frac{\sqrt3}{2})^{i - 1}a_1$ and $\prod a_i = 1$ we get $1 \ge a_1^n(\frac{\sqrt3}{2})^{n(n - 1)/2}$. So $a_1 \le (\frac{2}{\sqrt3})^{(n - 1)/2}$.
:::

Hermite used this bound for quadratic forms [@hermite1851], in the language of Section 12.7. Better bounds are known for each $n \ge 3$, but this one is enough here.

::: theorem thm:mahl-finite-volume ($SL(n, \mathbb{Z})$ is a lattice) {lean="none: not in Mathlib"}
For $n \ge 2$ the group $SL(n, \mathbb{Z})$ is a lattice in $SL(n, \mathbb{R})$. With the measure @eq:mahl-kan, where $K$ has mass $1$ and $da = \prod dt_i/t_i$, its covolume is at most
$$ \mu_G(\mathfrak{S}) = \prod_{i = 1}^{n - 1} \frac{1}{i(n - i)} \Big( \frac{2}{\sqrt3} \Big)^{i(n - i)} . $$ {#eq:mahl-siegel-volume}
:::

::: proof
In the coordinates of @lem:mahl-kan the integral over $\mathfrak{S}$ is a product. The integral over $K$ is $1$, and each $n_{ij}$ gives $1$. The number $t_i$ gives $\int_0^{2/\sqrt3} t^{i(n - i)} \, dt/t$, which is finite because $i(n - i) > 0$. By @thm:mahl-siegel the set $\mathfrak{S}$ meets each coset. So @lem:mahl-count gives $\operatorname{covol}(\Gamma) \le \mu_G(\mathfrak{S}) < \infty$.
:::

The exponents $i(n - i)$ come from $\rho(a)$. Since $t_1 \cdots t_{n - 1} = a_1/a_n$, a small $a_1$ next to a large $a_n$ makes at least one $t_i$ small, and there the Haar measure of $SL(n, \mathbb{R})$ has little mass. This is the reason why the volume is finite although $X_n$ is not compact.

::: example ex:mahl-siegel-overlap (The overlap for $n = 2$)
For $n = 2$ the conditions say that $|x| \le \frac12$ and $y \ge \frac{\sqrt3}{2}$. This strip contains $\mathcal{F}$ (@fig:mahl-siegel), and its area is $\frac{2}{\sqrt3} \approx 1.1547$. The area of $\mathcal{F}$ is $\frac\pi3 \approx 1.0472$. The points of the strip with $|\tau| < 1$ have a second copy in $\mathcal{F}$, by $\tau \mapsto -1/\tau$. So the strip counts a part $(1.1547 - 1.0472)/1.0472 \approx 10.3\%$ of all lattices twice.

For $n = 3$ the bound @eq:mahl-siegel-volume is $(\frac12 \cdot \frac43)^2 = \frac49$.
:::

::: figure fig:mahl-siegel {fig=g12-mahl-siegel width=0.8}
Left: the Siegel set for $n = 2$ is a strip with $\mathcal{F}$ inside. The light parts below the arc are counted twice. Right: the images of these parts under $\tau \mapsto -1/\tau$ lie in $\mathcal{F}$.
:::

::: check chk:mahl-siegel
1. Show that the basis $(1, 0)$, $(\frac12, \frac{\sqrt3}{2})$ satisfies the Siegel conditions, and that equality holds twice.
2. Why does the proof take a shortest vector for $v_1$? What does it use?
3. Compute the bound @eq:mahl-siegel-volume for $n = 4$.
:::
