---
title: Ornstein's theorem
---

Let $p$ and $q$ be two laws with the same entropy. By @thm:orn-sinai each of the two shifts is a factor of the other. That does not yet give an isomorphism, since neither factor map need be one to one. But the proof finds factor maps as common points of dense open sets, and we can ask for both directions at once.

::: theorem thm:orn-ornstein (Ornstein)
Let $p$ and $q$ be laws on finite sets. The shifts of $p$ and $q$ are isomorphic exactly if $H(p) = H(q)$.
:::

Our proof that the condition is sufficient rests on @lem:orn-approximation, which this volume states without proof.

::: proof
Isomorphic systems have the same entropy by @prop:kse-invariant, and the shift of $p$ has the entropy $H(p)$ by @cor:kse-bernoulli. So the condition is necessary.

Now let $H(p) = H(q)$. If this number is $0$, both systems have one point. Let it be positive, and let $p$ and $q$ be laws on $A$ and $B$. Let $J$ be the set of the joinings of $p^{\mathbb{Z}}$ and $q^{\mathbb{Z}}$, let $J_e$ be the set of the ergodic ones, and let $K$ be the closure of $J_e$. As in the proof of @thm:orn-sinai there are open sets $U_j$ of $J$ with $J_e = \bigcap_j U_j$. Besides $V_m$ we use the sets $V'_m$ of the joinings $\lambda$ with $\lambda \{ x_0 \ne g(y_{-n}, \dots, y_n) \} < \frac1m$ for some $n$ and some $g : B^{2n+1} \to A$.

The exchange of $x$ and $y$ maps $J$ to the space of the joinings of $q^{\mathbb{Z}}$ and $p^{\mathbb{Z}}$, ergodic joinings to ergodic ones, and open sets to open sets. So we can use @lem:orn-approximation twice: once for $\nu = p^{\mathbb{Z}}$ and the law $q$, and once for $\nu = q^{\mathbb{Z}}$ and the law $p$. The traces of $V_m$ and of $V'_m$ on $K$ are open and dense in $K$. By @cor:baire-category there is a $\lambda \in J_e$ that lies in all $V_m$ and in all $V'_m$.

By Step 6 of that proof there are factor maps $\varphi$ and $\psi$ with $y = \varphi(x)$ and $x = \psi(y)$ for $\lambda$-almost all $(x, y)$. Hence $\psi(\varphi(x)) = x$ for almost every $x$ and $\varphi(\psi(y)) = y$ for almost every $y$. Let $X'$ be the set of the $x$ with $\psi(\varphi(x)) = x$, and $Y'$ the set of the $y$ with $\varphi(\psi(y)) = y$. Then $\varphi$ is a bijection from $X'$ to $Y'$ with the inverse $\psi$, and both maps commute with $\sigma$. So $\varphi$ is an isomorphism.
:::

The proof gives no concrete isomorphism. It shows that in $K$ the isomorphisms form a dense intersection of open sets, but it names none. For the laws $p$ and $q$ of @sec:orn-opening we can compare: @thm:orn-meshalkin gives one explicit point of this set.

## What the theorem gives

*One number for each shift.* The two sources at the end of @sec:orn-opening are isomorphic. For each $h > 0$ there is up to isomorphism exactly one Bernoulli shift with finitely many symbols and entropy $h$.

*Powers and roots.* The shift of $p$ observed at every second time is again a Bernoulli shift, with the entropy $2H(p)$ (@exr:orn-square). If $H(r) = \frac12 H(p)$, the square of the shift of $r$ is isomorphic to the shift of $p$. Hence each Bernoulli shift has a square root: there is a map $R$ with $R \circ R = \sigma$ almost everywhere (@exr:orn-roots).

*Products.* The product of the shifts of $p$ and $q$ is the shift of the law $p \times q$ (@exr:orn-product). For example, two independent fair coins are the shift of $(\frac14, \frac14, \frac14, \frac14)$, and each of the two coins is a factor.

::: check chk:orn-ornstein
1. Is the shift of $(\frac14, \frac14, \frac14, \frac14)$ isomorphic to the square of the shift of $(\frac12, \frac12)$?
2. Why is $J_e$ the same set for both uses of the lemma?
3. Is a factor of the shift of $p$ with the same entropy always reached by a map that is one to one almost everywhere? What does the theorem say about it?
:::
