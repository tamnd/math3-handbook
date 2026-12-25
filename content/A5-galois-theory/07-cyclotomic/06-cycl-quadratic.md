---
title: Quadratic fields and abelian extensions
---

For $p = 5$, $7$, $13$ and $17$ the periods of length $(p - 1)/2$ gave the square roots of $5$, $-7$, $13$ and $17$. This section proves the pattern for every odd prime, and then puts every quadratic field inside a cyclotomic field. The theorem of Kronecker and Weber, stated at the end, says the same for every abelian extension of $\mathbb{Q}$.

## The quadratic subfield of Q(ζ_p)

Let $p$ be an odd prime. The group $(\mathbb{Z}/p\mathbb{Z})^\times$ is cyclic of even order $p - 1$. So it has exactly one subgroup of index 2, the set $S$ of squares, and $\mathbb{Q}(\zeta_p)$ has exactly one quadratic subfield. Define $\chi(a) = 1$ for $a \in S$ and $\chi(a) = -1$ otherwise. Then $\chi$ is a homomorphism onto $\{\pm 1\}$ with kernel $S$, and $\chi(-1) = (-1)^{(p-1)/2}$. The last fact holds since $-1 = g^{(p-1)/2}$ for a generator $g$, and an element $g^k$ lies in $S$ exactly when $k$ is even.

::: proposition prop:cycl-quadratic-subfield (The quadratic subfield) {lean="none: the statement needs the square of a Gauss sum and the quadratic subfield of Q(zeta_p), which is left to a later pass"}
Let $p$ be an odd prime, $\zeta = \zeta_p$, and $p^* = (-1)^{(p-1)/2}p$. Let $\eta_0$ and $\eta_1$ be the sums of $\zeta^a$ over the squares $a$ and over the non-squares, and $\tau = \eta_0 - \eta_1$. Then $\tau^2 = p^*$. So the quadratic subfield of $\mathbb{Q}(\zeta_p)$ is $\mathbb{Q}(\sqrt{p^*})$.
:::

::: proof
Write $\tau = \sum_{a} \chi(a)\zeta^a$, the sum over $a = 1, \dots, p - 1$. Then
$$ \tau^2 = \sum_{a, b} \chi(a)\chi(b)\zeta^{a + b} = \sum_{a, t} \chi(a^2t)\zeta^{a(1 + t)} = \sum_{t} \chi(t) \sum_{a} \zeta^{a(1 + t)} , $$
where we put $b = at$ and used $\chi(a^2t) = \chi(t)$. The inner sum is $p - 1$ when $t = -1$, and $-1$ otherwise, since then $a(1 + t)$ runs over all nonzero classes. The sum of $\chi(t)$ over all $t$ is 0, so the sum over $t \neq -1$ is $-\chi(-1)$. So
$$ \tau^2 = \chi(-1)(p - 1) + \chi(-1) = \chi(-1)p = p^* . $$
Now $\tau = 2\eta_0 + 1$, since $\eta_0 + \eta_1 = -1$. By @prop:cycl-periods-fixed, $\mathbb{Q}(\eta_0)$ is the fixed field of $S$, the quadratic subfield. It equals $\mathbb{Q}(\tau) = \mathbb{Q}(\sqrt{p^*})$.
:::

So $\eta_0 = (-1 \pm \sqrt{p^*})/2$, a root of $x^2 + x + (1 - p^*)/4$. For $p = 13$, $p^* = 13$ and $\eta_0$ is a root of $x^2 + x - 3$ (@fig:cycl-quadratic-period). For $p = 7$, $p^* = -7$, and $\eta_0 = (-1 + \sqrt{-7})/2$ as in @sec:cycl-galois. The sign of $p^*$ is the sign of $\chi(-1)$: it is $+$ when $p \equiv 1 \pmod 4$ and $-$ when $p \equiv 3 \pmod 4$.

::: figure fig:cycl-quadratic-period {fig=a5-cycl-quadratic-period width=0.9}
The twelve roots $\zeta^a$, $\zeta = e^{2\pi i/13}$. The squares $a = 1, 3, 4, 9, 10, 12$ are dark and the others light. The sums of the two sets are real, since $-1$ is a square modulo 13, and they are the points $(-1 \pm \sqrt{13})/2$ on the real axis.
:::

