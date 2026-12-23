---
title: The norm on a net
---

The norm of an $m \times n$ matrix is the maximum of $\langle Ax, y \rangle$ over two spheres. Nets of the spheres are enough to find it up to a factor.

::: lemma lem:rmn-net-norm (The norm on a net) {lean="none: a new tie, planned for this chapter"}
Let $0 < \varepsilon < \frac12$. Let $\mathcal N$ be an $\varepsilon$-net of $S^{n-1}$ with points of $S^{n-1}$, and $\mathcal M$ one of $S^{m-1}$ with points of $S^{m-1}$.

1. For every real $m \times n$ matrix $A$
$$ \sup_{x \in \mathcal N, \, y \in \mathcal M} \lvert \langle Ax, y \rangle \rvert \le \lVert A \rVert \le \frac{1}{1 - 2 \varepsilon} \sup_{x \in \mathcal N, \, y \in \mathcal M} \lvert \langle Ax, y \rangle \rvert . $$ {#eq:rmn-net-norm}
2. For every real symmetric $n \times n$ matrix $S$
$$ \sup_{x \in \mathcal N} \lvert \langle Sx, x \rangle \rvert \le \lVert S \rVert \le \frac{1}{1 - 2 \varepsilon} \sup_{x \in \mathcal N} \lvert \langle Sx, x \rangle \rvert . $$ {#eq:rmn-net-symmetric}
:::

The idea: a unit vector where the maximum is attained has a point of the net within $\varepsilon$, and the change of each of the two vectors changes the form by at most $\varepsilon \lVert A \rVert$. @exr:rmn-net-norm asks for the proof. Part 2 is false for matrices that are not symmetric. The rotation of the plane by $90$ degrees has the norm $1$, and $\langle Sx, x \rangle = 0$ for every $x$. @fig:rmn-net-norm shows part 2 for the circle.

::: figure fig:rmn-net-norm {fig=p8-rmn-net-norm width=0.85}
The form $\langle Sx, x \rangle$ on the unit circle, for $x = (\cos \varphi, \sin \varphi)$ and the symmetric matrix $S$ with the rows $(2, 0.8)$ and $(0.8, -1)$. The dots are its values on a net with $\varepsilon = \frac14$. The upper dashed line is at $\lVert S \rVert = 2.2$, the lower one at the largest value on the net, $2.06$. The factor $2$ of the lemma is far from needed here.
:::

::: theorem thm:rmn-upper (The norm of a random matrix) {lean="none: the sub-Gaussian norm is not in Mathlib"}
Let $A$ be an $m \times n$ matrix with independent entries of mean $0$, and let $\lVert a_{ij} \rVert_{\psi_2} \le K$ for all $i$ and $j$. Then for every $t \ge 0$
$$ \mathbb{P}\big( \lVert A \rVert \le C K ( \sqrt m + \sqrt n + t ) \big) \ge 1 - 2 e^{-t^2} . $$ {#eq:rmn-upper}
The constant $C = 6$ is enough.
:::

::: proof
We may assume $K > 0$. *One pair.* For unit vectors $x$ and $y$ the variable $\langle Ax, y \rangle = \sum_{i,j} a_{ij} y_i x_j$ is a sum of independent terms with the weights $y_i x_j$. The squares of the weights have the sum $\lvert x \rvert^2 \lvert y \rvert^2 = 1$. So @eq:sgv-hoeffding-weights gives $\mathbb{P}( \lvert \langle Ax, y \rangle \rvert \ge u ) \le 2 e^{-u^2/(4K^2)}$ for $u \ge 0$.

*All pairs of a net.* By @prop:rmn-volume there are nets $\mathcal N$ and $\mathcal M$ of the two spheres for $\varepsilon = \frac14$ with at most $9^n$ and $9^m$ points. Put $u = 2K \sqrt{(m + n) \log 9 + t^2}$. The union bound over the $9^{m+n}$ pairs gives
$$ \mathbb{P}\Big( \max_{x \in \mathcal N, \, y \in \mathcal M} \lvert \langle Ax, y \rangle \rvert \ge u \Big) \le 9^{m+n} \cdot 2 e^{-u^2/(4K^2)} = 2 e^{-t^2} . $$ {#eq:rmn-union}

*All pairs.* Outside this event $\lVert A \rVert \le 2u$ by @lem:rmn-net-norm. Since $m + n \le (\sqrt m + \sqrt n)^2$ and $\log 9 > 1$, $2u \le 4 \sqrt{\log 9} \, K (\sqrt m + \sqrt n + t)$, and $4 \sqrt{\log 9} < 6$.
:::

The order is right. If the entries have the variance $1$, then $\mathbb{E} \lvert A e_1 \rvert^2 = m$ and $\mathbb{E} \lvert A^{\mathsf T} e_1 \rvert^2 = n$. So $\mathbb{E} \lVert A \rVert^2 \ge \max(m, n) \ge \frac14 (\sqrt m + \sqrt n)^2$. The mean of the norm is in @exr:rmn-mean-norm and @exr:rmn-lower.

::: example ex:rmn-union-cost (The cost of the union bound)
For the $1{,}000 \times 250$ matrix of signs the two nets give up to $9^{1{,}250}$ pairs, a number with $1{,}193$ digits. For one pair @eq:sgv-signs gives the tail $2e^{-u^2/2}$. The product $9^{1{,}250} \cdot 2 e^{-u^2/2}$ is above $1$ for $u = 74.1$, and it is below $0.01$ for $u = 74.2$. So $\lVert A \rVert \le 148.4$ with a probability of at least $0.99$. The union over more than $10^{1{,}000}$ events costs only a constant factor: the bound is $3.1$ times the value $47.4$ of @ex:rmn-signs.
:::

::: pitfall pit:rmn-independence (Independence is needed)
Let all entries of $A$ be equal to one random sign $\varepsilon_1$. Each entry has the same law as in @ex:rmn-signs. But $A = \varepsilon_1 e f^{\mathsf T}$ with $e = (1, \ldots, 1) \in \mathbb{R}^m$ and $f = (1, \ldots, 1) \in \mathbb{R}^n$, so $\lVert A \rVert = \lvert e \rvert \lvert f \rvert = \sqrt{mn}$ in every case. For $m = 1{,}000$ and $n = 250$ this is $500$.
:::

Talagrand's inequality gives more about the deviation. The norm of a matrix with independent entries in $[-1, 1]$ differs from its median by $t$ or more with a probability of at most $4e^{-t^2/16}$ (@cor:tcd-matrix-norm). That inequality does not say where the median is, and @thm:rmn-upper gives a bound for it.

::: check chk:rmn-upper
1. Why does the proof choose one net for all matrices, and not a net for the given $A$?
2. Which constant does the proof give in place of $6$ if the nets have $\varepsilon = \frac18$?
3. For which $t$ does @eq:rmn-upper say something?
:::
