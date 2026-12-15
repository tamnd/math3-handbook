---
title: Exercises
---

::: exercise exr:grp-fill-tables {level=1}
Write the Cayley table of each group, and find the inverse of each element.

1. $\mathbb{Z}/3$ under addition.
2. $U(10) = \{1, 3, 7, 9\}$ under multiplication modulo 10.
3. $\{1, -1, i, -i\}$ under the multiplication of complex numbers.
:::

::: exercise exr:grp-test-axioms {level=1}
Which of these are groups? For each one that is not, name an axiom that fails.

1. $\mathbb{Z}$ under subtraction.
2. The positive rational numbers under multiplication.
3. The odd integers under addition.
4. $\{0, 1, 2, 3\}$ under multiplication modulo 4.
5. The real numbers other than $-1$, with the operation $a * b = a + b + ab$.
:::

::: exercise exr:grp-orders-small {level=1}
1. Find the order of each element of $\mathbb{Z}/8$.
2. Find the order of each element of $U(10)$. Is there an element whose powers give all of $U(10)$?
:::

::: exercise exr:grp-permutation-products {level=1}
In $S_4$ let $\sigma = (1\ 2\ 3)$ and $\tau = (2\ 4)$. Compute $\sigma\tau$, $\tau\sigma$, $\sigma^{-1}$ and $(\sigma\tau)^{-1}$ in cycle notation. Check that $(\sigma\tau)^{-1} = \tau^{-1}\sigma^{-1}$.
:::

::: exercise exr:grp-roots-of-unity {level=1}
Let $\zeta = \cos(2\pi/6) + i \sin(2\pi/6)$.

1. Write $\zeta^k$ for $k = 0, 1, \dots, 5$ in the form $a + bi$.
2. Find the order of each $\zeta^k$ in $\mathbb{C}^\times$.
3. Show that $\{1, \zeta^2, \zeta^4\}$ is a group under multiplication.
:::

::: exercise exr:grp-table-d4 {level=2}
Write the Cayley table of $D_4$, with the elements in the order $e, r, r^2, r^3, s, rs, r^2 s, r^3 s$. Use the rules of @eq:grp-dihedral-products and do not draw squares. Then find the order of each element.
:::

::: exercise exr:grp-order-of-power {level=2}
1. Let $g$ have order 18. Find the orders of $g^4$, $g^6$, $g^9$ and $g^{10}$.
2. Show that $g$ and $g^{-1}$ have the same order, for every element $g$ of a group.
3. Show that $g$ and $hgh^{-1}$ have the same order, for all elements $g$ and $h$ of a group.
:::

::: exercise exr:grp-exponent-two {level=2}
Let $G$ be a group in which $g^2 = e$ for every $g$. Show that $G$ is abelian. Give an example of such a group with four elements.
:::

::: exercise exr:grp-square-of-product {level=2}
Show that a group $G$ is abelian exactly when $(ab)^2 = a^2 b^2$ for all $a$ and $b$ in $G$.
:::

::: exercise exr:grp-units-isomorphic {level=2}
1. Show that $U(10)$ is isomorphic to $\mathbb{Z}/4$. Give the isomorphism.
2. Show that $U(8)$ is isomorphic to $U(12)$. Give the isomorphism.
3. Show that $U(16)$ is not isomorphic to $\mathbb{Z}/8$.
:::

::: exercise exr:grp-dihedral-reflections {level=2}
Let $n \geq 3$.

1. Show that every element $r^k s$ has order 2.
2. Show that the product of two reflections is a turn: $(r^a s)(r^b s) = r^{a-b}$.
3. Show that every element of $D_n$ is a product of the two reflections $s$ and $rs$.
:::

::: exercise exr:grp-closure-compute {level=2 compute=true}
Use the packages `perm` and `cayley` of @alg:grp-closure.

1. Find all products of $(1\ 2\ 3\ 4)$ and $(1\ 2)$ in $S_4$. How many are there? Count the elements of each order.
2. Do the same for $(1\ 2\ 3\ 4)$ and $(1\ 3)$. Which group do you find?
3. Find the products of $(1\ 2\ 3)$ and $(1\ 2)(3\ 4)$. How many are there?
:::

::: exercise exr:grp-cancellation-group {level=3}
Let $G$ be a finite set with an associative operation that has both cancellation laws: $ab = ac$ implies $b = c$, and $ba = ca$ implies $b = c$.

1. Show that $G$ is a group, if it is not empty.
2. Show by an example that this fails for infinite sets.
:::

::: exercise exr:grp-cube-rotations {level=3}
A rotation of a cube is a symmetry of the cube that is a turn about an axis through its centre.

1. Show that the cube has 24 rotations. Count the positions of one face and then the turns about its axis.
2. Sort the rotations by their axes: through the centres of two opposite faces, through two opposite corners, and through the midpoints of two opposite edges. Find the order of each rotation.
3. Compare the numbers of elements of each order with your answer to @exr:grp-closure-compute.
:::

::: exercise exr:grp-bracketings {level=3}
A product $abcd$ of four factors can be bracketed in five ways, such as $((ab)c)d$ and $a(b(cd))$. Let $b_n$ be the number of ways to bracket a product of $n$ factors, with $b_1 = b_2 = 1$.

1. Show that $b_n = b_1 b_{n-1} + b_2 b_{n-2} + \dots + b_{n-1} b_1$ for $n \geq 2$. Use the last product of a bracketing, as in the proof of @prop:grp-general-associativity.
2. Find $b_5$ and $b_6$.
:::

::: exercise exr:grp-gl2-f2 {level=3}
Let $\mathbb{F}_2 = \{0, 1\}$ be the field with two elements.

1. Show that $\mathrm{GL}_2(\mathbb{F}_2)$ has six elements, and list them.
2. Each matrix $A$ in $\mathrm{GL}_2(\mathbb{F}_2)$ permutes the three nonzero vectors $(1, 0)$, $(0, 1)$ and $(1, 1)$ of $\mathbb{F}_2^2$. Show that this gives an isomorphism from $\mathrm{GL}_2(\mathbb{F}_2)$ to $S_3$.
:::

::: exercise exr:grp-cayley-1854 {level=4 source=cayley1854}
Cayley's first paper on groups states that a group of order 4 has one of two tables, and so does a group of order 6. Prove both claims, without Lagrange's theorem.

1. Let $G$ have order 4. Show that no element has order 3. Then show that $G \cong \mathbb{Z}/4$ or $G \cong V_4$.
2. Let $G$ have order 6. Show that no element has order 4 or 5, and then that $G$ has an element of order 3 or of order 6. Use @exr:grp-exponent-two to rule out the case that $g^2 = e$ for all $g$.
3. Let $a$ have order 3 and $b \notin \{e, a, a^2\}$. Show that $G = \{e, a, a^2, b, ab, a^2 b\}$, that $b^2 = e$ or $G$ is cyclic, and that $ba = ab$ or $ba = a^2 b$. Conclude that $G \cong \mathbb{Z}/6$ or $G \cong S_3$.
:::
