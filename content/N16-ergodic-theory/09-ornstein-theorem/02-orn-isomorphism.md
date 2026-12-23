---
title: When two systems are the same
---

In earlier chapters two systems were isomorphic if a map between them is one to one up to null sets, as in @eq:kpm-isomorphic. Here is the full definition, on top of @def:mps-factor.

::: definition def:orn-isomorphism (Isomorphism)
Let $(X, \mathcal{B}, \mu, T)$ and $(Y, \mathcal{C}, \nu, S)$ be systems. An **isomorphism of systems** is a factor map $\varphi : X' \to Y$ that is a bijection from $X'$ to a set $Y' \in \mathcal{C}$ with $\nu(Y') = 1$, such that the inverse $Y' \to X'$ is measurable. If there is one, the two systems are isomorphic.
:::

The set $Y' = \varphi(X')$ satisfies $SY' \subseteq Y'$, since $S\varphi(x) = \varphi(Tx)$. So $\varphi^{-1}$ is an isomorphism from $Y$ to $X$. If $\psi : Y'' \to Z$ is another isomorphism, then $\psi \circ \varphi$ is one on the set $\varphi^{-1}(Y'')$, which $T$ maps into itself. So "isomorphic" is an equivalence relation. On standard spaces the inverse needs no check. Let a factor map $\varphi$ be one to one on $X'$. Then @lem:mps-inverse gives a set $X_1 \subseteq X'$ of measure $1$ such that $\varphi(X_1)$ is measurable and $\varphi^{-1}$ is measurable on it. The set $X_2 = \bigcap_{n \ge 0} T^{-n}X_1$ has the measure $1$, and $\varphi$ is an isomorphism on it.

## Sets instead of points

Often we know how the sets move before we know a map of points. For $B \in \mathcal{B}$ let $[B]$ be the class of the sets of $\mathcal{B}$ that differ from $B$ by a null set. The classes form the *measure algebra* $\widehat{\mathcal{B}}$, with the operations of the sets and with the number $\mu$. The operations are well defined for countably many sets at a time.

::: proposition prop:orn-measure-algebra (From sets to points)
Let $(X, \mathcal{B}, \mu, T)$ and $(Y, \mathcal{C}, \nu, S)$ be systems on standard spaces, ergodic or not. Let $\Phi : \widehat{\mathcal{C}} \to \widehat{\mathcal{B}}$ be a map that respects complements, countable unions and the measure, such that $\Phi \circ S^{-1} = T^{-1} \circ \Phi$.

1. There is a factor map $\varphi$ from $X$ to $Y$ with $\Phi[C] = [\varphi^{-1}C]$ for each $C \in \mathcal{C}$. Two such maps agree almost everywhere.
2. If $\Phi$ is onto, then $\varphi$ is an isomorphism on a set of measure $1$. Conversely, each isomorphism $\varphi$ gives a map $\Phi$ that is onto.
:::

We prove part 1 here. Part 2 is @exr:orn-algebra. Each point of $Y$ gets an address of zeros and ones, and we read the address of $\varphi(x)$ from the sets that contain $x$.

::: proof
By @def:mps-standard there are sets $C_1, C_2, \dots$ in $\mathcal{C}$ that generate $\mathcal{C}$ and separate the points of $Y$. Let $\kappa : Y \to \{0, 1\}^{\mathbb{N}}$ have the coordinates $1_{C_1}(y), 1_{C_2}(y), \dots$. This map is one to one and measurable. By @lem:mps-inverse there is a set $Y_1$ with $\nu(Y_1) = 1$ such that $\kappa(Y_1)$ is a Borel set and $\kappa^{-1}$ is measurable on it.

Choose sets $B_i$ in the classes $\Phi[C_i]$, and let $\psi(x)$ have the coordinates $1_{B_i}(x)$. Fix finitely many indices $i$ and for each a choice of $C_i$ or its complement. The intersection of these sets and the matching intersection of the $B_i$ have the same measure, because $\Phi$ respects the operations and the measure. So $\kappa_*\nu$ and $\psi_*\mu$ agree on the cylinders of $\{0, 1\}^{\mathbb{N}}$, and they are equal by @thm:salg-uniqueness. Hence $\psi(x) \in \kappa(Y_1)$ for almost every $x$. On this set let $\varphi = \kappa^{-1} \circ \psi$, and let $\varphi$ be constant elsewhere.

*The sets.* We have $\varphi(x) \in C_i$ exactly if $x \in B_i$, for almost every $x$. So $[\varphi^{-1}C_i] = \Phi[C_i]$. The sets $C$ with $[\varphi^{-1}C] = \Phi[C]$ form a σ-algebra that contains the $C_i$, so it is $\mathcal{C}$. In particular $\varphi_*\mu = \nu$.

