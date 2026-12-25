---
title: Closure and compactness
---

We now prove the main theorem of the chapter in three steps. The closure theorem says that limits stay integral. Its proof uses only the slices of @sec:fefl-slices-bv, compactness in $BV$, and @thm:fefl-rectifiable-slices. The boundary theorem has the same tools. The deformation theorem enters only in the last step, where @cor:fefl-weak-flat turns weak convergence into flat convergence.

## Points cannot dissolve

::: lemma lem:fefl-point-sums (Limits of sums of points) {lean="none: Mathlib has no currents"}
Let $S_j$ be finite sums of points of a closed ball $B$ with whole multiplicities and $\mathbf{M}(S_j) \le C$. Let $S$ be a finite signed measure with $S_j(\varphi) \to S(\varphi)$ for each $\varphi \in C_c(\mathbb{R}^n)$. Then $S$ is a finite sum of points of $B$ with whole multiplicities, and $\mathbf{M}(S) \le C$.
:::

::: proof
Let $q$ be the largest whole number with $q \le C$. Repeat a point with the multiplicity $z$ exactly $|z|$ times, and fill up with zeros. So $S_j = \sum_{i=1}^q \varepsilon_{ij} [\![x_{ij}]\!]$ with $\varepsilon_{ij} \in \{-1, 0, 1\}$ and $x_{ij} \in B$. For a subsequence all $\varepsilon_{ij} = \varepsilon_i$ are constant in $j$ and $x_{ij} \to x_i$. Then $S_j(\varphi) \to \sum_i \varepsilon_i \varphi(x_i)$, so $S = \sum_i \varepsilon_i [\![x_i]\!]$.
:::

Points can meet in the limit. Then their multiplicities add, or they cancel. The same happens in higher dimension. Two parallel unit circles at the distance $\frac1j$ tend to one circle with the multiplicity $2$, or to $0$ if they run in opposite directions. In the second case the mass $4\pi$ is lost.

## The closure theorem

::: theorem thm:fefl-closure (Closure theorem) {lean="none: Mathlib has no currents"}
Let $0 \le m \le n$, let $B$ be a closed ball, and let $T_j$ be integral currents of dimension $m$ with $\operatorname{supp} T_j \subset B$ and $\sup_j ( \mathbf{M}(T_j) + \mathbf{M}(\partial T_j) ) < \infty$. If $T_j \to T$ weakly, then $T$ is an integral current.
:::

This is the **closure theorem** for integral currents. The masses and the boundary masses must both be bounded, as @exr:fefl-dust shows.

::: proof
For $m = 0$ this is @lem:fefl-point-sums. Let $m \ge 1$ and let $K$ be the supremum. The support of $T$ lies in $B$, and $\partial T_j \to \partial T$ weakly. By @eq:curr-lsc, $\mathbf{M}(T) \le K$ and $\mathbf{M}(\partial T) \le K$. So $T$ is normal.

