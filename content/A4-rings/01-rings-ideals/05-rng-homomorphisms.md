---
title: Ring homomorphisms
---

Reduction modulo $5$ sends each integer to its residue class, and it respects both operations: the residue of a sum is the sum of the residues, and the same holds for products. A3 called a map that respects one operation a [[group-homomorphism|homomorphism]]. A map between rings should respect both operations and the identity.

## The definition

::: definition def:rng-homomorphism (Ring homomorphism)
Let $R$ and $S$ be rings. A **ring homomorphism** is a map $\varphi : R \to S$ such that, for all $a, b \in R$,
$$ \varphi(a + b) = \varphi(a) + \varphi(b), \qquad \varphi(ab) = \varphi(a)\varphi(b), \qquad \varphi(1) = 1 . $$
:::

::: lean def:rng-homomorphism
:::

The first rule says that $\varphi$ is a homomorphism of the additive groups. So $\varphi(0) = 0$ and $\varphi(-a) = -\varphi(a)$ by A3 (@def:hom-homomorphism). The third rule does not follow from the other two. The map $\mathbb{Z} \to \mathbb{Z} \times \mathbb{Z}$, $a \mapsto (a, 0)$, respects sums and products, but it sends $1$ to $(1, 0)$, which is not the identity $(1, 1)$. We do not count it as a ring homomorphism.

A ring homomorphism sends units to units: if $ab = 1$, then $\varphi(a)\varphi(b) = \varphi(1) = 1$. So $\varphi$ restricts to a group homomorphism $R^{\times} \to S^{\times}$.

## Examples

::: example ex:rng-homomorphisms (Ring homomorphisms)
1. Reduction $\mathbb{Z} \to \mathbb{Z}/n$, $a \mapsto a \bmod n$, is a ring homomorphism, by @prop:pc-congruence-arithmetic. @fig:rng-reduction winds the line of integers around a circle of five points for $n = 5$.
2. Let $R$ be a commutative ring and let $c \in R$. Evaluation at $c$ is the map $R[x] \to R$, $f \mapsto f(c)$. It is a ring homomorphism, since $(f + g)(c) = f(c) + g(c)$ and $(fg)(c) = f(c)g(c)$. The second rule uses $ab = ba$ in $R$. @fig:rng-evaluation shows evaluation at $2$ on real polynomials.
3. Complex conjugation $\mathbb{C} \to \mathbb{C}$, $z \mapsto \bar z$, is a ring homomorphism: $\overline{z + w} = \bar z + \bar w$ and $\overline{zw} = \bar z \bar w$. It maps $\mathbb{Z}[i]$ to itself.
4. The inclusion $S \to R$ of a subring is a ring homomorphism.
5. The map $\mathbb{Z}[i] \to \mathbb{Z}/5$, $a + bi \mapsto a + 2b \bmod 5$, is a ring homomorphism. It respects sums. For products, $(a + bi)(c + di) = (ac - bd) + (ad + bc)i$ goes to $ac - bd + 2(ad + bc)$, and $(a + 2b)(c + 2d) = ac + 2(ad + bc) + 4bd$. The two agree modulo $5$, since $4bd \equiv -bd$. The reason is that $2^2 = 4 = -1$ in $\mathbb{Z}/5$, so $2$ plays the part of $i$.
6. The determinant $M_n(\mathbb{R}) \to \mathbb{R}$ respects products and the identity, but for $n \geq 2$ it does not respect sums: $\det(I_2 + I_2) = 4$ but $\det I_2 + \det I_2 = 2$. So it is not a ring homomorphism.
:::

::: figure fig:rng-reduction {fig=a4-rng-reduction width=0.55}
Reduction $\mathbb{Z} \to \mathbb{Z}/5$ as a winding. The integers $0, 1, \dots, 19$ lie on a spiral that turns once for every five integers. Each ray from the center carries one residue class to the point $\bar 0, \bar 1, \dots, \bar 4$ on the outer circle. The integers $0, 5, 10, 15$ on the upward ray all go to $\bar 0$, and they are the integers of the kernel in the picture.
:::

::: figure fig:rng-evaluation {fig=a4-rng-evaluation width=0.8}
Evaluation at $2$ on real polynomials. The thick curves are the graphs of $x - 2$, $x^2 - 4$ and $(x - 2)(x^2 - 1)$, and they all pass through the ringed point $(2, 0)$: these polynomials lie in the kernel. The thin curves of $x^2 + 1$ and $x$ meet the dashed line $x = 2$ at the heights $5$ and $2$, which are their images.
:::

## Homomorphisms from the integers

The integers have a special place among rings. For every ring $R$ there is exactly one way to send $\mathbb{Z}$ into $R$.

::: proposition prop:rng-from-z (The homomorphism from Z)
For every ring $R$, there is exactly one ring homomorphism $\mathbb{Z} \to R$. It sends $k$ to the multiple $k \cdot 1$ of the identity of $R$.
:::

::: proof
Let $\varphi : \mathbb{Z} \to R$ be a ring homomorphism. Then $\varphi(1) = 1$, so $\varphi(k) = \varphi(1 + \dots + 1) = k \cdot 1$ for $k \geq 1$, $\varphi(0) = 0$ and $\varphi(-k) = -(k \cdot 1)$. So there is at most one. Conversely, the map $k \mapsto k \cdot 1$ respects sums by the laws of multiples in the group $(R, +)$. It respects products, since $(j \cdot 1)(k \cdot 1) = jk \cdot (1 \cdot 1) = jk \cdot 1$ by the distributive laws, and it sends $1$ to $1$.
:::

