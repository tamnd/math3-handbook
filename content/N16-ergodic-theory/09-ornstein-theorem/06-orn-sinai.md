---
title: Sinai's theorem
---

A factor has at most the entropy of the system. Sinai's theorem is a converse for Bernoulli shifts.

::: theorem thm:orn-sinai (Sinai)
Let $(X, \mathcal{B}, \mu, T)$ be an invertible ergodic system, on a standard space or not. Let $p$ be a law on a finite set $B$.

1. If a finite partition $\xi$ of $X$ has $h_\mu(T, \xi) \ge H(p)$, then the shift of $p$ is a factor of $X$.
2. If $h_\mu(T) > H(p)$, then there is such a partition.
:::

Our proof of part 1 rests on @lem:orn-approximation, which this volume states without proof. Part 2 is the definition of $h_\mu(T)$ as a supremum over finite partitions (@def:kse-entropy). If $h_\mu(T) = H(p)$, the supremum must be attained. By Krieger's theorem an ergodic invertible system of finite entropy on a standard space without atoms has a finite two-sided generator [@krieger1970]. Then @thm:kse-kolmogorov-sinai gives the partition. This volume has only a part of Krieger's theorem, in @exr:kse-krieger.

## The lemma that we take from a source

We do not prove the following statement.

::: lemma lem:orn-approximation (Approximation by finite codes; stated)
Let $A$ and $B$ be finite. Let $q$ be a law on $B$ with $H(q) > 0$, and let $\nu$ be an ergodic measure of the shift on $A^{\mathbb{Z}}$ with $h_\nu(\sigma) = H(q)$. Let $\lambda \in J_e(\nu, q^{\mathbb{Z}})$, let $U$ be a neighborhood of $\lambda$ in $J(\nu, q^{\mathbb{Z}})$, and let $\varepsilon > 0$. Then there are $\lambda' \in U \cap J_e(\nu, q^{\mathbb{Z}})$, a number $n$ and a function $f : A^{2n+1} \to B$ with
$$ \lambda' \{ (x, y) : y_0 \ne f(x_{-n}, \dots, x_n) \} < \varepsilon . $$ {#eq:orn-approximation}
:::

The lemma says that near each ergodic joining there is one that is almost on a graph. Burton, Keane and Serafin prove it inside the proof of their Theorem 2 [@burtonkeaneserafin2000, Sections 3 and 4]. They say that the partition by $y_0$ differs little from a partition by finitely many coordinates of $x$, and such a partition gives the function $f$. Their Theorem 1 asks that $h_\nu(\sigma)$ is less than the logarithm of the number of symbols. If $q$ is uniform, as for the fair coin, we add to $B$ a symbol that $q$ does not use. The hypothesis on the entropies is needed. If $H(q)$ is larger than $h_\nu(\sigma)$, no joining is on a graph over $x$. The source uses three tools that this volume does not have in full: finite generators, the finite determinedness of Bernoulli measures, and joinings that are independent over a common factor.

## From approximation to a code

::: proof
We prove part 1 of @thm:orn-sinai from @lem:orn-approximation.

*Step 1: a shift.* Let $A$ be the set of the cells of $\xi$. The map $x \mapsto (\text{cell of } T^i x)_{i \in \mathbb{Z}}$ is a factor map from $X$ to $A^{\mathbb{Z}}$ with an ergodic measure $\nu$. Its entropy is $h = h_\mu(T, \xi) \ge H(p)$. A factor of a factor is a factor, so it is enough to find the shift of $p$ as a factor of $(A^{\mathbb{Z}}, \nu, \sigma)$. If $H(p) = 0$, then $p$ sits on one symbol, and there is nothing to do. So let $H(p) > 0$.

*Step 2: equal entropies.* There is a law $r$ on a finite set $R$ with $H(r) = h - H(p)$. Indeed, on a set with $m$ elements the laws $(1 - s)\delta + s \cdot \text{uniform}$ with $0 \le s \le 1$ have entropies that go continuously from $0$ to $\log m$. If $h = H(p)$, the set $R$ has one element. Let $q = p \times r$. Its entropy is $h$. If we forget the second part of each symbol, we get a factor map from the shift of $q$ to the shift of $p$. So it is enough to find the shift of $q$ as a factor of $\nu$. From now on $B$ is the alphabet of $q$.

*Step 3: the right space.* Let $J = J(\nu, q^{\mathbb{Z}})$ and $J_e = J_e(\nu, q^{\mathbb{Z}})$. By part 3 of @prop:orn-ergodic-joinings $J_e$ contains $\nu \times q^{\mathbb{Z}}$. By part 2 there are open sets $U_1, U_2, \dots$ of $J$ with $J_e = \bigcap_j U_j$. Let $K$ be the closure of $J_e$ in $J$. It is a nonempty compact metric space, so it is complete.

*Step 4: open and dense sets.* For $m \ge 1$ let $V_m$ be the set of the $\lambda \in J$ for which there are $n$ and $f$ with $\lambda \{ y_0 \ne f(x_{-n}, \dots, x_n) \} < \frac1m$. For fixed $n$ and $f$ the set in braces is open and closed, so its measure is continuous in $\lambda$. Hence $V_m$ is a union of open sets. By @lem:orn-approximation $V_m \cap J_e$ is dense in $J_e$, and so $V_m \cap K$ is dense in $K$. The sets $U_j \cap K$ are dense in $K$ as well, because they contain $J_e$.

*Step 5: a common point.* By @cor:baire-category there is a $\lambda \in K$ that lies in all $U_j$ and all $V_m$. So $\lambda$ is an ergodic joining, and for each $k$ there are $n_k$ and $f_k$ with $\lambda \{ y_0 \ne f_k(x_{-n_k}, \dots, x_{n_k}) \} < 2^{-k}$.

*Step 6: a graph.* The sum of these numbers is finite. By the lemma of Borel and Cantelli, for $\lambda$-almost all $(x, y)$ the symbol $f_k(x_{-n_k}, \dots, x_{n_k})$ equals $y_0$ for all large $k$. Let $f(x)$ be the limit of these symbols if it exists, and a fixed symbol otherwise. This is a measurable function on $A^{\mathbb{Z}}$ with $y_0 = f(x)$ almost surely. Since $\lambda$ is invariant, $y_i = f(\sigma^i x)$ almost surely for each $i$, and so for all $i$ together. Let $\varphi(x)_i = f(\sigma^i x)$. Then $\varphi \sigma = \sigma \varphi$, and $y = \varphi(x)$ almost surely. So $\varphi_*\nu = q^{\mathbb{Z}}$, and $\varphi$ is a factor map.
:::

The code $\varphi$ is a limit of sliding block codes, as Meshalkin's code is. But the proof gives no rule for it.

::: example ex:orn-cat (A coin inside the cat map)
The toral map $T(x, y) = (2x + y, x + y)$ is invertible and ergodic, and its entropy is $\log \frac{3 + \sqrt5}{2}$ by @ex:kse-cat. This is $1.388$ bits. So the shift of $(\frac12, \frac12)$ is a factor: there is a set $E$ of the torus of measure $\frac12$ such that the events $T^{-n}E$, $n \in \mathbb{Z}$, are independent.
:::

::: check chk:orn-sinai
1. For which laws $(r, 1 - r)$ is the shift a factor of the shift of $(\frac12, \frac12)$ by @thm:orn-sinai?
2. Where does Step 4 use that the alphabets are finite?
3. A rotation of the circle has entropy $0$. Which Bernoulli shifts are factors of it?
:::
