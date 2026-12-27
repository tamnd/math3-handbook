---
title: One automorphism without fixed points
---

Now we forget most of $H$. What does one element $h \ne 1$ of the complement say about the kernel? It acts on $N$ as an automorphism that fixes only the element 1.

::: definition def:frbg-fixed-point-free (Fixed-point-free automorphism) {lean="none: Mathlib has it as MonoidHom.FixedPointFree"}
Let $G$ be a group. An automorphism $\alpha$ of $G$ is a **fixed-point-free automorphism** if 1 is the only element $x \in G$ with $\alpha(x) = x$.
:::

So each complement element other than 1 gives a fixed-point-free automorphism of $N$ (@prop:frbg-descriptions). Conversely let $\alpha$ be a fixed-point-free automorphism of a finite group $G \ne 1$, and let its order be a prime $r$. Then all powers $\alpha^k \ne 1$ are fixed-point-free as well, because $\alpha$ is a power of each of them. So $G \rtimes \langle \alpha \rangle$ is a Frobenius group with the kernel $G$.

If the order of $\alpha$ is not prime, this can fail.

::: example ex:frbg-order-four (A power with fixed points)
On $\mathbb{Z}/5 \times \mathbb{Z}/3$ let $\alpha(x, y) = (2x, -y)$. If $\alpha(x, y) = (x, y)$, then $x = 0$ and $2y = 0$, so $y = 0$. Thus $\alpha$ is fixed-point-free, and its order is 4. But $\alpha^2(x, y) = (4x, y)$ fixes the three elements $(0, y)$. So $(\mathbb{Z}/5 \times \mathbb{Z}/3) \rtimes \langle \alpha \rangle$ is not a Frobenius group with the complement $\langle \alpha \rangle$.
:::

## Four consequences

The next proposition collects what we need. All parts follow from the first one, which is a count.

::: proposition prop:frbg-automorphism (Fixed-point-free automorphisms of finite groups) {lean="none: Mathlib has parts 1 and 4, the first one as MonoidHom.FixedPointFree.commutatorMap_surjective"}
Let $\alpha$ be a fixed-point-free automorphism of a finite group $G$.

1. The map $x \mapsto x^{-1}\alpha(x)$ from $G$ to $G$ is bijective.
2. For each prime $p$ there is exactly one Sylow $p$-subgroup $P$ of $G$ with $\alpha(P) = P$.
3. If $M$ is a normal subgroup of $G$ with $\alpha(M) = M$, then $\alpha$ induces a fixed-point-free automorphism of $G/M$.
4. If $\alpha^n = 1$ for some $n \ge 1$, then $x\,\alpha(x)\,\alpha^2(x) \cdots \alpha^{n-1}(x) = 1$ for all $x \in G$.
:::

::: proof
*Part 1.* Suppose $x^{-1}\alpha(x) = y^{-1}\alpha(y)$. Then $yx^{-1} = \alpha(y)\alpha(x)^{-1} = \alpha(yx^{-1})$. So $yx^{-1} = 1$ and $x = y$. The map is injective, and $G$ is finite.

*Part 2, existence.* Let $Q$ be a Sylow $p$-subgroup. Then $\alpha(Q)$ is one too, so $\alpha(Q) = gQg^{-1}$ for some $g \in G$ (@thm:syl-second). By Part 1 there is an $x \in G$ with $x^{-1}\alpha(x) = g^{-1}$, that is, $\alpha(x) = xg^{-1}$. Put $P = xQx^{-1}$. Then
$$
\alpha(P) = \alpha(x)\,\alpha(Q)\,\alpha(x)^{-1} = xg^{-1} \cdot gQg^{-1} \cdot gx^{-1} = P .
$$

*Part 2, uniqueness.* Let $P$ and $gPg^{-1}$ both be mapped to themselves. Then $gPg^{-1} = \alpha(g)P\alpha(g)^{-1}$, so $g^{-1}\alpha(g)$ lies in $L = N_G(P)$. The automorphism $\alpha$ maps $L$ to itself, and its restriction to $L$ is fixed-point-free. By Part 1 for the group $L$ there is a $y \in L$ with $y^{-1}\alpha(y) = g^{-1}\alpha(g)$. By Part 1 for $G$ we get $g = y \in L$. Hence $gPg^{-1} = P$.

*Part 3.* Suppose that $\alpha(x)M = xM$. Then $x^{-1}\alpha(x) \in M$. By Part 1 for the group $M$ there is a $y \in M$ with $y^{-1}\alpha(y) = x^{-1}\alpha(x)$. By Part 1 for $G$ we get $x = y$. So $xM = M$.

