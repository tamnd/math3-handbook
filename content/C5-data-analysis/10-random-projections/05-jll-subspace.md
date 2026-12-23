---
title: Subspace embeddings
---

The lemma keeps finitely many distances, but the residuals $Xb - y$ of least squares fill a subspace. In this section and the next, $n$ is the number of rows of a tall matrix, $V$ is a subspace of $\mathbb{R}^n$ of dimension $d$, and a random matrix $S$ is $m \times n$.

## The definition

::: definition def:jll-subspace-embedding (Subspace embedding)
Let $V$ be a subspace of $\mathbb{R}^n$ and $0 < \varepsilon < 1$. An $m \times n$ matrix $S$ is an $\varepsilon$-**subspace embedding** for $V$ when
$$ (1 - \varepsilon) \lVert v \rVert^2 \le \lVert S v \rVert^2 \le (1 + \varepsilon) \lVert v \rVert^2 \quad \text{for every } v \in V . $$ {#eq:jll-embedding}
:::

::: lean def:jll-subspace-embedding
:::

Let the columns of an $n \times d$ matrix $U$ be an orthonormal basis of $V$. Each $v \in V$ is $Uc$ with $\lVert v \rVert = \lVert c \rVert$, so @eq:jll-embedding bounds the Rayleigh quotients of $U^{\mathsf T} S^{\mathsf T} S U$. By @thm:rayleigh, it holds exactly when the singular values of $SU$ lie in $[\sqrt{1 - \varepsilon}, \sqrt{1 + \varepsilon}]$, or when
$$ \lVert U^{\mathsf T} S^{\mathsf T} S U - I \rVert \le \varepsilon . $$ {#eq:jll-embedding-norm}

The lemma does not apply directly, since $V$ has infinitely many vectors. By linearity it is enough to keep the unit vectors of $V$, which form a sphere, and a finite set approximates the sphere.

## Nets of the sphere

Let $S^{d-1}$ be the unit sphere of $\mathbb{R}^d$. For $\rho > 0$, a set $T \subseteq S^{d-1}$ is a $\rho$-net when each $y \in S^{d-1}$ lies at a distance less than $\rho$ from some $t \in T$ (@def:cpt-epsilon-net).

::: theorem thm:jll-net (Nets of the sphere)
Let $d \ge 1$ and $\rho > 0$. The sphere $S^{d-1}$ has a $\rho$-net $T \subseteq S^{d-1}$ with at most $(1 + 2/\rho)^d$ points.
:::

::: proof
Call $T \subseteq S^{d-1}$ separated when $\lVert t - t' \rVert \ge \rho$ for all distinct $t, t' \in T$. Then the open balls $B(t, \rho/2)$ with $t \in T$ are disjoint, by the triangle inequality, and they lie in $B(0, 1 + \rho/2)$. A ball of radius $r$ has the volume $c_d r^d$, and
$$ \lvert T \rvert \, c_d \Big( \frac{\rho}{2} \Big)^d \le c_d \Big( 1 + \frac{\rho}{2} \Big)^d , \qquad \text{so} \qquad \lvert T \rvert \le \Big( 1 + \frac{2}{\rho} \Big)^d . $$
Add points of the sphere one at a time while the set stays separated. By the bound this stops, with a separated set $T$ to which no point can be added. Then each $y \in S^{d-1}$ has $\lVert y - t \rVert < \rho$ for some $t \in T$, so $T$ is a $\rho$-net.
:::

::: lean thm:jll-net
:::

@fig:jll-net shows a net of the circle.

::: figure fig:jll-net {fig=c5-jll-net width=0.9}
A net of the unit circle $S^1$ for $\rho = 0.5$: twelve equally spaced points, the most for which neighbours stay at least 0.5 apart. Left: the discs of radius 0.5 around the points cover the circle. Right: the discs of radius 0.25 do not overlap and lie in the disc of radius 1.25 (dashed), as in the proof of @thm:jll-net.
:::

For $d = 2$ and $\rho = \frac12$ the theorem allows $5^2 = 25$ points, and the net of @fig:jll-net has 12. The volume argument wastes area, but the next proof needs only the form $C^d$.

A net controls the norm of a symmetric matrix.

::: lemma lem:jll-net-norm (The norm on a net)
Let $A$ be a symmetric $d \times d$ matrix, and let $T$ be a $\frac14$-net of $S^{d-1}$. Then
$$ \lVert A \rVert \le 2 \max_{t \in T} \lvert t^{\mathsf T} A t \rvert . $$
:::

::: proof
By @thm:rayleigh, $\lVert A \rVert = \lvert y^{\mathsf T} A y \rvert$ for some unit vector $y$. Take $t \in T$ with $\lVert y - t \rVert < \frac14$. Then
$$ y^{\mathsf T} A y - t^{\mathsf T} A t = (y - t)^{\mathsf T} A y + t^{\mathsf T} A (y - t) , $$
and each term has the absolute value at most $\lVert y - t \rVert \, \lVert A \rVert \le \frac14 \lVert A \rVert$. So $\lVert A \rVert = \lvert y^{\mathsf T} A y \rvert \le \lvert t^{\mathsf T} A t \rvert + \frac12 \lVert A \rVert$, which gives the bound.
:::

::: lean lem:jll-net-norm
:::

## Random matrices embed subspaces

::: theorem thm:jll-subspace (Gaussian subspace embeddings) {lean="none: the proof applies the chi-squared tail bound thm:jll-chi-squared at each point of a net, and Mathlib has no chi-squared law"}
Let $V$ be a subspace of $\mathbb{R}^n$ of dimension $d$, let $0 < \varepsilon < 1$ and $0 < \delta < 1$, and let
$$ m \ge \frac{24}{\varepsilon^2} \Big( d \ln 9 + \ln \frac{2}{\delta} \Big) . $$ {#eq:jll-subspace-rows}
Let $G$ be an $m \times n$ matrix of independent standard normal entries, and let $S = G/\sqrt{m}$. Then with probability at least $1 - \delta$, $S$ is an $\varepsilon$-subspace embedding for $V$.
:::

::: proof
Let $U$ be as above and $A = U^{\mathsf T} S^{\mathsf T} S U - I$, a symmetric $d \times d$ matrix. By @eq:jll-embedding-norm we must show $\lVert A \rVert \le \varepsilon$. Take a $\frac14$-net $T$ of $S^{d-1}$ with at most $9^d$ points (@thm:jll-net with $\rho = \frac14$).

For $t \in T$ the vector $Ut$ is a unit vector of $\mathbb{R}^n$, and $t^{\mathsf T} A t = \lVert S U t \rVert^2 - 1 = Q/m - 1$, where $Q = \lVert G U t \rVert^2 \sim \chi^2(m)$ by @eq:jll-chi. Apply @thm:jll-chi-squared with $\varepsilon/2$ in place of $\varepsilon$. Since $\varepsilon < 1$,
$$ \frac{(\varepsilon/2)^2}{2} - \frac{(\varepsilon/2)^3}{3} = \frac{\varepsilon^2}{8} - \frac{\varepsilon^3}{24} \ge \frac{\varepsilon^2}{8} - \frac{\varepsilon^2}{24} = \frac{\varepsilon^2}{12} , $$
so $P(\lvert t^{\mathsf T} A t \rvert \ge \varepsilon/2) \le 2 e^{-m \varepsilon^2 / 24}$. By the union bound over $T$,
$$ P\Big( \max_{t \in T} \lvert t^{\mathsf T} A t \rvert \ge \frac{\varepsilon}{2} \Big) \le 2 \cdot 9^d e^{-m \varepsilon^2/24} \le \delta , $$
where the last step is @eq:jll-subspace-rows. Outside this event, @lem:jll-net-norm gives $\lVert A \rVert < 2 \cdot \varepsilon/2 = \varepsilon$.
:::

This is the proof of the lemma with the $9^d$ points of a net in place of the $n$ data points. So $m$ grows as $d / \varepsilon^2$, and it does not depend on $n$. The proof uses the tail bound @eq:jll-one-vector only, so sign matrices embed subspaces with the same number of rows.

## The wines

The data of P. Cortez and others hold 1599 red wines from Portugal, with 11 measurements of each wine and its quality, a score from 0 to 10 [@cortez2009]. The matrix $[\mathbf{1} \ X \ y]$ has 13 columns of full rank, so its column space $V$ has the dimension $d = 13$.

For $\varepsilon = 0.5$ and $\delta = 0.1$, @eq:jll-subspace-rows asks for $m = 3030$ rows, more than the 1599 rows of the data. @fig:jll-subspace shows what a Gaussian matrix does.

::: figure fig:jll-subspace {fig=c5-jll-subspace width=1}
The 13 singular values of $SU$ against $m$ for the wines, where $S$ is the first $m$ rows of one Gaussian matrix (seed 17), divided by $\sqrt{m}$. The thick lines are the largest and the least singular value, and the dashed curves are $1 \pm \sqrt{13/m}$ from the theorem of Gordon. The largest comes close to the upper curve at $m = 20$ and $m = 120$, and the least falls below the lower curve at $m = 780$. The theorem is about means.
:::

At $m = 200$ the singular values lie between 0.784 and 1.216, so $\varepsilon = 0.479$, the larger of $1 - 0.784^2$ and $1.216^2 - 1$. At $m = 800$ they lie between 0.873 and 1.087, and $\varepsilon = 0.238$.

The $m \times d$ matrix $GU$ has independent standard normal entries. For $m \ge d$, the theorem of Gordon says that its expected least singular value is at least $\sqrt{m} - \sqrt{d}$ and its expected largest at most $\sqrt{m} + \sqrt{d}$ [@vershynin2018]. So $m$ near $4d/\varepsilon^2$ is enough on average, and the constants 24 and $\ln 9$ are the price of the net and the union bound.

::: check chk:jll-subspace
1. Why is it enough to check @eq:jll-embedding for the unit vectors of $V$?
2. What is a $\rho$-net of $S^0 = \{-1, 1\}$, and what bound does @thm:jll-net give for $d = 1$?
3. Let $U$ have orthonormal columns and let $G$ have independent standard normal entries. Why are the entries of $GU$ independent and standard normal?
:::
