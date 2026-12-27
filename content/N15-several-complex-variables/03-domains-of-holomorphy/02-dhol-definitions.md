---
title: Domains of holomorphy
---

A function on $\Omega$ can go further if there is a function $g$ on a larger set. It is tempting to ask for a function on an open set that contains $\Omega$. This is too much. Near one boundary point $\Omega$ can have two sides, and $g$ may agree with $f$ on one side only. In @fig:dhol-definition the disc $V$ meets $\Omega$ in two pieces. So the definition has two sets: $V$, where $g$ lives, and $W$, where $g$ and $f$ agree.

::: figure fig:dhol-definition {fig=n15-dhol-definition width=0.95 panels=2}
Left: a domain $\Omega$ and a disc $V$ that meets $\Omega$ in two pieces. The function $g$ on $V$ has to agree with $f$ on the small set $W$ only, and then it agrees with $f$ on the piece $C$. Right: the slit disc. The function $\sqrt z$ extends from the upper side of the slit to $V$, and also from the lower side, but not from both sides at once.
:::

::: definition def:dhol-domain (Domain of holomorphy) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be open. Consider open sets $V, W \subseteq \mathbb{C}^n$ with these two properties:

1. $V$ is connected and $V \not\subseteq \Omega$;
2. $\emptyset \ne W \subseteq V \cap \Omega$.

The set $\Omega$ is a **domain of holomorphy** if there are no $V$ and $W$ of this kind such that for each $f \in \mathcal{O}(\Omega)$ there is a $g \in \mathcal{O}(V)$ with $g = f$ on $W$.

Let $f \in \mathcal{O}(\Omega)$. The set $\Omega$ is the **domain of existence** of $f$ if there are no $V$ and $W$ of this kind for which this one function $f$ has a $g \in \mathcal{O}(V)$ with $g = f$ on $W$.
:::

Despite the word "domain", $\Omega$ need not be connected here. The empty set and $\mathbb{C}^n$ are domains of holomorphy, because for them no $V$ and $W$ exist. If $\Omega$ is the domain of existence of some function, then it is a domain of holomorphy. The converse is not clear at all: in the first definition the function without extension may be a different one for each pair $V, W$. Section 3.5 proves the converse.

The Hartogs figure $H$ is not a domain of holomorphy, by @thm:hart-figure with $V = \Delta^2$ and $W = H$. The set $\mathbb{C}^2 \setminus \{0\}$ is not one, by part 2 of @cor:hart-isolated.

## The piece that counts

The next lemma is used in each proof with $V$ and $W$. It gives a point where the extension crosses the boundary.

::: lemma lem:dhol-boundary (The boundary point) {lean="none: not in Mathlib"}
Let $\Omega$, $V$ and $W$ be open sets with properties 1 and 2 of @def:dhol-domain. Let $C$ be a component of $V \cap \Omega$ that meets $W$.

1. If $f \in \mathcal{O}(\Omega)$, $g \in \mathcal{O}(V)$ and $g = f$ on $W$, then $g = f$ on $C$.
2. There is a point $p \in V \cap \partial C$, and each such point satisfies $p \notin \Omega$.
3. Let $P \subseteq V$ be a polydisc whose center is such a point $p$. Then $P$ and $P \cap C$ have properties 1 and 2 too. If $f$ and $g$ are as in part 1, then the restriction of $g$ to $P$ agrees with $f$ on $P \cap C$.
:::

::: proof
*Part 1.* The set $C$ is a domain, and $f = g$ on the nonempty open set $C \cap W$. Use @thm:hsev-identity.

*Part 2.* The set $C$ is open, not empty and different from $V$, because $V \not\subseteq \Omega$. Since $V$ is connected, $C$ is not closed in $V$. So there is $p \in V$ in the closure of $C$ with $p \notin C$. Now let $p$ be any point of $V \cap \partial C$, and suppose that $p \in \Omega$. Then $p$ lies in a component $C'$ of $V \cap \Omega$. It is a neighborhood of $p$, so it meets $C$. Two components that meet are equal. This gives $p \in C' = C$, but the open set $C$ contains none of its boundary points.

*Part 3.* The polydisc $P$ is connected and contains $p \notin \Omega$. It meets $C$, since $p$ is a boundary point of $C$. The rest is part 1.
:::

By part 3 we could ask in @def:dhol-domain for polydiscs $V$ only. The definition would have the same meaning.

