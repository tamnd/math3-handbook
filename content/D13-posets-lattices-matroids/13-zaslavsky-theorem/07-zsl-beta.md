---
title: Bounded regions and the beta invariant
---

A central arrangement has no bounded region. Cut it by an affine plane that misses $0$, and bounded regions appear. This section shows that their number depends only on the matroid of the normal vectors. It is the beta invariant of the matroid.

## The invariant

::: definition def:zsl-beta (Beta invariant) {lean="none: Mathlib has `Polynomial.derivative` and `Matroid`, but no characteristic polynomial of a matroid; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Let $M$ be a matroid of rank $r$ on a finite set $E$, with the characteristic polynomial $\chi(M, t)$ of @def:glt-characteristic. The **beta invariant of a matroid** $M$ is
$$ \beta(M) = (-1)^{r-1} \, \chi'(M, 1) , $$ {#eq:zsl-beta}
where $\chi'(M, t)$ is the derivative of $\chi(M, t)$ with respect to $t$.
:::

Stanley's notes call it the Crapo beta invariant [@stanley2007, Lecture 4, Exercise 22]. Differentiate @eq:glt-subsets and put $t = 1$. Each term with $r(A) = r$ has the factor $r - r(A) = 0$, so
$$ \chi'(M, 1) = \sum_{A \subseteq E} (-1)^{\lvert A \rvert} \bigl( r - r(A) \bigr) = r \sum_{A \subseteq E} (-1)^{\lvert A \rvert} - \sum_{A \subseteq E} (-1)^{\lvert A \rvert} \, r(A) . $$
If $E \neq \emptyset$, the first sum is $0$, since the subsets of $E$ with even size and with odd size are equally many. If $E = \emptyset$, then $r = 0$. In both cases
$$ \beta(M) = (-1)^{r} \sum_{A \subseteq E} (-1)^{\lvert A \rvert} \, r(A) . $$ {#eq:zsl-beta-sum}

Three special cases follow from @eq:zsl-beta-sum.

- The empty matroid has $\beta = 0$, since its only term is $r(\emptyset) = 0$.
- A matroid with a loop has $\chi(M, t) = 0$ by @def:glt-characteristic, so $\beta(M) = 0$. For example, the matroid of one loop has $\beta = 0$.
- The matroid of one coloop, $U_{1,1}$ on $\{e\}$ with $r(\{e\}) = 1$, has $\chi = t - 1$ and $\beta = (-1)^0 \cdot 1 = 1$.

For $M(K_4)$, @eq:glt-k4-poly gives $\chi = t^3 - 6t^2 + 11t - 6$, so $\chi'(1) = 3 - 12 + 11 = 2$, and $r = 3$ gives $\beta(M(K_4)) = 2$. In the same way, @prop:glt-chromatic gives $\chi(M(K_n), t) = (t - 1)(t - 2) \cdots (t - n + 1)$ for $n \ge 2$. The product rule at $t = 1$ leaves only the term without the factor $t - 1$. So $\chi'(1) = (-1)(-2) \cdots (-(n - 2))$, and $\beta(M(K_n)) = (n - 2)!$.

## Deletion, contraction and connection

::: theorem thm:zsl-beta (Properties of the beta invariant) {lean="none: Mathlib has `Matroid.delete` and `Matroid.contract`, but no beta invariant; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Let $M$ be a matroid on a finite set $E$.

1. If $e \in E$ is neither a loop nor a coloop, then $\beta(M) = \beta(M \setminus e) + \beta(M / e)$.
2. If $M = M_1 \oplus M_2$, where the ground sets $E_1$ and $E_2$ are not empty, then $\beta(M) = 0$.
3. $\beta(M) \ge 0$. Also $\beta(M) > 0$ exactly when $M$ is connected, $E \neq \emptyset$, and $M$ has no loop.
:::

So $\beta(M) > 0$ exactly when $M$ is connected with at least two elements, or $M$ is one coloop. A connected matroid with at least two elements has no loop, by part 4 of @prop:mdm-components.

::: proof
Write $S(N) = \sum_{A} (-1)^{\lvert A \rvert} r_N(A)$ for a matroid $N$ with the rank function $r_N$, where $A$ runs over the subsets of the ground set of $N$. Then @eq:zsl-beta-sum says $\beta(N) = (-1)^{r(N)} S(N)$.

Part 1. Let $r = r(E)$. Since $e$ is not a coloop, $r(E \setminus \{e\}) = r$, so $M \setminus e$ has rank $r$. Since $e$ is not a loop, $r(\{e\}) = 1$, and @eq:mdm-contraction-rank gives $r_{M/e}(A_0) = r(A_0 \cup \{e\}) - 1$ for $A_0 \subseteq E \setminus \{e\}$. So $M / e$ has rank $r - 1$. If $E = \{e\}$, then $e$ is a loop or a coloop. So $E \setminus \{e\} \neq \emptyset$, and $\sum_{A_0} (-1)^{\lvert A_0 \rvert} = 0$ over the subsets $A_0$ of $E \setminus \{e\}$. Split the subsets $A$ of $E$ into the sets $A_0$ without $e$ and the sets $A_0 \cup \{e\}$:
$$ S(M) = \sum_{A_0} (-1)^{\lvert A_0 \rvert} r(A_0) - \sum_{A_0} (-1)^{\lvert A_0 \rvert} \bigl( r_{M/e}(A_0) + 1 \bigr) = S(M \setminus e) - S(M / e) . $$
Multiply by $(-1)^r$. Then $\beta(M) = (-1)^{r} S(M \setminus e) + (-1)^{r-1} S(M / e) = \beta(M \setminus e) + \beta(M / e)$.

Part 2. Each $A \subseteq E$ is $A_1 \cup A_2$ with $A_j = A \cap E_j$, and $r(A) = r_1(A_1) + r_2(A_2)$ by @def:mdm-direct-sum. So
$$ S(M) = \sum_{A_1 \subseteq E_1} (-1)^{\lvert A_1 \rvert} r_1(A_1) \sum_{A_2 \subseteq E_2} (-1)^{\lvert A_2 \rvert} + \sum_{A_1 \subseteq E_1} (-1)^{\lvert A_1 \rvert} \sum_{A_2 \subseteq E_2} (-1)^{\lvert A_2 \rvert} r_2(A_2) . $$
Since $E_1$ and $E_2$ are not empty, the sums without a rank are $0$. So $S(M) = 0$ and $\beta(M) = 0$.

Part 3. We use induction on $\lvert E \rvert$. If $\lvert E \rvert \le 1$, then $M$ is connected by @def:mdm-connected, and $M$ is the empty matroid, a loop or a coloop. The special cases above give $0$, $0$ and $1$, as part 3 says.

Let $\lvert E \rvert \ge 2$. If $M$ is not connected, let $T$ be one of its components. Then $T \neq E$, and by part 2 of @prop:mdm-components, $M$ is the direct sum of its restrictions to $T$ and to $E \setminus T$. Both sets are not empty, so $\beta(M) = 0$ by part 2.

Let $M$ be connected. By part 4 of @prop:mdm-components, no element is a loop or a coloop. Take $e \in E$. By part 1 and by induction, $\beta(M) = \beta(M \setminus e) + \beta(M / e) \ge 0$. By @thm:mdm-connected, one of the two minors is connected. Its ground set $E \setminus \{e\}$ has $\lvert E \rvert - 1 \ge 1$ elements.

- If $\lvert E \rvert \ge 3$, this minor is connected with at least two elements. So it has no loop, and by induction its beta invariant is positive. So $\beta(M) > 0$.
- If $\lvert E \rvert = 2$, say $E = \{e, f\}$, then some circuit contains $e$ and $f$. It is $\{e, f\}$, since neither element is a loop. So $r(\{f\}) = 1$ and $r(E) = 1$. Then $M \setminus e$ is the coloop $U_{1,1}$ on $\{f\}$, with $\beta = 1$, and $\beta(M) \ge 1$.
:::

Part 1 is a recursion of the same kind as the deletion and contraction rule of the Tutte polynomial in Chapter 11. For at least two elements, $\beta(M)$ is one of the coefficients of that polynomial.

## A hyperplane at infinity

Let $\mathcal{A}$ be a central arrangement in $\mathbb{R}^n$ whose hyperplanes all contain $0$, so $b_K = 0$ for each $K \in \mathcal{A}$. Let $r = \operatorname{rank} \mathcal{A} \ge 1$, and let $M$ be the vector matroid of the normal vectors, as in @eq:har-matroid. Fix $H \in \mathcal{A}$, and cut $\mathcal{A}$ by the parallel plane $\{ x : a_H \cdot x = 1 \}$. Choose $p$ with $a_H \cdot p = 1$ and a basis $w_1, \dots, w_{n-1}$ of $H$, and put $\theta(y) = p + y_1 w_1 + \dots + y_{n-1} w_{n-1}$. By @thm:solution-structure, $\theta$ is a bijection from $\mathbb{R}^{n-1}$ onto the parallel plane. For $K \in \mathcal{A} \setminus \{H\}$ let
$$ K^{\theta} = \theta^{-1}(K) = \{ y \in \mathbb{R}^{n-1} : c_K \cdot y + a_K \cdot p = 0 \} , \qquad c_K = (a_K \cdot w_1, \dots, a_K \cdot w_{n-1}) . $$
Let $\mathcal{D}_H = \{ K^{\theta} : K \in \mathcal{A} \setminus \{H\} \}$. We say that $H$ goes to infinity, since the parallel plane does not meet $H$.

Each $K^{\theta}$ is a hyperplane, and $K \mapsto K^{\theta}$ is injective. Indeed, the vectors $p, w_1, \dots, w_{n-1}$ form a basis of $\mathbb{R}^n$, since $p \notin H$. If $c_K = 0$, then $a_K$ and $a_H$ are both orthogonal to $w_1, \dots, w_{n-1}$. By @thm:rank-nullity these vectors are then proportional, and $K = H$. If $K^{\theta} = L^{\theta}$, then by @lem:har-same-hyperplane $c_L = \lambda c_K$ and $a_L \cdot p = \lambda \, a_K \cdot p$ for a number $\lambda$. So $a_L - \lambda a_K$ is orthogonal to the basis, $a_L = \lambda a_K$, and $L = K$. So $\mathcal{D}_H$ is an arrangement in $\mathbb{R}^{n-1}$ with $\lvert \mathcal{A} \rvert - 1$ hyperplanes. Another choice of $p$ and of the basis changes $\theta$ by an affine bijection of $\mathbb{R}^{n-1}$, which keeps the numbers of regions and of relatively bounded regions.

::: corollary cor:zsl-infinity (A hyperplane at infinity) {lean="none: Mathlib has `Polynomial.derivative` but no arrangements; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Let $\mathcal{A}$, $r \ge 1$, $M$, $H$ and $\mathcal{D}_H$ be as above. Then
$$ R(\mathcal{A}) = 2 \, R(\mathcal{D}_H) , \qquad B(\mathcal{D}_H) = \beta(M) . $$ {#eq:zsl-infinity}
So $B(\mathcal{D}_H)$ is the same for each $H \in \mathcal{A}$. If $\mathcal{A}$ is essential, these $\beta(M)$ regions are bounded.
:::

::: proof
Step 1: the cone. Let $\Phi(y, s) = s \, p + y_1 w_1 + \dots + y_{n-1} w_{n-1}$ for $y \in \mathbb{R}^{n-1}$ and $s \in \mathbb{R}$. It is a linear bijection of $\mathbb{R}^n$, since $p, w_1, \dots, w_{n-1}$ is a basis. For $K \in \mathcal{A}$,
$$ a_K \cdot \Phi(y, s) = c_K \cdot y + (a_K \cdot p) \, s , \qquad a_H \cdot \Phi(y, s) = s . $$
The element $K^{\theta}$ has the equation $c_K \cdot y = -a_K \cdot p$. So by @def:har-cone, $\Phi^{-1}(K)$ is its hyperplane $cK^{\theta}$ in the cone $c\mathcal{D}_H$, and $\Phi^{-1}(H)$ is the hyperplane $H_0 = \{ s = 0 \}$. So $\Phi$ maps the hyperplanes of $c\mathcal{D}_H$ one to one onto those of $\mathcal{A}$. A linear bijection maps intersections onto intersections and keeps dimensions. So $L(c\mathcal{D}_H)$ and $L(\mathcal{A})$ are isomorphic with the same dimensions. By @eq:har-characteristic and @prop:har-cone,
$$ \chi(\mathcal{A}, t) = \chi(c\mathcal{D}_H, t) = (t - 1) \, \chi(\mathcal{D}_H, t) . $$

Step 2: the rank. Both $\mathcal{A}$ and $c\mathcal{D}_H$ are central, and $\Phi$ keeps the dimension of the intersection of all their hyperplanes. So @eq:har-dim gives $\operatorname{rank} c\mathcal{D}_H = r$. The normal vectors of $c\mathcal{D}_H$ are the vectors $(c_K, a_K \cdot p)$ and $(0, \dots, 0, 1)$. Subtract multiples of the last vector from the others. Then the span has the dimension $\operatorname{rank} \mathcal{D}_H + 1$, so $\operatorname{rank} \mathcal{D}_H = r - 1$.

Step 3: the regions. By @thm:zsl-zaslavsky for $\mathcal{A}$ in $\mathbb{R}^n$ and for $\mathcal{D}_H$ in $\mathbb{R}^{n-1}$,
$$ R(\mathcal{A}) = (-1)^n (-2) \, \chi(\mathcal{D}_H, -1) = 2 \, (-1)^{n-1} \chi(\mathcal{D}_H, -1) = 2 \, R(\mathcal{D}_H) . $$

Step 4: the bounded regions. By @eq:har-matroid, $\chi(\mathcal{A}, t) = t^{n-r} \chi(M, t)$. The ground set of $M$ is not empty, since $r \ge 1$. So @eq:glt-subsets at $t = 1$ gives $\chi(M, 1) = \sum_{A} (-1)^{\lvert A \rvert} = 0$. So $\chi(M, t) = (t - 1) \, q(t)$ for a polynomial $q$, and the product rule gives $\chi'(M, 1) = q(1)$. Step 1 now gives $(t - 1) \, \chi(\mathcal{D}_H, t) = (t - 1) \, t^{n-r} q(t)$. A product of two nonzero polynomials is not zero, so $\chi(\mathcal{D}_H, t) = t^{n-r} q(t)$. By @thm:zsl-zaslavsky and Step 2,
$$ B(\mathcal{D}_H) = (-1)^{r-1} \chi(\mathcal{D}_H, 1) = (-1)^{r-1} q(1) = (-1)^{r-1} \chi'(M, 1) = \beta(M) . $$
If $\mathcal{A}$ is essential, then $r = n$, so $\mathcal{D}_H$ has the rank $n - 1$ in $\mathbb{R}^{n-1}$ and is essential. By part 1 of @prop:zsl-essential, its relatively bounded regions are bounded.
:::

This is an exercise in Stanley's notes [@stanley2007, Lecture 4, Exercise 22(c)]. For $n = 1$ the corollary says that the point $0$ of $\mathbb{R}$ cuts the line into $2$ pieces, and that $\mathbb{R}^0$ is one bounded region. Indeed $M$ is one coloop, with $\beta = 1$.

For $\mathcal{B}_n$, take $H = \{ x_1 = x_2 \}$. The matroid of the normal vectors is $M(K_n)$, so the hyperplane $x_1 - x_2 = 1$ meets the other hyperplanes in an arrangement with $(n - 2)!$ bounded regions. Here $\mathcal{B}_n$ is not essential, and the regions are relatively bounded.

@fig:zsl-infinity shows an example in $\mathbb{R}^3$. The paragraph after the figure explains it.

::: figure fig:zsl-infinity {fig=d13-zsl-infinity width=0.85}
The five planes through $0$ in $\mathbb{R}^3$ with the normal vectors $e_1, e_2, e_3, (1, 1, 1), (1, 2, 0)$, cut by two planes. (a) In the plane $x_3 = 1$, three of the four lines meet in one point. (b) In the plane $x_1 + 2x_2 = 1$, two of the four lines are parallel. Each picture has $10$ regions, and $2$ of them are bounded (shaded).
:::

In @fig:zsl-infinity the only dependent set of three normal vectors is $\{e_1, e_2, (1, 2, 0)\}$. So the lattice of flats has $5$ atoms and $8$ lines, one with three points. @def:glt-characteristic gives $\chi(M, t) = t^3 - 5t^2 + 9t - 5 = (t - 1)(t^2 - 4t + 5)$. So $\beta(M) = 1 - 4 + 5 = 2$, and $R(\mathcal{A}) = -\chi(M, -1) = 20$. The two pictures are not alike, but @eq:zsl-infinity gives $10$ regions and $2$ bounded regions in both. The tests of `examples/D13/regions` check @eq:zsl-infinity for each choice of $H$ in this arrangement and in $\mathcal{B}_4$ and $\mathcal{B}_5$.

::: check chk:zsl-beta

1. Compute $\beta(U_{1,3})$, three parallel elements, from @eq:zsl-beta-sum.
2. Two lines through $0$ in $\mathbb{R}^2$ have the matroid $U_{2,2}$. Find $\beta$, and check @eq:zsl-infinity with a picture.
:::
