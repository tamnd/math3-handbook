---
title: The theorem of Cartan and Thullen
---

By @cor:dhol-radius a domain of holomorphy keeps its hulls away from the boundary. The theorem of this section says that this property is enough, and that then one single function stops at the whole boundary.

::: theorem thm:dhol-cartan-thullen (Cartan and Thullen) {lean="none: not in Mathlib"}
For an open set $\Omega \subseteq \mathbb{C}^n$ these statements are equivalent.

1. $\Omega$ is a domain of holomorphy.
2. For each compact $K \subset \Omega$ and all radii $r$ we have $\delta_r(\hat K_\Omega) = \delta_r(K)$.
3. $\Omega$ is holomorphically convex.
4. For each sequence $(z_k)$ in $\Omega$ that has no subsequence with a limit in $\Omega$ there is $f \in \mathcal{O}(\Omega)$ such that the numbers $f(z_k)$ are not bounded.
5. $\Omega$ is the domain of existence of some $f \in \mathcal{O}(\Omega)$.
:::

This is the **Cartan-Thullen theorem**. The plan of the proof has four steps:

- (1) implies (2): this is @cor:dhol-radius, the extension from the hull.
- (2) implies (3): a bounded set that stays away from the boundary has a compact closure in $\Omega$.
- (3) implies (4), and (3) implies (5): points outside a hull have a function that is large there and small on $K$. A series of such functions gives (4), and an infinite product gives (5).
- (4) implies (3), and (5) implies (1): these follow from the definitions.