::: lean prop:rng-from-z
:::

For $R = \mathbb{Z}/n$ this homomorphism is the reduction modulo $n$. For $R = M_2(\mathbb{R})$ it sends $k$ to the scalar matrix $kI_2$. Chapter 3 uses its kernel to define the characteristic of a ring.

## Kernel and image

::: definition def:rng-kernel (Kernel of a ring homomorphism)
The **kernel of a ring homomorphism** $\varphi : R \to S$ is the set $\ker \varphi = \{a \in R : \varphi(a) = 0\}$. Its image is $\operatorname{im} \varphi = \{\varphi(a) : a \in R\}$.
:::

::: lean def:rng-kernel
:::

The kernel is the kernel of $\varphi$ as a homomorphism of the additive groups (@def:hom-kernel). So $\varphi$ is one to one exactly when $\ker \varphi = \{0\}$, by @prop:hom-injective-kernel. The image is a subring of $S$: it contains $\varphi(1) = 1$, and $\varphi(a) - \varphi(b) = \varphi(a - b)$ and $\varphi(a)\varphi(b) = \varphi(ab)$ lie in it.

The kernel is not a subring, except when $S$ is the zero ring. It contains $1$ only if $\varphi(1) = 0$, that is, if $1 = 0$ in $S$. But the kernel has a stronger closure property, which the next section takes as a definition.

::: example ex:rng-kernels (Kernels)
1. The kernel of the reduction $\mathbb{Z} \to \mathbb{Z}/n$ is $n\mathbb{Z}$, the multiples of $n$. The image is all of $\mathbb{Z}/n$.
2. The kernel of evaluation at $2$ on $\mathbb{R}[x]$ contains $x - 2$, $x^2 - 4 = (x - 2)(x + 2)$ and every multiple $(x - 2)g$. Conversely, if $f(2) = 0$, then $x - 2$ divides $f$ by the factor theorem. So the kernel is the set of multiples of $x - 2$. The image is $\mathbb{R}$, since the constants go to themselves.
3. The kernel of complex conjugation is $\{0\}$, and its image is $\mathbb{C}$.
4. The kernel of the map $\mathbb{Z}[i] \to \mathbb{Z}/5$ of @ex:rng-homomorphisms contains $5$ and $2 - i$, and $(2 + i)(2 - i) = 5$. Chapter 2 shows that the kernel is the set of multiples of $2 - i$.
:::

## Isomorphisms

::: definition def:rng-isomorphism (Ring isomorphism)
A **ring isomorphism** is a ring homomorphism that is a bijection. Two rings $R$ and $S$ are **isomorphic rings** when there is a ring isomorphism $R \to S$, and then we write $R \cong S$.
:::

::: lean def:rng-isomorphism
:::

The inverse map of a ring isomorphism $\varphi$ is a ring isomorphism. Indeed, for $x = \varphi(a)$ and $y = \varphi(b)$ we have $\varphi(ab) = xy$, so $\varphi^{-1}(xy) = ab = \varphi^{-1}(x)\varphi^{-1}(y)$. Sums are the same. Isomorphic rings have the same structure: the same number of units, of zero divisors and of nilpotent elements, and the same ideals in the sense of the next section.

::: example ex:rng-isomorphisms (Isomorphic rings)
1. The map $\mathcal{P}(S) \to (\mathbb{Z}/2)^S$, $A \mapsto \chi_A$, of @sec:rng-examples is a ring isomorphism.
2. The map $a + bi \mapsto \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$ is a ring isomorphism from $\mathbb{C}$ onto a subring of $M_2(\mathbb{R})$. The product of two such matrices is the matrix of the product of the complex numbers.
3. The map $\mathbb{Z}/6 \to \mathbb{Z}/2 \times \mathbb{Z}/3$, $a \mapsto (a \bmod 2, a \bmod 3)$, is a ring homomorphism. It is one to one, since a number divisible by $2$ and by $3$ is divisible by $6$. Both rings have six elements, so it is a bijection, and $\mathbb{Z}/6 \cong \mathbb{Z}/2 \times \mathbb{Z}/3$.
4. $\mathbb{Z}/4$ and $\mathbb{Z}/2 \times \mathbb{Z}/2$ are not isomorphic. Both have four elements, but $\mathbb{Z}/4$ has the nonzero nilpotent $2$, and in $\mathbb{Z}/2 \times \mathbb{Z}/2$ every element satisfies $a^2 = a$.
:::

::: check chk:rng-homomorphisms
1. Is $\mathbb{Z} \to \mathbb{Z}$, $a \mapsto 2a$ a ring homomorphism? Is $\mathbb{Z}/6 \to \mathbb{Z}/3$, $a \mapsto a \bmod 3$?
2. Find the kernel and the image of evaluation at $0$ on $\mathbb{Z}[x]$.
3. Is there a ring homomorphism $\mathbb{Z}/6 \to \mathbb{Z}$?
4. Show that $\mathbb{Z}[i] \to \mathbb{Z}/5$, $a + bi \mapsto a + 3b \bmod 5$, is a ring homomorphism too.
:::
