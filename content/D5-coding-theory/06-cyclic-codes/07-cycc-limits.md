---
title: Symmetries of cyclic codes
---

Chapter 2 defined the automorphism group for binary codes (@def:lcod-automorphism). For $q > 2$ we use in this section only permutations of the positions, without scalars.

## Multipliers

For $u$ with $\gcd(u, n) = 1$ let $\mu_u$ be the permutation that moves the letter at position $i$ to the position $ui$.

::: proposition prop:cycc-multiplier (Multipliers) {lean="none: rests on thm:cycc-zeros"}
Let $\gcd(n, q) = 1$, and let $C$ be a cyclic code of length $n$ over $\mathbb{F}_q$ with the defining set $T$.

1. For $\gcd(u, n) = 1$, $\mu_u$ maps $C$ onto the cyclic code with the defining set $u^{-1} T$.
2. The permutation $\mu_q$ maps $C$ onto itself.
3. The shift and $\mu_q$ generate a group of $n m$ permutations that map $C$ onto itself, where $m$ is the order of $q$ modulo $n$.
:::

::: proof
1. Let $c' = \mu_u(c)$. As in @eq:cycc-multiplier, $C'_j = C_{uj}$ for every $j$. So $C'_j = 0$ for all $j \in u^{-1} T$ exactly when $C_j = 0$ for all $j \in T$. Now use part 2 of @thm:cycc-zeros.
2. The set $T$ is a union of cyclotomic cosets, so $q^{-1} T = T$.
3. The maps $i \mapsto q^a i + b$ on $\mathbb{Z}/n\mathbb{Z}$ are closed under composition, and the shift and $\mu_q$ generate them. The map determines $b$, its value at 0, and then $q^a$ modulo $n$. So there are $n m$ of them.
:::

In terms of polynomials $\mu_q$ is the map $c(x) \mapsto c(x^q)$. For $\mathcal{G}_{23}$ in its cyclic order this gives $23 \cdot 11 = 253$ automorphisms. In the quadratic residue codes each $\mu_u$ with $u \in Q$ is an automorphism, since $u^{-1} Q = Q$.

## The theorem of Gleason and Prange

An extended quadratic residue code has more symmetries. Write $\infty$ for the added position. It holds the sum of the other letters, so each word of the extended code has even weight. The positions are now $\mathbb{Z}/p\mathbb{Z} \cup \{\infty\}$.

::: proposition prop:cycc-gleason-prange (Gleason and Prange) {lean="none: the action of the projective special linear group on the extended quadratic residue codes is not in Mathlib; the proof is long"}
Let $C$ be a binary quadratic residue code of prime length $p$, and let $a, b, c, d \in \mathbb{Z}/p\mathbb{Z}$ with $ad - bc = 1$. Then the permutation $i \mapsto (a i + b)/(c i + d)$ of the positions is an automorphism of the extended code $\widehat{C}$. Here $\infty$ goes to $a/c$, a position $i$ with $ci + d = 0$ goes to $\infty$, and for $c = 0$ the position $\infty$ is fixed.
:::

We do not prove this. A proof is in [@macwilliams1977, Chapter 16]. For $c = 0$ the maps are $i \mapsto a^2 i + ab$, which come from the shift and from $\mu_u$ with $u = a^2 \in Q$. The new one is $i \mapsto -1/i$. For the twelve codes of the table in Section 6.6, `TestResidue` applies it to a basis and confirms the result.

::: corollary cor:cycc-odd-distance (The minimum distance is odd) {lean="none: rests on prop:cycc-gleason-prange"}
The minimum distance of a binary quadratic residue code is odd. So @thm:cycc-square-root holds for the minimum distance $d$.
:::

::: proof
Let $w$ be the least weight of a nonzero word of $\widehat{C}$. It is even. The maps of @prop:cycc-gleason-prange can move each position to each other one. One of them moves a nonzero letter of such a word to the position $\infty$. Deleting this letter gives a codeword of $C$ of weight $w - 1$. No nonzero codeword of $C$ has a smaller weight, since extending adds at most 1. So the minimum distance is $w - 1$.
:::

For $p = 23$ the maps of @prop:cycc-gleason-prange form a group with $23 (23^2 - 1)/2 = 6072$ elements. The automorphism group of $\mathcal{G}_{24}$ is the Mathieu group $M_{24}$ with $244823040$ elements [@macwilliams1977].

## What is open and what comes next

Long quadratic residue codes have rate near $1/2$, but the square root bound gives only $d/p$ of about $1/\sqrt{p}$, which goes to 0. Are there cyclic codes with lengths that go to infinity, whose rates and relative distances $d/n$ stay above a positive number? This is an open question as of December 2026. Martínez-Pérez and Willems [@martinezperez2006] study it.

This chapter leaves out the cyclic codes with repeated roots, where $\gcd(n, q) > 1$. The results of Sections 6.2 and 6.3 hold for them, except the count $2^s$, but there may be no idempotent (@exr:cycc-repeated). It also leaves out bounds from consecutive zeros and the decoding, which come in Chapters 7 and 8.

## Squares modulo a prime {#sec:cycc-link-t1 link=T1}

T1 studies the [[quadratic-residue|quadratic residues]] that give these codes their name. There a criterion of Euler and the law of quadratic reciprocity decide for all primes $q$ and $p$ whether $q$ is a square modulo $p$. For $q = 3$ the answer is $p \equiv \pm 1 \pmod{12}$, and $p = 11$ is the first case.

::: check chk:cycc-limits
1. Let $C$ be a binary cyclic code of length 15. How many automorphisms does @prop:cycc-multiplier give?
2. For a binary cyclic code of length 7 with $T = \{1, 2, 4\}$, find the code $\mu_3(C)$.
3. The extended code for $p = 47$ has least weight 12. Which statement gives the minimum distance 11 of the quadratic residue code?
:::