*Part 4.* Write $x = y^{-1}\alpha(y)$ by Part 1. Then the product is
$$
y^{-1}\alpha(y) \cdot \alpha(y)^{-1}\alpha^2(y) \cdots \alpha^{n-1}(y)^{-1}\alpha^n(y) = y^{-1}\alpha^n(y) = 1 .
$$
:::

Part 2 needs no assumption on the order of $\alpha$. For a coprime action, @thm:schz-coprime-action also gives a Sylow subgroup that is mapped to itself. Here we get exactly one, and the proof is short.

An inner automorphism is never fixed-point-free if $G \ne 1$. Conjugation by $g$ fixes $g$, and conjugation by 1 fixes everything. So $S_3$ has no fixed-point-free automorphism, since all its automorphisms are inner. The same argument works for each group $G \ne 1$ without outer automorphisms.

## Order two

::: proposition prop:frbg-order-two (Fixed-point-free automorphisms of order two) {lean="none: Mathlib has it as MonoidHom.FixedPointFree.coe_eq_inv_of_sq_eq_one and commute_all_of_involutive"}
Let $\alpha$ be a fixed-point-free automorphism of a finite group $G$ with $\alpha^2 = 1$. Then $\alpha(x) = x^{-1}$ for all $x \in G$. The group $G$ is abelian, and its order is odd.
:::

::: proof
By part 4 of @prop:frbg-automorphism with $n = 2$ we have $x\,\alpha(x) = 1$, so $\alpha(x) = x^{-1}$. Since $\alpha$ is a homomorphism, $y^{-1}x^{-1} = (xy)^{-1} = \alpha(xy) = x^{-1}y^{-1}$ for all $x, y$. So $G$ is abelian. If $|G|$ were even, there would be an element $x$ of order 2. It satisfies $x^{-1} = x$, so $\alpha$ would fix it.
:::

@fig:frbg-inversion shows the case $G = \mathbb{Z}/9$. The proposition gives again the main part of @prop:frbg-even.

::: figure fig:frbg-inversion {fig=a15-frbg-inversion width=0.85}
The automorphism $\alpha(x) = -x$ of $\mathbb{Z}/9$. Left: it exchanges the elements in four pairs and fixes only 0. Right: the map $x \mapsto \alpha(x) - x = -2x$ is bijective. Its arrows form the cycle $1 \to 7 \to 4 \to 1$, the cycle $2 \to 5 \to 8 \to 2$ and loops at 0, 3 and 6.
:::

Finiteness is necessary here. Let $F$ be the free group on $a$ and $b$, and let $\alpha$ exchange $a$ and $b$. A reduced word other than 1 is mapped to a different reduced word, because the first letter changes. So $\alpha$ is fixed-point-free of order 2, but $F$ is not abelian. The element $a$ is not of the form $x^{-1}\alpha(x)$. Indeed, the sum of all exponents in $x^{-1}\alpha(x)$ is 0.

## Order three

For automorphisms of order 3 the group need not be abelian.

::: example ex:frbg-heisenberg (A kernel that is not abelian)
Let $G$ be the set of all triples of elements of $\mathbb{F}_7$ with the product
$$
(a, b, c)(a', b', c') = (a + a', \, b + b', \, c + c' + ab') .
$$
This is the group of the upper triangular $3 \times 3$ matrices with 1 on the diagonal, of order $7^3 = 343$. It is not abelian: $(1, 0, 0)(0, 1, 0) = (1, 1, 1)$ and $(0, 1, 0)(1, 0, 0) = (1, 1, 0)$. Let
$$
\alpha(a, b, c) = (2a, 2b, 4c) .
$$
The third entry of $\alpha(a, b, c)\,\alpha(a', b', c')$ is $4c + 4c' + 2a \cdot 2b'$, which is 4 times the third entry of the product. So $\alpha$ is an automorphism. The numbers 2 and 4 have order 3 modulo 7, and so $\alpha$ has order 3. The equations $2a = a$, $2b = b$ and $4c = c$ have only the solution 0. So $\alpha$ is fixed-point-free, and $G \rtimes \langle \alpha \rangle$ is a Frobenius group of order $343 \cdot 3 = 1029$. Its kernel $G$ is not abelian.
:::

The group $G$ of this example has nilpotency class 2. A fixed-point-free automorphism of order 3 never allows a larger class (@exr:frbg-order-three). Which groups have a fixed-point-free automorphism of prime order at all? The next section gives the answer of Thompson.

::: check chk:frbg-automorphisms
1. For which $n \ge 2$ does $\mathbb{Z}/n$ have a fixed-point-free automorphism?
2. Find all fixed-point-free automorphisms of $\mathbb{Z}/2 \times \mathbb{Z}/2$.
3. Let $\alpha$ be a fixed-point-free automorphism of order 5 of a finite group $G$. Which remainder does $|G|$ have modulo 5?
:::