::: example ex:dhol-slit (The slit disc)
Let $\Omega = \Delta \setminus [0, 1)$, and let $f(z) = \sqrt z$ be the branch with $0 < \arg z < 2\pi$. Take the disc $V = D(\frac12, \frac14)$. Then $V \cap \Omega$ has two components, the upper and the lower half of $V$. On $V$ let $g$ be the branch of the root with $g(\frac12) > 0$. In the upper half $g = f$, and in the lower half $g = -f$. So no holomorphic function on $V$ agrees with $f$ on all of $V \cap \Omega$: by part 1 of the lemma it would be equal to $g$ and also to $-g$. If we asked for $W = V \cap \Omega$ in the definition, then $f$ would seem to stop at the slit. With our definition $\Omega$ is not the domain of existence of $\sqrt z$: take $W$ in the upper half.

Still, $\Omega$ is a domain of holomorphy, as we show now.
:::

## Plane sets and products

::: proposition prop:dhol-first (First domains of holomorphy) {lean="none: not in Mathlib"}
1. Each open subset of $\mathbb{C}$ is a domain of holomorphy.
2. If $\Omega_1 \subseteq \mathbb{C}^m$ and $\Omega_2 \subseteq \mathbb{C}^n$ are domains of holomorphy, then so is $\Omega_1 \times \Omega_2 \subseteq \mathbb{C}^{m+n}$.
:::

::: proof
*Part 1.* Let $\Omega \subseteq \mathbb{C}$ be open, and suppose that there are $V$ and $W$ to which all functions extend, as in @def:dhol-domain. Take $C$ and $p$ from @lem:dhol-boundary. Since $p \notin \Omega$, the function $f(z) = \frac{1}{z - p}$ is holomorphic on $\Omega$. So there is $g \in \mathcal{O}(V)$ with $g = f$ on $C$. The function $g$ is continuous at $p$, so it is bounded near $p$. But $f$ is not bounded on $C$ near $p$, because $p$ is a boundary point of $C$. This is a contradiction.

*Part 2.* Let $\Omega = \Omega_1 \times \Omega_2$, and suppose that there are $V$ and $W$ to which all functions on $\Omega$ extend. By part 3 of the lemma we may take a polydisc $P$ in place of $V$. Its center $p = (p_1, p_2)$ is not in $\Omega$. So $p_1 \notin \Omega_1$ or $p_2 \notin \Omega_2$. The two cases are alike, and we treat the first. Write $P = P_1 \times P_2$ with polydiscs $P_1 \subseteq \mathbb{C}^m$ and $P_2 \subseteq \mathbb{C}^n$, and choose a point $(a, b) \in P \cap C$. Put
$$ W_1 = \{ z \in P_1 : (z, b) \in C \} . $$
This set is open, it contains $a$, and it lies in $P_1 \cap \Omega_1$. The polydisc $P_1$ is connected and contains $p_1 \notin \Omega_1$. Now let $f \in \mathcal{O}(\Omega_1)$. Then $F(z, w) = f(z)$ is holomorphic on $\Omega$, so there is $G \in \mathcal{O}(P)$ with $G = F$ on $P \cap C$. The function $g(z) = G(z, b)$ is holomorphic on $P_1$ and equal to $f$ on $W_1$. So $\Omega_1$ is not a domain of holomorphy, a contradiction.
:::

By induction each polydisc is a domain of holomorphy, and so is each product of open plane sets. For the bidisc we even know a function.

::: example ex:dhol-bidisc (One function for the bidisc)
Let $h$ be the function @eq:dhol-gap. Then $\Delta^2$ is the domain of existence of $f(z, w) = h(z) + h(w)$. Suppose that $V$, $W$ and $g$ contradict this. By @lem:dhol-boundary we may assume that $V = P_1 \times P_2$ is a bidisc with a center $(p_1, p_2) \notin \Delta^2$ that is a boundary point of $\Delta^2$. We treat the case $\lvert p_1 \rvert = 1$. The other case is alike. As in the last proof there is a $b \in P_2 \cap \Delta$ for which $z \mapsto g(z, b) - h(b)$ is holomorphic on the disc $P_1$ and equal to $h$ on a nonempty open subset. The set $P_1 \cap \Delta$ is convex, so the two functions agree on it. But $h$ is not bounded on $P_1 \cap \Delta$ near the points of the unit circle where it tends to $\infty$, and these points are dense. This is a contradiction.
:::

So the bidisc has a function that stops at the whole boundary, and the ball has at least a function for each boundary point. For the shell and for the Hartogs figure there is none. The next section finds the difference inside $\Omega$.

::: check chk:dhol-definitions
1. For $\Omega = \Delta \setminus [0, 1)$ and $f = \sqrt z$ choose $V = D(\frac12, \frac14)$ and the lower half of $V$ as $W$. Which $g$ shows that $\Omega$ is not the domain of existence of $f$?
2. Is $\Delta \cup D(3, 1)$ a domain of holomorphy? Is it connected?
3. The set $\Omega = \Delta \times (\mathbb{C} \setminus \{0\})$ is a domain of holomorphy by @prop:dhol-first. Give a function on $\Omega$ that does not extend to $(0, 0)$.
:::