*The maps.* For each $i$, the class of $(\varphi \circ T)^{-1}C_i$ is $T^{-1}\Phi[C_i]$, and that of $(S \circ \varphi)^{-1}C_i$ is $\Phi[S^{-1}C_i]$. These are equal by hypothesis. So outside one null set the points $\varphi(Tx)$ and $S\varphi(x)$ lie in the same sets $C_i$, for all $i$. Since these sets separate points, $\varphi(Tx) = S\varphi(x)$ almost everywhere. By the text after @def:mps-factor, $\varphi$ is a factor map on a set $X'$ of measure $1$. If $\varphi'$ is another map for $\Phi$, the same argument with the sets $\varphi^{-1}C_i$ and $\varphi'^{-1}C_i$ gives $\varphi = \varphi'$ almost everywhere.
:::

## The invariants so far

An invariant is a property or a number that isomorphic systems share. Each notion that uses only sets, measures and $T^{-1}$ is one. Here is the list so far.

- Ergodic, mixing of each kind (@thm:wmx-forms), and the operator $U_T$ up to unitary maps (@thm:kpm-lebesgue). They separate rotations from Bernoulli shifts, but not two Bernoulli shifts.
- The eigenvalues. They decide everything for ergodic systems with discrete spectrum, by @thm:kpm-halmos-von-neumann, and say nothing about Bernoulli shifts.
- Entropy (@prop:kse-invariant). It is $0$ for each rotation. For two-sided Bernoulli shifts with finitely many symbols this chapter shows, from one stated lemma, that it decides everything.

## The baker's map is a coin

The baker's map is $B(x, y) = (2x - d, \frac{y + d}{2})$ with $d = \lfloor 2x \rfloor$ on the square $[0, 1)^2$. By @prop:mps-baker it is the natural extension of the doubling map.

::: proposition prop:orn-baker (The baker's map as a shift)
The baker's map with the area measure $m$ is isomorphic to the shift of $(\frac12, \frac12)$.
:::

::: proof
For $z \in \{0, 1\}^{\mathbb{Z}}$ let $\varphi(z)$ be the point with the coordinates $\sum_{i \ge 0} z_i 2^{-i-1}$ and $\sum_{i \ge 1} z_{-i} 2^{-i}$. Let $Z'$ be the set of the $z$ that are not constant $1$ from some place on, and not constant $1$ up to some place. Its complement is a countable union of null sets, and $\sigma Z' = Z'$. Each number in $[0, 1)$ has exactly one binary expansion that does not end in ones. So $\varphi$ is a bijection from $Z'$ to $[0, 1)^2$, and the inverse gives the digits, which are measurable functions. The two coordinates of $\varphi$ are independent, since they use different symbols. Each has the uniform law by @thm:fub-binary-digits. So $\varphi$ turns the measure of the shift into $m$.

Let $(x, y) = \varphi(z)$. Then $\lfloor 2x \rfloor = z_0$. The digits of $2x - z_0$ are $z_1, z_2, \dots$, and the digits of $\frac{y + z_0}{2}$ are $z_0, z_{-1}, z_{-2}, \dots$. These are the digits of $\varphi(\sigma z)$, because $(\sigma z)_i = z_{i+1}$. So $B\varphi(z) = \varphi(\sigma z)$.
:::

In @fig:orn-baker the point has $x = 0.1011_2 = \frac{11}{16}$ and $y = 0.011_2 = \frac38$. Its image is $(\frac38, \frac{11}{16})$.

::: figure fig:orn-baker {fig=n16-orn-baker width=0.95}
A point of the square as a sequence. The digits of $x$ are the symbols from the place $0$ on, and those of $y$ are the earlier symbols, read backwards. The baker's map moves only the mark between them.
:::

Both directions of time matter. The one-sided shifts of the laws of @sec:orn-opening also have the same entropy, but they are not isomorphic: each point has $4$ preimages under the first and $5$ under the second (@exr:orn-one-sided). So the theorems of this chapter are about invertible systems.

::: check chk:orn-isomorphism
1. Is the baker's map isomorphic to its inverse?
2. Why does the proof of @prop:orn-measure-algebra use countably many sets $C_i$ and not all sets of $\mathcal{C}$?
3. Let $\varphi$ be a factor map from the shift of $(\frac12, \frac12)$ to itself. Must $\varphi$ be an isomorphism? Think of $\varphi(z)_i = z_i + z_{i+1} \bmod 2$.
:::
