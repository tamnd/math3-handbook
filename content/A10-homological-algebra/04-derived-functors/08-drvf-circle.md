---
title: The interval and the circle
---

## An interval has no higher cohomology

We now compute the cohomology of two spaces with infinitely many points. The idea is old: cut the space into pieces on which the class dies, and glue the pieces.

::: theorem thm:drvf-interval (The cohomology of an interval) {lean="none: the statement uses sheaf cohomology of a topological space as derived functors of global sections, which Mathlib does not have"}
Let $J \subseteq \mathbb{R}$ be a nonempty interval, open, closed or half open, bounded or not, and let $A$ be an abelian group. Then $H^0(J, A) = A$ and $H^i(J, A) = 0$ for all $i > 0$.
:::

::: proof
An interval is connected, so the locally constant functions on it are constant, and $H^0(J, A) = A$. Let $i > 0$.

*Compact intervals.* Let $J = [s, t]$. If $s = t$, use @ex:drvf-one-point. Let $s < t$ and $\alpha \in H^i(J, A)$. By @prop:drvf-locally-zero, $J$ has a cover by open sets on which $\alpha$ is $0$. Let $\varepsilon$ be a [[lebesgue-number|Lebesgue number]] of this cover, and choose $s = t_0 < t_1 < \cdots < t_n = t$ with steps shorter than $\varepsilon$. So $\alpha$ is $0$ on each $K_k = [t_{k-1}, t_k]$. Let $L_k = [t_0, t_k]$. We show by induction that $\alpha|_{L_k} = 0$. For $k = 1$ this holds, since $L_1 = K_1$. The closed sets $L_k$ and $K_{k+1}$ cover $L_{k+1}$ and meet in the point $t_k$. So by @prop:drvf-mayer-vietoris-closed
$$ H^{i-1}(L_k, A) \oplus H^{i-1}(K_{k+1}, A) \to H^{i-1}(\{t_k\}, A) \to H^i(L_{k+1}, A) \to H^i(L_k, A) \oplus H^i(K_{k+1}, A) $$
is exact. The first map is onto: for $i = 1$ it is $A \oplus A \to A$, $(x, y) \mapsto x - y$, and for $i > 1$ its target is $0$. So the last map is one to one. It sends $\alpha|_{L_{k+1}}$ to $(\alpha|_{L_k}, \alpha|_{K_{k+1}}) = (0, 0)$. So $\alpha|_{L_{k+1}} = 0$. @fig:drvf-interval shows the step.

*All other intervals.* Write $J$ as the union of intervals $U_0 \subseteq U_1 \subseteq \cdots$ that are open in $J$, such that $U_n$ is contained in a compact interval $K_n \subseteq U_{n+1}$. For $J = [0, 1)$ take $U_n = [0, 1 - \tfrac{1}{n+2})$ and its closure $K_n$. Let $\underline{A} \to \mathcal{G}$ be a flasque resolution on $J$. The maps $\mathcal{G}^m(U_{n+1}) \to \mathcal{G}^m(U_n)$ are onto, and $\mathcal{G}^m(J) = \lim \mathcal{G}^m(U_n)$ by the sheaf condition. So @thm:drvf-milnor and @thm:drvf-flasque give the exact sequence
$$ 0 \to R^1\lim H^{i-1}(U_n, A) \to H^i(J, A) \to \lim H^i(U_n, A) \to 0 . $$ {#eq:drvf-exhaustion}
For $m \geq 1$ the map $H^m(U_{n+1}, A) \to H^m(U_n, A)$ factors through $H^m(K_n, A) = 0$. So all maps of the tower $H^m(U_n, A)$ are $0$, and its $\lim$ and $R^1\lim$ are $0$ (@prop:drvf-mittag-leffler). The tower $H^0(U_n, A)$ is $A$ with identities, so its $R^1\lim$ is $0$. So both ends of @eq:drvf-exhaustion are $0$ for each $i \geq 1$.
:::

::: figure fig:drvf-interval {fig=a10-drvf-interval width=0.95}
A class on a compact interval. It is $0$ on each short closed interval $K_k$. The interval $L_k$, on which the class is known to be $0$, grows by one piece at a time. Two pieces meet in one point, and a constant on that point extends to $L_k$. So nothing stops the gluing.
:::

The limit of the groups $H^i(U_n, A)$ is only half of the answer in general, and the tower one degree lower gives the other half.

## The circle

::: proposition prop:drvf-circle (The cohomology of the circle) {lean="none: the statement uses sheaf cohomology of a topological space as derived functors of global sections, which Mathlib does not have"}
Let $A$ be an abelian group. Then $H^0(S^1, A) \cong A$, $H^1(S^1, A) \cong A$, and $H^i(S^1, A) = 0$ for $i \geq 2$.
:::

::: proof
The circle is the union of two closed arcs $Z_1$ and $Z_2$ that meet in two points $p$ and $q$, as in @fig:drvf-circle. Each arc is homeomorphic to $[0, 1]$, so $H^i(Z_k, A) = 0$ for $i > 0$ by @thm:drvf-interval. The space $\{p, q\}$ is discrete, so $H^0(\{p, q\}, A) = A \oplus A$ and the higher groups are $0$. By @prop:drvf-mayer-vietoris-closed the sequence
$$ 0 \to H^0(S^1, A) \to A \oplus A \xrightarrow{(x, y) \mapsto (x - y,\, x - y)} A \oplus A \xrightarrow{\ \delta\ } H^1(S^1, A) \to 0 $$
is exact, and $H^i(S^1, A) = 0$ for $i \geq 2$. The kernel of the middle map is the diagonal, a copy of $A$. Its image is the diagonal too, and $(u, v) \mapsto v - u$ induces an isomorphism from the cokernel to $A$.
:::

::: figure fig:drvf-circle {fig=a10-drvf-circle width=0.95}
Two closed arcs with two common points. A constant $x$ on $Z_1$ and a constant $y$ on $Z_2$ have the same difference $x - y$ at $p$ and at $q$. So a pair $(u, v)$ of values at $p$ and $q$ with $u \neq v$ is not a difference of constants, and $v - u$ is its class in $H^1(S^1, A)$.
:::

This is the same computation as in @ex:drvf-finite-circle: the arcs are the points $c$ and $d$, and the common points are $a$ and $b$. It also explains the logarithm. The restriction of $\delta(z)$ to the unit circle is the obstruction to a continuous logarithm of $z$ on $S^1$. Restriction maps the exponential sequence of the plane without $0$ to that of $S^1$, and it is the identity on the constants $2\pi i\mathbb{Z}$. So the restricted class is the $\delta$ of the function $z$ on $S^1$. The argument of @sec:drvf-sheaf uses only points of $S^1$, so this class is not $0$. On each arc $Z_k$ the obstruction group is $0$, so $z$ has a continuous logarithm there. The two logarithms differ at $p$ and at $q$ by two multiples of $2\pi i$, and these cannot be equal.

An interval is contractible, and one can prove more: homotopic maps induce the same maps on $H^i(-, A)$. For good spaces, $H^i(X, A)$ is the singular cohomology of algebraic topology. We do not use these facts. Chapter 10 comes back to covers with many sets, and to the sheaf cohomology of a continuous map.

::: check chk:drvf-circle
1. Where does the proof of @thm:drvf-interval use that $[s, t]$ is compact?
2. Write $S^1$ as the union of two open arcs, and find $H^1(S^1, A)$ with @thm:drvf-mayer-vietoris.
3. Let $X$ be the union of three segments with one common end point. Compute $H^i(X, A)$.
:::