In the proof we use an *exhaustion by hulls*. Let $\Omega$ be holomorphically convex, let $K_1', K_2', \ldots$ be the compact sets of @eq:hsev-exhaustion, and let $K_m$ be the hull of $K_m'$ in $\Omega$. By @prop:dhol-hull we have
$$ K_1 \subseteq K_2 \subseteq \cdots , \qquad \bigcup_m K_m = \Omega , \qquad \text{the hull of } K_m \text{ in } \Omega \text{ is } K_m , $$ {#eq:dhol-exhaustion}
all $K_m$ are compact, and each compact subset of $\Omega$ lies in some $K_m$. Let $z \in \Omega \setminus K_m$. Then some function in $\mathcal{O}(\Omega)$ is larger at $z$ than on $K_m$. Divide it by its value at $z$ and take a high power. So for each $\varepsilon > 0$ there is
$$ h \in \mathcal{O}(\Omega) \quad \text{with} \quad h(z) = 1 \quad \text{and} \quad \lvert h \rvert \le \varepsilon \text{ on } K_m . $$ {#eq:dhol-peak}

::: proof
**(2) implies (3).** For $\Omega = \mathbb{C}^n$ each hull is closed and bounded by @prop:dhol-hull, so it is compact. Let $\Omega \ne \mathbb{C}^n$, let $K \subset \Omega$ be compact and not empty, and fix one $r$. Then $t = \delta_r(K)$ is positive and finite. The set $L$ of all points of the closed convex hull of $K$ whose distance from $\mathbb{C}^n \setminus \Omega$ in the norm $\lVert \cdot \rVert_r$ is at least $t$ is closed and bounded, and it lies in $\Omega$. By (2) and part 2 of @prop:dhol-hull $\hat K_\Omega \subseteq L$. By part 3 of the same proposition $\hat K_\Omega$ is compact.

**(3) implies (4).** Take the sets $K_m$ of @eq:dhol-exhaustion. Each $K_m$ contains $z_k$ for only finitely many $k$, since otherwise a subsequence would have a limit in $K_m$. We pass to a subsequence of $(z_k)$ and leave out some of the sets $K_m$. After that we may assume that $z_k \in K_{k+1} \setminus K_k$ for all $k \ge 1$. Choose functions $f_1, f_2, \ldots$ one after the other. If $f_1, \ldots, f_{k-1}$ are chosen, let
$$ c_k = k + 1 + \sum_{i < k} \lvert f_i(z_k) \rvert , $$
and let $f_k = c_k h$ with $h$ from @eq:dhol-peak for the point $z_k$ and $\varepsilon = \frac{1}{2^k c_k}$. Then $f_k(z_k) = c_k$ and $\lvert f_k \rvert \le 2^{-k}$ on $K_k$. The series $f = \sum_k f_k$ converges uniformly on each $K_m$, because $\lvert f_k \rvert \le 2^{-k}$ on $K_m$ for $k \ge m$. So $f \in \mathcal{O}(\Omega)$ by @thm:hsev-weierstrass. For $i > k$ we have $z_k \in K_{k+1} \subseteq K_i$. This gives
$$ \lvert f(z_k) \rvert \ge c_k - \sum_{i < k} \lvert f_i(z_k) \rvert - \sum_{i > k} 2^{-i} \ge k . $$

**(4) implies (3).** Let $K \subset \Omega$ be compact and suppose that $\hat K_\Omega$ is not compact. Then it contains a sequence $(z_k)$ without a subsequence that has a limit in $\hat K_\Omega$. The hull is closed in $\Omega$, so no subsequence has a limit in $\Omega$. By (4) some $f \in \mathcal{O}(\Omega)$ is not bounded on the hull. But $\lvert f \rvert \le \max_K \lvert f \rvert$ on the hull, a contradiction.

**(5) implies (1).** This is contained in @def:dhol-domain.

**(3) implies (5), the choice of points.** For $\Omega = \emptyset$ and $\Omega = \mathbb{C}^n$ each function will do. Let $\Omega$ be a different set. Use the radii $r = (1, \ldots, 1)$ and write $\delta = \delta_r$ and $\lVert z \rVert = \max_j \lvert z_j \rvert$. For $a \in \Omega$ let $D_a = P(a, \delta(a) r)$ be the largest polydisc of this shape with center $a$ in $\Omega$. Its closure contains a point that is not in $\Omega$. So $D_a$ does not lie in any compact subset of $\Omega$, and in particular in no $K_j$.

The points of $\Omega$ with rational real and imaginary parts form a countable set. Let $a_1, a_2, \ldots$ be a sequence that contains each of them infinitely often. For each $j$ choose a point
$$ z_j \in D_{a_j} \setminus K_j . $$

**The functions.** By @eq:dhol-peak there is $h_j \in \mathcal{O}(\Omega)$ with $h_j(z_j) = 1$ and $\lvert h_j \rvert \le 2^{-j}$ on $K_j$. Let $\Omega_j$ be the component of $\Omega$ that contains $z_j$. Change $h_j$ to 0 on all other components. The function stays holomorphic, and the two properties stay true. If now $h_j = 1$ on all of $\Omega_j$, then $K_j$ does not meet $\Omega_j$, and we replace $h_j$ on $\Omega_j$ by $e^{\zeta_1 - b_1}$, where $\zeta_1$ is the first coordinate and $b_1$ is its value at $z_j$. So we may assume that $h_j$ is not the constant 1 on any component of $\Omega$. Put
$$ f = \prod_{j \ge 1} (1 - h_j)^j . $$ {#eq:dhol-product}

**The product converges.** Write it as a product of single factors, with $1 - h_j$ repeated $j$ times. On $K_m$ the factors with $j \ge m$ satisfy $\sum_{j \ge m} j \lvert h_j \rvert \le \sum_j j 2^{-j} < \infty$. So the product converges at each point by @thm:ent-product-convergence. By @eq:ent-product-bound the partial products are bounded on $K_m$, and the product of the factors after the first $N$ tends to 1 uniformly on $K_m$ as $N \to \infty$. So the partial products converge to $f$ uniformly on $K_m$, and $f \in \mathcal{O}(\Omega)$ by @thm:hsev-weierstrass.

**The function $f$ is not 0 on any component.** Let $\Omega'$ be a component of $\Omega$, and let $B \subset \Omega'$ be a closed ball. It lies in some $K_m$. On $B$ the factors with $j \ge m$ satisfy $\lvert h_j \rvert \le \frac12$, so none of them is 0. By @thm:ent-product-convergence their product has no zero on $B$. Each of the finitely many factors $1 - h_j$ with $j < m$ is not the function 0 on $\Omega'$. By @thm:hsev-identity its zeros have no interior point, and they form a closed set. A finite union of closed sets without interior points has no interior point. So there is a point of $B$ where no factor is 0, and there $f \ne 0$.

**The function $f$ has many zeros.** The product @eq:dhol-product without the factor $(1 - h_j)^j$ converges in the same way to a function $g_j \in \mathcal{O}(\Omega)$, and $f = (1 - h_j)^j g_j$. Since $1 - h_j$ is 0 at $z_j$, the product rule gives
$$ \partial^\nu f(z_j) = 0 \qquad \text{for all } \nu \text{ with } \lvert \nu \rvert < j . $$ {#eq:dhol-zeros}

**The contradiction.** Suppose that $\Omega$ is not the domain of existence of $f$. Then there are $V$, $W$ and $g \in \mathcal{O}(V)$ with $g = f$ on $W$ as in @def:dhol-domain. Take $C$ and $p$ from @lem:dhol-boundary, so that $g = f$ on $C$, $p \in V \cap \partial C$ and $p \notin \Omega$. Choose $\varepsilon > 0$ such that $V$ contains all $z$ with $\lVert z - p \rVert \le 2\varepsilon$. The open set $C$ comes arbitrarily close to $p$, so it contains a point $a$ with rational real and imaginary parts and $\lVert a - p \rVert < \varepsilon$. Since $p \notin \Omega$, we have $\delta(a) < \varepsilon$. So $\lVert z - p \rVert < 2\varepsilon$ for $z \in D_a$, and $D_a \subseteq V \cap \Omega$. The polydisc $D_a$ is connected and contains $a \in C$. So $D_a \subseteq C$.

There are infinitely many $j$ with $a_j = a$. For them $z_j \in D_a \subseteq C$. A subsequence of these points has a limit $z^*$ with $\lVert z^* - p \rVert \le 2\varepsilon$, so $z^* \in V$. Let $\nu$ be a multi-index. For these $j$ with $j > \lvert \nu \rvert$ we have $\partial^\nu g(z_j) = \partial^\nu f(z_j) = 0$ by @eq:dhol-zeros. Since $\partial^\nu g$ is continuous on $V$, also $\partial^\nu g(z^*) = 0$. This is true for all $\nu$, so $g = 0$ on $V$ by @thm:hsev-identity. Then $f = 0$ on $C$, and by the same theorem $f = 0$ on a component of $\Omega$. This was excluded.
:::

## How we use the theorem

The theorem compares a condition on the boundary, with sets $V$ and $W$, and a condition on compact sets inside. The second one is easier to check in both directions.

*To show that $\Omega$ is a domain of holomorphy*, take a compact $K$ and find a compact subset of $\Omega$ that contains $\hat K_\Omega$. Some functions are enough for this, since each function makes the hull smaller. In statement (2) one choice of $r$ is enough too: the proof that (2) implies (3) uses one $r$ only, and it uses only the inequality $\delta_r(\hat K_\Omega) \ge \delta_r(K)$.

*To show that $\Omega$ is not a domain of holomorphy*, find one compact set whose hull is not compact. In @ex:dhol-circle a circle is enough.

The theorem also answers the questions of Section 3.1. The ball $B_n$ is convex, and the closed convex hull of a compact $K \subset B_n$ lies in a smaller ball. So $B_n$ is holomorphically convex, and there is one function on it that stops at each point of the sphere. The third kind of set, where each function extends but not all to the same place, does not exist. If no function stops at the whole boundary, then (5) is false, so (1) is false, and there are $V$ and $W$ that serve for all functions.

::: remark rem:dhol-boundary (What is still missing)
The hull is defined by all functions in $\mathcal{O}(\Omega)$. So the theorem does not tell us from the shape of the boundary whether $\Omega$ is a domain of holomorphy. This is the problem of Levi. Chapter 4 finds a geometric condition that follows from (2), and Chapter 6 proves that it is sufficient.
:::

::: check chk:dhol-theorem
1. For $\Omega = \Delta$ and $z_k = 1 - \frac1k$ give a function as in statement (4).
2. Why does the sequence $a_1, a_2, \ldots$ contain each rational point infinitely often, and not only once?
3. Let $K \subset \Omega$ be compact and let $f \in \mathcal{O}(\Omega)$ be not bounded on $\hat K_\Omega$. Is this possible?
:::