::: pitfall pit:cycl-sqrt-p (The square root of p need not lie in Q(ζ_p))
$\mathbb{Q}(\zeta_7)$ contains $\sqrt{-7}$ but not $\sqrt 7$. Its only quadratic subfield is $\mathbb{Q}(\sqrt{-7})$, and $\sqrt 7 \notin \mathbb{Q}(\sqrt{-7})$. The field $\mathbb{Q}(\sqrt 7)$ lies in $\mathbb{Q}(\zeta_{28})$, since $\sqrt 7 = -i\sqrt{-7}$ up to sign and $i = \zeta_{28}^7$.
:::

::: corollary cor:cycl-quadratic-cyclotomic (Every quadratic field is cyclotomic) {lean="none: the proof is long and is left to a later pass"}
Let $d \neq 0, 1$ be a squarefree integer. Then $\mathbb{Q}(\sqrt d) \subseteq \mathbb{Q}(\zeta_{4\lvert d\rvert})$.
:::

::: proof
Write $\lvert d\rvert = 2^k p_1 \cdots p_r$ with $k \in \{0, 1\}$ and distinct odd primes $p_j$. Then $\sqrt d$ is, up to sign, a product of some of $i$, $\sqrt 2$ and the $\sqrt{p_j^*}$. Here $i = \zeta_4$, $\sqrt 2 = \zeta_8 + \zeta_8^{-1}$ is used only when $k = 1$, and $\sqrt{p_j^*} \in \mathbb{Q}(\zeta_{p_j})$. All of these lie in $\mathbb{Q}(\zeta_{4\lvert d\rvert})$, since $4, p_j$, and $8$ when $k = 1$, divide $4\lvert d\rvert$.
:::

## Abelian extensions

::: definition def:cycl-abelian-extension (Abelian extension)
A finite Galois extension $L/K$ is an **abelian extension** when its Galois group $\operatorname{Gal}(L/K)$ is abelian.
:::

::: lean def:cycl-abelian-extension
:::

Every subfield $E$ of $\mathbb{Q}(\zeta_n)$ is an abelian extension of $\mathbb{Q}$. Its group is a quotient of the abelian group $(\mathbb{Z}/n\mathbb{Z})^\times$ by part 3 of @thm:ftgt-fundamental. Quadratic fields, $\mathbb{Q}(\cos(2\pi/7))$, and the field $\mathbb{Q}(\xi_0)$ of degree 4 inside $\mathbb{Q}(\zeta_{17})$ are examples. The splitting field of $x^3 - 2$ is not abelian: its group is $S_3$ (@prop:ftgt-s3). So it lies in no cyclotomic field.

The converse is much harder. Kronecker stated it in 1853, Weber published a proof in 1886 that had gaps, and Hilbert gave the first complete proof in 1896. A proof needs the arithmetic of number fields, which is beyond this volume.

::: theorem thm:cycl-kronecker-weber (Kronecker-Weber theorem) {lean="none: the Kronecker-Weber theorem is not in Mathlib, and its proof is beyond this volume"}
Every finite abelian extension of $\mathbb{Q}$ is contained in a cyclotomic field $\mathbb{Q}(\zeta_n)$ for some $n$.
:::

The **Kronecker-Weber theorem** is stated here without proof. Over a field other than $\mathbb{Q}$ it fails. By the theory of Chapter 8, $\mathbb{Q}(i)(\sqrt[4]{2})$ is a cyclic extension of $\mathbb{Q}(i)$ of degree 4. It is not contained in any $\mathbb{Q}(i, \zeta_n)$, since $\mathbb{Q}(\sqrt[4]{2})$ is not Galois over $\mathbb{Q}$. Describing the abelian extensions of other fields is the subject of class field theory.

::: check chk:cycl-quadratic
1. Find $p^*$ for $p = 3, 5, 11, 13$, and the quadratic subfield of $\mathbb{Q}(\zeta_{11})$.
2. Find the least $n$ with $\sqrt{-5} \in \mathbb{Q}(\zeta_n)$, using @cor:cycl-quadratic-cyclotomic and @prop:cycl-compositum.
3. Is $\mathbb{Q}(\sqrt 2, \sqrt 3)$ an abelian extension of $\mathbb{Q}$? Find an $n$ with $\mathbb{Q}(\sqrt 2, \sqrt 3) \subseteq \mathbb{Q}(\zeta_n)$.
:::
