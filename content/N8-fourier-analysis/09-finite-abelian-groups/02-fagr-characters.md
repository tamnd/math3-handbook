---
title: Characters
---

An abelian group is a set $G$ with an addition that is associative and commutative, a zero $0$, and a negative $-x$ of each $x$. A subgroup is a subset that contains $0$ and is closed under sums and negatives. In this chapter $G$ is always finite, with $|G|$ elements. Three examples matter most:

- $\mathbb{Z}/N\mathbb{Z}$, the residue classes modulo $N$ under addition (@def:residue-class);
- the product $G \times H$ of two groups, where the pairs $(x, y)$ are added in each place;
- $(\mathbb{Z}/q\mathbb{Z})^\times$, the classes modulo $q$ that have an inverse, under multiplication. For $q \ge 2$ they are the classes $a$ with $\gcd(a, q) = 1$ (@prop:inverse-mod-n). Here the operation is written as a product, the zero of the group is the class of $1$, and the negative of $a$ is $a^{-1}$.

A homomorphism is a map between groups that respects the two operations.

::: definition def:fagr-character (Character)
A **character of a finite abelian group** $G$ is a function $\chi : G \to \mathbb{C}$ with $|\chi(x)| = 1$ and
$$ \chi(x + y) = \chi(x) \chi(y) \quad \text{for all } x, y \in G . $$ {#eq:fagr-character}
:::

::: lean def:fagr-character
:::

So a [[finite-abelian-character|character]] is a homomorphism from $G$ to the numbers of modulus $1$ under multiplication. From @eq:fagr-character we get $\chi(0) = \chi(0)^2$, so $\chi(0) = 1$, and then $\chi(-x) = \chi(x)^{-1} = \overline{\chi(x)}$. The function with the value $1$ everywhere is a character. We write it $\chi_0$ and call it trivial.

For $x \in G$ the sums $x, 2x, 3x, \dots$ cannot all be different. If $jx = lx$ with $j < l$, then $(l - j)x = 0$. The least $m \ge 1$ with $mx = 0$ is the order of $x$. Then $\chi(x)^m = \chi(mx) = 1$, so the values of a character are roots of unity (@def:uni-root-of-unity).

::: proposition prop:fagr-cyclic-characters (Characters of $\mathbb{Z}/N\mathbb{Z}$)
For each $k \in \mathbb{Z}/N\mathbb{Z}$ the function
$$ \chi_k(j) = e^{2\pi i jk/N} $$ {#eq:fagr-cyclic}
is a character of $\mathbb{Z}/N\mathbb{Z}$. These $N$ characters are distinct, there are no others, and $\chi_k \chi_l = \chi_{k+l}$.
:::

::: proof
The value $e^{2\pi i jk/N}$ does not change when $j$ or $k$ changes by a multiple of $N$, so $\chi_k$ is a function on $\mathbb{Z}/N\mathbb{Z}$ that depends only on the class of $k$. The law of exponents gives @eq:fagr-character and $\chi_k \chi_l = \chi_{k+l}$. The values $\chi_k(1) = e^{2\pi i k/N}$ for $k = 0, \dots, N - 1$ are distinct, so the characters are distinct.

Let $\chi$ be any character and $z = \chi(1)$. Then $z^N = \chi(N) = \chi(0) = 1$. The $N$-th roots of unity are the numbers $e^{2\pi i k/N}$, so $z = e^{2\pi i k/N}$ for some $k$, and $\chi(j) = \chi(1)^j = e^{2\pi i jk/N} = \chi_k(j)$.
:::

::: lean prop:fagr-cyclic-characters
:::

The real parts of four characters of $\mathbb{Z}/16\mathbb{Z}$ are drawn in @fig:fagr-characters. A character with a large $k$ need not be a fast wave: $\chi_{13} = \chi_{-3} = \overline{\chi_3}$, and at the points $j$ its real part is that of $\chi_3$. The fastest wave is $\chi_8(j) = (-1)^j$.

::: figure fig:fagr-characters {fig=n8-fagr-characters width=1.0}
The numbers $\operatorname{Re} \chi_k(j) = \cos \frac{2\pi jk}{16}$ for $j = 0, \dots, 15$ and $k = 1, 3, 8, 13$, with the cosine curves through them. The curves for $k = 3$ and $k = 13$ differ, but their values at the sixteen points are the same.
:::

## Products of groups

::: proposition prop:fagr-product (Characters of a product) {lean="none: Mathlib has no description of the characters of a product of finite abelian groups"}
Let $G$ and $H$ be finite abelian groups. If $\chi$ and $\psi$ are characters of $G$ and $H$, then
$$ (\chi \otimes \psi)(x, y) = \chi(x) \psi(y) $$ {#eq:fagr-product}
is a character of $G \times H$. Every character of $G \times H$ has this form for exactly one pair $(\chi, \psi)$.
:::

::: proof
The product in @eq:fagr-product has modulus $1$, and it satisfies @eq:fagr-character because both factors do. Let $\eta$ be a character of $G \times H$. Then $\chi(x) = \eta(x, 0)$ and $\psi(y) = \eta(0, y)$ are characters of $G$ and $H$. Since $(x, y) = (x, 0) + (0, y)$, we get $\eta = \chi \otimes \psi$. The pair is unique, because $(\chi \otimes \psi)(x, 0) = \chi(x)$ and $(\chi \otimes \psi)(0, y) = \psi(y)$.
:::

::: example ex:fagr-two-four (The group $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/4\mathbb{Z}$)
By @prop:fagr-cyclic-characters the characters of $\mathbb{Z}/2\mathbb{Z}$ are $(-1)^{kx}$ and those of $\mathbb{Z}/4\mathbb{Z}$ are $i^{ly}$. So the group has the eight characters $(-1)^{kx} i^{ly}$ with $k \in \{0, 1\}$ and $l \in \{0, 1, 2, 3\}$. They are the rows of @fig:fagr-product. The table shows that this group differs from $\mathbb{Z}/8\mathbb{Z}$: all its characters have values among $1, i, -1, -i$, while $\chi_1$ on $\mathbb{Z}/8\mathbb{Z}$ takes the value $e^{2\pi i/8}$.
:::

::: figure fig:fagr-product {fig=n8-fagr-product width=0.95}
The characters of $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/4\mathbb{Z}$. The row $(k, l)$ has the values of $(-1)^{kx} i^{ly}$ at the eight elements $(x, y)$. In the lower half the right part is the left part with the opposite signs.
:::

## Orthogonality

For functions $f, g : G \to \mathbb{C}$ we use the inner product
$$ \langle f, g \rangle = \frac{1}{|G|} \sum_{x \in G} \overline{f(x)} \, g(x) , \qquad \lVert f \rVert_2^2 = \langle f, f \rangle . $$ {#eq:fagr-inner}
It is a mean over the group, as on the circle in Chapter 3.

::: theorem thm:fagr-orthogonality (Orthogonality of characters)
Let $\chi$ be a character of $G$. Then
$$ \frac{1}{|G|} \sum_{x \in G} \chi(x) = \begin{cases} 1 & \text{if } \chi = \chi_0 , \\ 0 & \text{otherwise.} \end{cases} $$ {#eq:fagr-sum-rule}
So the characters of $G$ are orthonormal: $\langle \chi, \chi \rangle = 1$, and $\langle \chi, \psi \rangle = 0$ for $\chi \ne \psi$.
:::

::: proof
For $\chi = \chi_0$ all terms are $1$. Otherwise there is $a \in G$ with $\chi(a) \ne 1$. When $x$ runs through $G$, so does $x + a$, because $x \mapsto x - a$ is the inverse map. So $S = \sum_x \chi(x)$ satisfies
$$ S = \sum_x \chi(x + a) = \chi(a) \sum_x \chi(x) = \chi(a) S , $$
and $(1 - \chi(a)) S = 0$ gives $S = 0$.

For two characters $\chi$ and $\psi$ the function $\overline{\chi} \psi$ is a character, and $\langle \chi, \psi \rangle$ is its mean. It is trivial exactly when $\psi(x) = \overline{\chi(x)}^{-1} = \chi(x)$ for all $x$.
:::

::: lean thm:fagr-orthogonality
:::

For $G = \mathbb{Z}/N\mathbb{Z}$ and $\chi = \chi_m$ the sum rule @eq:fagr-sum-rule reads $\sum_j \omega^{jm} = N$ if $N$ divides $m$, and $0$ otherwise, with $\omega = e^{2\pi i/N}$. This is the sum of powers of S23 (@prop:uni-power-sums), and the case $m = 1$ says, for $N \ge 2$, that the $N$-th roots of unity add up to zero (@thm:uni-sum-zero). S23 Chapter 10 said that this rule is the base of the discrete transform. The next section shows why.

::: check chk:fagr-characters
1. Why is $\chi(-x) = \overline{\chi(x)}$ for a character $\chi$?
2. How many characters does $\mathbb{Z}/3\mathbb{Z} \times \mathbb{Z}/3\mathbb{Z}$ have, and which values do they take?
3. What is the mean of $\overline{\chi_2} \chi_5$ over $\mathbb{Z}/8\mathbb{Z}$?
:::
