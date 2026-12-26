---
title: Lattices in number theory
---

## The geometry of numbers in T2 {#sec:latw-link-geometry link=T2}

This section links the chapter to T2, and the rest of the book does not depend on it. Section 10.2 stated Blichfeldt's lemma and Minkowski's theorem in words. T2 proves them and uses them in number theory. Here we compare the two books and run one of T2's uses through the algorithms of Section 10.3.

T2 calls a lattice in $\mathbb{R}^n$ a [[euclidean-lattice|Euclidean lattice]] (@def:geon-lattice), and writes its basis as the columns of a matrix $B$. The [[lattice-covolume|covolume]] $\operatorname{covol}(\Lambda) = \lvert \det B \rvert$ of @def:geon-covolume is the number that this chapter writes as $\det L$, with the basis in the rows. The two conventions differ by a transpose, which changes neither the lattice nor the absolute value of the determinant.

T2 proves [[blichfeldt-lemma|Blichfeldt's lemma]] (@lem:geon-blichfeldt) by the argument of @fig:latw-blichfeldt: cut the set into pieces by the cells of the lattice and move the pieces into one cell. It then proves [[minkowski-convex-body-theorem|Minkowski's convex body theorem]] (@thm:geon-minkowski) by applying the lemma to $\frac12 C$. For a compact set, the weak inequality $v(C) \ge 2^n \operatorname{covol}(\Lambda)$ is enough (@cor:geon-compact). The cube $\lvert x_i \rvert \le (\det L)^{1/n}$ is compact, convex and symmetric, with the volume $2^n \det L$. So @cor:geon-compact gives a nonzero lattice vector in it, of length at most $\sqrt n\, (\det L)^{1/n}$. This is @cor:latw-shortest, and @exr:latw-shortest asks for this proof.

T2 uses Minkowski's theorem for number theory. One of its uses is that every prime $p \equiv 1 \pmod 4$ is a sum of two squares (@prop:geon-squares). The proof makes a lattice of the same kind as the running lattice of this chapter. Let $r^2 \equiv -1 \pmod p$ and
$$ L_p = \{ (x, y) \in \mathbb{Z}^2 : y \equiv r x \pmod p \} , $$
with the basis $(1, r)$, $(0, p)$ and $\det L_p = p$. For $(x, y) \in L_p$, $x^2 + y^2 \equiv x^2 (1 + r^2) \equiv 0 \pmod p$. The disc $x^2 + y^2 < 2p$ has the area $2\pi p > 4p$, so it holds a nonzero point of $L_p$. Its squared length is a multiple of $p$ in $(0, 2p)$, so it is $p$.

The proof shows that the point exists but does not say how to find it. Section 10.3 does. Run @alg:latw-lll on $L_p$ with $\delta = 0.99$. By fact 2 of Section 10.3, $\lambda_1(L_p) \ge \min(\lvert b_1 \rvert, \lvert b_2^* \rvert)$. The exchange condition at the end gives $\lvert b_2^* \rvert^2 \ge (\delta - \mu_{21}^2) \lvert b_1 \rvert^2 \ge 0.74 \lvert b_1 \rvert^2$. So $\lvert b_1 \rvert^2 \le \lambda_1(L_p)^2/0.74 < 2p$, and the first vector of the output is a solution.

::: example ex:latw-two-squares (Two squares by lattice reduction)
Let $p = 29$ and $r = 12$, since $144 = 5 \cdot 29 - 1$. The basis is $b_1 = (1, 12)$, $b_2 = (0, 29)$. Then $\mu_{21} = 348/145 = 2.4$, so $b_2 := b_2 - 2 b_1 = (-2, 5)$. Now $\mu_{21} = 58/145 = 0.4$ and $\lvert b_2^* \rvert^2 = 29 - 0.16 \cdot 145 = 5.8$, which is less than $(0.99 - 0.16) \cdot 145$. So the vectors are swapped. With $b_1 = (-2, 5)$ and $b_2 = (1, 12)$, $\mu_{21} = 58/29 = 2$, so $b_2 := (5, 2)$. Now $\mu_{21} = 0$ and the algorithm stops. The output $(-2, 5)$, $(5, 2)$ is orthogonal, and $29 = 2^2 + 5^2$.
:::

For a large prime $p$ both steps are fast. A square root of $-1$ modulo $p$ is $a^{(p-1)/4} \bmod p$ for any $a$ that is not a square, and half of all $a$ are not squares. The number of steps of the reduction in the plane grows like $\log p$, as for Euclid's algorithm. For the first prime $p \equiv 1 \pmod 4$ above $10^{999}$, a short Python program found the two squares after $658$ reduction steps, in less than six seconds on a laptop. In two dimensions the geometry of numbers is constructive. In hundreds of dimensions the same question, to find the vector that Minkowski's theorem promises, is the problem on which the ciphers of this chapter rest.

T2 also ties Blichfeldt's lemma and Minkowski's theorem to Mathlib, which @exr:latw-lean uses for the running lattice.

::: check chk:latw-link-t2
1. Which number does T2 call $\operatorname{covol}(\Lambda)$ for the running lattice, and why does the transpose not change it?
2. For $p = 13$ and $r = 5$, find the shortest vector of $L_p$ and write $13$ as a sum of two squares.
3. Why does the argument with $\delta = 0.99$ fail if $\delta = \frac34$, so that only $\lvert b_1 \rvert^2 \le 2\lambda_1^2$ is known?
:::
