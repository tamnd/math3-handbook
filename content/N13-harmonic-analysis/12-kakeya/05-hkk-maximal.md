---
title: The Kakeya maximal function
---

## Tubes of one shape

A single $\delta > 0$ makes the question quantitative. For $e \in S^{n-1}$, $a \in \mathbb{R}^n$ and $0 < \delta < 1$ let
$$ T_\delta^e(a) = \big\{ a + te + v : |t| \le \tfrac12 , \ v \perp e , \ |v| \le \tfrac\delta2 \big\} . $$ {#eq:hkk-tube}
This is the tube with the center $a$, the direction $e$, the length $1$ and the width $\delta$. In the plane it is a rectangle of area $\delta$. In $\mathbb{R}^n$ its measure is $c_n \delta^{n-1}$. The tubes for $e$ and $-e$ are the same.

::: definition def:hkk-maximal (Kakeya maximal function) {lean="none: Mathlib has no maximal function over tubes"}
For $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$ the **Kakeya maximal function** is the function on the sphere
$$ K_\delta f(e) = \sup_{a \in \mathbb{R}^n} \frac{1}{|T_\delta^e(a)|} \int_{T_\delta^e(a)} |f(x)| \, dx \qquad (e \in S^{n-1}) . $$ {#eq:hkk-maximal}
:::

For fixed $a$ the mean is a continuous function of $e$. So $\{K_\delta f > \beta\}$ is open for each $\beta$, and $K_\delta f$ is a Borel function. If $E$ contains a unit segment in every direction and $E_\delta$ is its closed $\frac\delta2$-neighborhood, then $K_\delta 1_{E_\delta} = 1$ everywhere. So a bound for $K_\delta$ gives a lower bound for $|E_\delta|$.

@exr:hkk-kakeya-l1 has the two easy bounds: $K_\delta$ is bounded on $L^\infty$ with norm $1$, and on $L^1$ only with a constant $C\delta^{-(n-1)}$.

::: example ex:hkk-disc (A small disc)
Let $n = 2$ and let $f$ be the indicator function of the disc of radius $\frac\delta2$ around $0$. For each $e$ the tube $T_\delta^e(0)$ contains the disc, so $K_\delta f(e) = \frac\pi4 \delta$. As $\lVert f \rVert_p = (\frac\pi4 \delta^2)^{1/p}$, the quotient $\lVert K_\delta f \rVert_{L^p(S^1)} / \lVert f \rVert_p$ has the order $\delta^{1 - 2/p}$. For $p < 2$ this is a power of $\frac1\delta$. For $p = 2$ it is a constant.
:::

So $p = 2$ is the first exponent in the plane for which we can hope for a better bound than a power. There the bound is a power of a logarithm.

::: theorem thm:hkk-cordoba (Córdoba) {lean="none: new; Mathlib has no maximal function over tubes"}
There is a constant $C$ with
$$ \lVert K_\delta f \rVert_{L^2(S^1)} \le C \Big( \log \frac1\delta \Big)^{1/2} \lVert f \rVert_{L^2(\mathbb{R}^2)} \qquad \big( f \in L^2(\mathbb{R}^2) , \ 0 < \delta \le \tfrac12 \big) . $$ {#eq:hkk-cordoba}
:::

The proof turns the bound around. A sum of the means of $f$ over tubes is the integral of $f$ against a sum of indicator functions of tubes. The $L^2$ norm of this sum depends only on the areas $|T_j \cap T_k|$, and two tubes that cross at a large angle have little in common (@fig:hkk-tubes).

::: figure fig:hkk-tubes {fig=n13-hkk-tubes width=0.85}
Two tubes of width $\delta = \frac16$ that cross at the angle $\theta = 40^\circ$. The common part is a parallelogram with the area $\delta^2 / \sin\theta = 0.0432$. At the right, many tubes through one point: there the overlap is large, but only near this point.
:::

::: proof
*Finitely many directions.* Let $e_1, \dots, e_N$ be a maximal set of directions in $S^1$ with $|e_j - e_k| \ge \delta$ for $j \ne k$. Then $N \le \frac C\delta$, and each $e \in S^1$ has a distance less than $\delta$ to some $e_k$. For such an $e$ and each $a$, the points $a + te + v$ of $T_\delta^e(a)$ satisfy $|(te + v) \cdot e_k| \le \frac12 + \frac\delta2 \le 1$. Their distance from the line $a + \mathbb{R} e_k$ is at most $\frac12 \delta + \frac\delta2 = \delta$. So $T_\delta^e(a)$ is covered by four tubes in the direction $e_k$, and $K_\delta f(e) \le 4 K_\delta f(e_k)$. We integrate over $e$:
$$ \int_{S^1} (K_\delta f)^2 \, d\sigma \le C \delta \sum_{k=1}^N K_\delta f(e_k)^2 . $$ {#eq:hkk-discrete}

*Duality.* By the inequality of Cauchy and Schwarz $K_\delta f(e_k) \le \delta^{-1/2} \lVert f \rVert_2 < \infty$. For each $k$ choose a tube $T_k$ in the direction $e_k$ such that the mean $m_k$ of $|f|$ over $T_k$ is at least $\frac12 K_\delta f(e_k)$. Then
$$ \sum_k m_k^2 = \sum_k \frac{m_k}{\delta} \int_{T_k} |f| \, dx \le \frac1\delta \, \lVert f \rVert_2 \, \Big\lVert \sum_k m_k 1_{T_k} \Big\rVert_2 . $$ {#eq:hkk-duality}

*The overlaps.* Let $\theta_{jk} \in [0, \frac\pi2]$ be the angle between the lines of the directions $e_j$ and $e_k$. The set $T_j \cap T_k$ is in the common part of two strips of width $\delta$. So $|T_j \cap T_k| \le \min(\delta, \delta^2 / \sin\theta_{jk})$, and $\sin\theta \ge \frac{2\theta}{\pi}$. For fixed $j$ and each integer $m \ge 0$ at most $C$ of the $\theta_{jk}$ are in $[m\delta, (m+1)\delta)$. Hence
$$ \sum_k |T_j \cap T_k| \le C\delta + C \sum_{1 \le m \le \pi/(2\delta)} \frac{\delta^2}{m\delta} \le C \delta \log \frac1\delta . $$ {#eq:hkk-overlap}
With $2 m_j m_k \le m_j^2 + m_k^2$ this gives
$$ \Big\lVert \sum_k m_k 1_{T_k} \Big\rVert_2^2 = \sum_{j,k} m_j m_k |T_j \cap T_k| \le \sum_j m_j^2 \sum_k |T_j \cap T_k| \le C \delta \log \frac1\delta \sum_j m_j^2 . $$
Put this into @eq:hkk-duality and divide by $(\sum m_k^2)^{1/2}$. The result is $\sum_k m_k^2 \le \frac C\delta \log \frac1\delta \, \lVert f \rVert_2^2$. With @eq:hkk-discrete the theorem follows.
:::

The order $(\log \frac1\delta)^{1/2}$ is the right one. The disc does not show this, but a function that is large on all small scales does (@exr:hkk-lower). It must grow, because there are Besicovitch sets: with a constant bound the areas $|E_\delta|$ could not tend to $0$.

For tubes the theorem says that they cannot be packed too well. If $N \ge \frac{c}{\delta}$ tubes have directions with distances at least $\delta$, their union has an area of at least $c / \log \frac1\delta$ (@exr:hkk-tubes). The thin triangles of a tree contain such tubes with $\delta$ of the size $2^{-k}$. So the area of a tree is at least $\frac ck |T|$, however we slide the triangles, and the bound $\frac{2}{k+2}$ of @exr:hkk-best-ratio has the best order.

::: check chk:hkk-maximal
1. Why is $K_\delta f(e) \le \lVert f \rVert_\infty$?
2. What is the common area of two tubes of width $\delta$ that cross at a right angle?
3. Let $E \subset \mathbb{R}^2$ contain a unit segment in every direction. Deduce $|E_\delta| \ge c / \log \frac1\delta$ from @thm:hkk-cordoba.
4. Where does the proof use $n = 2$?
:::