*The slices converge.* Fix a projection $\pi$ to $m$ coordinates. For $\varphi \in C_c^\infty(\mathbb{R}^n)$ let $u^j_\varphi$ and $u_\varphi$ be the functions of @eq:fefl-slice-function for $T_j$ and $T$. By part 2 of @thm:fefl-slices-bv
$$ \int_{\mathbb{R}^m} |u^j_\varphi| \, dy + |Du^j_\varphi|(\mathbb{R}^m) \le 2K \, \big( \sup |\varphi| + \sup |d\varphi| \big) , $$ {#eq:fefl-closure-bv}
and all $u^j_\varphi$ are $0$ outside the compact set $\pi(B)$. By @thm:fper-compactness each subsequence has a further subsequence that converges in $L^1(\mathbb{R}^m)$ to a function $u$. For $\psi \in C_c^\infty(\mathbb{R}^m)$
$$ \int \psi \, u \, dy = \lim_j T_j\big( (\psi \circ \pi) \, \varphi \, dx^I \big) = T\big( (\psi \circ \pi) \, \varphi \, dx^I \big) = \int \psi \, u_\varphi \, dy . $$
So $u = u_\varphi$, and the whole sequence $u^j_\varphi$ converges to $u_\varphi$ in $L^1(\mathbb{R}^m)$. Let $\mathcal{C}$ be the countable dense set of functions in the proof of @thm:fefl-slices-bv. A diagonal subsequence, which we still call $T_j$, satisfies $u^j_\varphi(y) \to u_\varphi(y)$ for almost every $y$ and all $\varphi \in \mathcal{C}$.

*The limit slices are whole.* By Fatou's lemma (@thm:mct-fatou)
$$ \int_{\mathbb{R}^m} \liminf_j \mathbf{M}(T_{j,y}) \, dy \le \liminf_j \int_{\mathbb{R}^m} \mathbf{M}(T_{j,y}) \, dy \le K . $$
So for almost every $y$ the lower limit is finite. Fix such a $y$, outside the null sets of the earlier statements. There are a number $C$ and a subsequence $j_1 < j_2 < \dots$, which depends on $y$, with $\mathbf{M}(T_{j_i, y}) \le C$. By @prop:fefl-slices-whole these slices are finite sums of points of $B$ with whole multiplicities. We have $T_{j_i, y}(\varphi) \to T_y(\varphi)$ for $\varphi \in \mathcal{C}$. Because the masses are bounded and $\mathcal{C}$ is dense, this holds for $\varphi \in C_c(\mathbb{R}^n)$. By @lem:fefl-point-sums $T_y$ is a finite sum of points with whole multiplicities. This is true for each $\pi$, so $T$ is rectifiable by @thm:fefl-rectifiable-slices.

*The boundary.* For $m = 1$ the $\partial T_j$ are sums of points with masses of at most $K$, and @lem:fefl-point-sums shows that $\partial T$ is rectifiable. For $m \ge 2$ the currents $\partial T_j$ are integral of dimension $m - 1 \ge 1$, because $\partial \partial T_j = 0$. By the part already proved, their limit $\partial T$ is rectifiable.
:::

Fatou's lemma hides a small trap. The subsequence with bounded masses is different for different $y$, and there may be no common one. This does no harm, because the convergence $u^j_\varphi(y) \to u_\varphi(y)$ holds already for the whole diagonal sequence. The limit $T_y$ does not depend on the choice.

## The boundary theorem

In @def:curr-integral the boundary has to be rectifiable. In fact a finite mass of the boundary is enough.

::: theorem thm:fefl-boundary-rectifiability (Boundary rectifiability) {lean="none: Mathlib has no currents"}
Let $T$ be a rectifiable current of dimension $m \ge 1$ on $\mathbb{R}^n$ with $\mathbf{M}(\partial T) < \infty$. Then $\partial T$ is rectifiable. So the integral currents are the rectifiable currents that are normal.
:::

::: proof
*Dimension $1$.* Now $\mu = \partial T$ is a finite signed measure. Let $x \in \mathbb{R}^n$, $f(z) = |z - x|$, and $r > 0$. The definition of the slice, applied to the function $1$, gives
$$ \langle T, f, r \rangle(1) = \partial( T \llcorner \{f \le r\} )(1) - \mu( \overline{B}(x, r) ) = - \mu( \overline{B}(x, r) ) . $$
By @prop:curr-integral-slices this is a whole number for almost every $r$. The function $r \mapsto \mu(\overline{B}(x, r))$ is continuous from the right for $r \ge 0$. So $\mu(\overline{B}(x, r))$ is whole for each $r \ge 0$, and for $r = 0$ we see that $\mu(\{x\})$ is whole.

By @prop:hcov-polar and @cor:hcov-lebesgue-points, for $|\mu|$-almost every $x$
$$ \lim_{r \to 0} \Big| \frac{\mu( \overline{B}(x, r) )}{|\mu|( \overline{B}(x, r) )} \Big| = 1 . $$ {#eq:fefl-polar-limit}
Let $x$ be such a point, and suppose that $\mu(\{x\}) = 0$. Then $\mu(\overline{B}(x, r)) \to 0$ for $r \to 0$. A whole number of absolute value less than $1$ is $0$, so $\mu(\overline{B}(x, r)) = 0$ for small $r$. This contradicts @eq:fefl-polar-limit. So $|\mu|$-almost every point has $|\mu(\{x\})| \ge 1$. There are at most $|\mu|(\mathbb{R}^n)$ such points, and $\mu$ is a finite sum of points with whole multiplicities.

*Dimension $m \ge 2$.* The current $\partial T$ is normal, of dimension $m - 1 \ge 1$. Let $\pi$ be the projection to the coordinates of a multi-index $J$ with $m - 1$ entries. By @lem:fefl-iterated, for almost every $y_1$, then for almost every $y_2$, and so on, there is a normal rectifiable current $S_y$ of dimension $1$ with $\partial S_y = \pm (\partial T)_y$. By the first case $(\partial T)_y$ is a finite sum of points with whole multiplicities. Let $B$ be a closed ball that contains $\operatorname{supp} T$. By @lem:fefl-point-sums the sums of this kind on $B$ with mass at most $N$ form a weakly closed set. So the set of the $y$ for which $(\partial T)_y$ is such a sum for some $N$ is Borel up to a null set. By Fubini's theorem it contains almost every $y$. This holds for each $J$, and @thm:fefl-rectifiable-slices shows that $\partial T$ is rectifiable.
:::

For example, a bounded set $E \subset \mathbb{R}^n$ of finite perimeter gives the rectifiable current $[\![E]\!]$ with $\mathbf{M}(\partial [\![E]\!]) = P(E) < \infty$. So its boundary is rectifiable. De Giorgi proved this first, for sets of finite perimeter.

## The compactness theorem

::: theorem thm:fefl-compactness (Compactness theorem of Federer and Fleming) {lean="none: Mathlib has no currents"}
Let $0 \le m \le n$, let $B \subset \mathbb{R}^n$ be a closed ball and $K > 0$. Each sequence $T_j \in \mathcal{I}_m(B, K)$ has a subsequence and an integral current $T \in \mathcal{I}_m(B, K)$ with
$$ \mathbf{F}_{\mathbb{Z}}(T_j - T) \to 0 , \qquad \mathbf{M}(T) \le \liminf_j \mathbf{M}(T_j) , \qquad \mathbf{M}(\partial T) \le \liminf_j \mathbf{M}(\partial T_j) $$ {#eq:fefl-compactness}
along the subsequence.
:::

This is the **Federer-Fleming compactness theorem** [@federerfleming1960]. The first proof used a hard theorem on the structure of sets of finite measure. White [@white1989] found a short proof without it. Slices with bounded variation are the main tool of Ambrosio and Kirchheim [@ambrosiokirchheim2000a].

::: proof
By @prop:curr-finite-mass the $T_j$ are vector measures on $\mathbb{R}^n$ with total variations of at most $K$. By @thm:hcov-weak-compactness a subsequence converges weakly to a current $T$, and $\operatorname{supp} T \subset B$. The two bounds for the masses are @eq:curr-lsc for $T_j$ and $\partial T_j$. Take first a subsequence along which $\mathbf{M}(T_j) + \mathbf{M}(\partial T_j)$ converges, so $\mathbf{M}(T) + \mathbf{M}(\partial T) \le K$. By @thm:fefl-closure, $T$ is integral. Now @cor:fefl-weak-flat gives the flat convergence.
:::

So $\mathcal{I}_m(B, K)$ with the distance $\mathbf{F}_{\mathbb{Z}}(T - T')$ is a compact metric space. Each hypothesis is needed. Without whole numbers the segments of @ex:fefl-segments dissolve. Without the bound for the boundaries short pieces can dissolve too (@exr:fefl-dust). Without the ball a circle can move to infinity. It then converges weakly to $0$, but not in the flat norm.

::: check chk:fefl-compactness
1. Let $S_j = [\![\frac1j]\!] - [\![-\frac1j]\!] + [\![2]\!]$ on the line. What is the limit, and how much mass is lost?
2. Which theorem of this section would give a new proof that the boundary of a bounded set of finite perimeter lives on a rectifiable set?
3. Let $T$ be rectifiable of dimension $1$, and let $\mu = \partial T$ have finite mass. Why can $\mu$ not be $\frac12 [\![p]\!] - \frac12 [\![q]\!]$ with $p \ne q$?
:::
