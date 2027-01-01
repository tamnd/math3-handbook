---
title: Nine numbers with a strange product
---

The field $\mathbb{F}_9$ is $\mathbb{F}_3[i]$ with $i^2 = -1 = 2$. Its elements are $x + y i$ with $x, y \in \mathbb{F}_3$. The group $\mathbb{F}_9^\times$ is cyclic of order $8$ by @prop:ffld-generators, and $1 + i$ generates it: $(1 + i)^2 = 2i$ and $(1 + i)^4 = (2i)^2 = 2$. So the nonzero squares are the even powers of $1 + i$, and there are four of them:
$$ \text{squares: } 1, \ 2, \ i, \ 2i ; \qquad \text{not squares: } 1 + i, \ 1 + 2i, \ 2 + i, \ 2 + 2i . $$ {#eq:ndpl-squares}
A product of two squares is a square, a square times a non-square is a non-square, and a product of two non-squares is a square, since even and odd exponents add in this way.

The map $b \mapsto b^3$ is the Frobenius map of $\mathbb{F}_9$. It is an automorphism, it is the identity on $\mathbb{F}_3$, and $i^3 = -i$. So $(x + y i)^3 = x - y i$. We write $\bar b = b^3$ and call it the conjugate of $b$. Then $b \bar b = x^2 + y^2$ lies in $\mathbb{F}_3$, and $\bar{\bar b} = b^9 = b$.

## The new product

::: definition def:ndpl-nine (The near-field of order nine) {lean="none: Mathlib has GaloisField 3 2, but no product that depends on the square class"}
On the set $\mathbb{F}_9$ keep the sum, and define
$$ a \circ b = \begin{cases} a b & \text{if } a = 0 \text{ or } a \text{ is a square}, \\ a b^3 & \text{if } a \text{ is not a square}. \end{cases} $$ {#eq:ndpl-nine}
:::

The element $0$ is a case of its own: it is not called a square here, and $0 \circ b = 0$. The rule looks at the left factor only. For $a \in \{1, 2, i, 2i\}$ the new product is the old one. For the other four elements it conjugates the right factor first.

::: example ex:ndpl-nine-table (The table of the new product)
The rows are the left factors $a$, and the columns are the right factors $b$. The products with $0$ are $0$. The first four rows agree with the table of $\mathbb{F}_9$.

| $a \circ b$ | $1$ | $2$ | $i$ | $2i$ | $1{+}i$ | $1{+}2i$ | $2{+}i$ | $2{+}2i$ |
|---|---|---|---|---|---|---|---|---|
| $1$ | $1$ | $2$ | $i$ | $2i$ | $1{+}i$ | $1{+}2i$ | $2{+}i$ | $2{+}2i$ |
| $2$ | $2$ | $1$ | $2i$ | $i$ | $2{+}2i$ | $2{+}i$ | $1{+}2i$ | $1{+}i$ |
| $i$ | $i$ | $2i$ | $2$ | $1$ | $2{+}i$ | $1{+}i$ | $2{+}2i$ | $1{+}2i$ |
| $2i$ | $2i$ | $i$ | $1$ | $2$ | $1{+}2i$ | $2{+}2i$ | $1{+}i$ | $2{+}i$ |
| $1{+}i$ | $1{+}i$ | $2{+}2i$ | $1{+}2i$ | $2{+}i$ | $2$ | $2i$ | $i$ | $1$ |
| $1{+}2i$ | $1{+}2i$ | $2{+}i$ | $2{+}2i$ | $1{+}i$ | $i$ | $2$ | $1$ | $2i$ |
| $2{+}i$ | $2{+}i$ | $1{+}2i$ | $1{+}i$ | $2{+}2i$ | $2i$ | $1$ | $2$ | $i$ |
| $2{+}2i$ | $2{+}2i$ | $1{+}i$ | $2{+}i$ | $1{+}2i$ | $1$ | $i$ | $2i$ | $2$ |

For example $(1 + i) \circ i = (1 + i)(-i) = 1 + 2i$, but $i \circ (1 + i) = i(1 + i) = 2 + i$. So the product does not commute. Each row and each column contains each nonzero element once. The program `examples/G25/ternary` computes the table and checks all laws below for all triples.
:::

Which laws survive? We write $\varphi_a$ for the identity map of $\mathbb{F}_9$ if $a = 0$ or $a$ is a square, and for the Frobenius map if $a$ is not a square. Then $a \circ b = a \, \varphi_a(b)$ for all $a$ and $b$, and each $\varphi_a$ is an automorphism of the field.

1. *Units and zero.* $1 \circ b = b$, $0 \circ b = 0$, and $b \circ 1 = b$, $b \circ 0 = 0$, since $\varphi_b$ fixes $0$ and $1$.
2. *The left distributive law.* $a \circ (b + c) = a \circ b + a \circ c$, since $\varphi_a$ is additive.
3. *Associativity.* First, $a \circ b$ has the same square class as $a b$. This is clear if $\varphi_a$ is the identity. Otherwise $a b^3 = (a b) \cdot b^2$, and $b^2$ is a square, so $a b^3$ is a square exactly when $a b$ is one. So for $a, b \ne 0$ the element $a \circ b$ is a square exactly when $a$ and $b$ are both squares or both non-squares. In each of the four cases $\varphi_{a \circ b} = \varphi_a \varphi_b$: for two non-squares both sides are the identity, since the Frobenius map has order $2$. For $a, b \ne 0$ we get
$$ (a \circ b) \circ c = a \varphi_a(b) \cdot \varphi_a \varphi_b(c) = a \, \varphi_a\bigl(b \varphi_b(c)\bigr) = a \circ (b \circ c) , $$ {#eq:ndpl-nine-assoc}
since $\varphi_a$ is multiplicative. If $a = 0$ or $b = 0$, both sides are $0$.
4. *Division.* Let $a \ne 0$. The equation $a \circ x = c$ has the one solution $x = \varphi_a^{-1}(a^{-1} c)$. The equation $x \circ a = c$ also has exactly one solution. The map $x \mapsto x \circ a$ is injective: if $x \circ a = y \circ a \ne 0$, then $x a$ and $y a$ have the same square class by step 3, so $x$ and $y$ have the same class, so $\varphi_x = \varphi_y$ and $x = y$. An injective map of a finite set to itself is onto.
5. *The right distributive law fails.* With $a = 1$, $b = 2 + i$ and $c = 2 + i$ we get $(a + b) \circ c = i \circ (2 + i) = 2 + 2i$. But $a \circ c + b \circ c = (2 + i) + (2 + i)(2 + 2i) = (2 + i) + 2 = 1 + i$.

So the nonzero elements form a group under $\circ$, and the sum and the product obey all laws of a division ring except one. The elements of $\mathbb{F}_3$ behave better: for $a \in \mathbb{F}_3$ and each $x$ we have $a \circ x = x \circ a = a x$, since $a$ is a square and $a^3 = a$. Section 6.6 proves all this for each odd $q$ in place of $3$ (@prop:ndpl-near-field).

The proof of step 3 shows what the rule needs. The map $b \mapsto b^3$ is a field automorphism of order $2$, and $a b^3$ has the square class of $a b$. Without the second property the maps $\varphi_a$ would not compose as the square classes multiply.

## A plane with 91 points

The sum and the new product give a plane in the same way as a field does.

- The points are the pairs $(x, y) \in \mathbb{F}_9^2$, the points $(m)$ for $m \in \mathbb{F}_9$, and one more point $(\infty)$.
- The lines are the sets $[m, b] = \{ (x, m \circ x + b) : x \in \mathbb{F}_9 \} \cup \{ (m) \}$, the sets $[c] = \{ (c, y) : y \in \mathbb{F}_9 \} \cup \{ (\infty) \}$, and the line at infinity $l_\infty = \{ (m) : m \in \mathbb{F}_9 \} \cup \{ (\infty) \}$.

There are $81 + 9 + 1 = 91$ points and $91$ lines, and each line has $10$ points. Here is why two points $(x, y)$ and $(x', y')$ with $x \ne x'$ lie on exactly one line. The line $[m, b]$ contains both if and only if $m \circ x + b = y$ and $m \circ x' + b = y'$. By the left distributive law $m \circ x = m \circ (x - x') + m \circ x'$, so the two equations say $m \circ (x - x') = y - y'$ and $b = y - m \circ x$. By step 4 there is exactly one $m$, and then one $b$. Section 6.3 checks all other cases for each such product (@thm:ndpl-quasifield), and the program checks P1 to P3 for this plane.

We write $m \circ x + b$ for $(m \circ x) + b$. The slope stands on the left of $x$. If we had put it on the right, the argument above would need $x \circ m - x' \circ m = (x - x') \circ m$. This is the right distributive law, and it fails.

## The figure that does not close

The program `examples/G25/ternary` searches for two triangles in perspective whose sides meet in three points not on one line. It finds one with the centre at the origin.

::: example ex:ndpl-nine-figure (An open figure of Desargues)
Let $C = (0, 0)$, and let
$$ A_0 = (1, 0), \quad A_1 = (1, 1), \quad A_2 = (2, 1), \qquad B_0 = (2, 0), \quad B_1 = (2 + i, 2 + i), \quad B_2 = (2 + i, 1 + 2i) . $$ {#eq:ndpl-nine-points}
The lines through $C$ are $[0, 0]$, $[1, 0]$ and $[2, 0]$, with the equations $y = 0$, $y = x$ and $y = 2x$. The first contains $A_0$ and $B_0$, the second $A_1$ and $B_1$, and the third $A_2$ and $B_2$, since $2 \cdot 2 = 1$ and $2(2 + i) = 1 + 2i$. So the triangles are in perspective from $C$.

Now the sides. The slopes $2 + 2i$ and $1 + i$ are not squares, so on these lines $m \circ x = m \bar x$.

- $A_0 A_1$ is $[1]$, the line $x = 1$. $B_0 B_1$ is $[2 + 2i, 2 + 2i]$: at $x = 2$ we get $(2 + 2i) \cdot 2 + 2 + 2i = 0$, and at $x = 2 + i$ we get $(2 + 2i)(2 + 2i) + 2 + 2i = 2 + i$. They meet in $X = (1, 1 + i)$.
- $A_1 A_2$ is $[0, 1]$, the line $y = 1$. $B_1 B_2$ is $[2 + i]$. They meet in $Y = (2 + i, 1)$.
- $A_0 A_2$ is $[1, 2]$, the line $y = x + 2$. $B_0 B_2$ is $[1 + i, 1 + i]$: at $x = 2$ we get $(1 + i) \cdot 2 + 1 + i = 0$, and at $x = 2 + i$ we get $(1 + i)(2 + 2i) + 1 + i = 1 + 2i$. They meet in $Z = (1 + i, i)$, since $(1 + i) + 2 = i$ and $(1 + i)(1 + 2i) + 1 + i = i$.

The line through $X$ and $Z$ is $[i, 1]$, the line $y = i x + 1$, since $i$ is a square: $i \cdot 1 + 1 = 1 + i$ and $i (1 + i) + 1 = i$. At $x = 2 + i$ it has the point $(2 + i, 2i)$, not $Y = (2 + i, 1)$. So $X$, $Y$ and $Z$ do not lie on one line.
:::

@fig:ndpl-nine shows this figure as a scheme. By @thm:dsrg-desargues the figure closes in each plane over a division ring. So our plane is not isomorphic to $\mathbf{P}^2(\mathbb{F}_9)$, and by @thm:dsrg-coordinates it is not the plane over any division ring. The new product has lost exactly one law of a division ring, and this was enough.

The rest of the chapter explains the example. Section 6.2 gives each plane coordinates. Section 6.3 shows that the left distributive law gives all translations, and that the right distributive law is what the figure of Desargues needs.

::: check chk:ndpl-opening
1. Compute $(1 + 2i) \circ (2 + i)$ and $(2 + i) \circ (1 + 2i)$ with @eq:ndpl-nine, and compare with the table.
2. Show that $2 \circ x = x \circ 2$ for each $x$, and find an element $a$ with $a \circ i \ne i \circ a$.
3. Find the line through $(0, 0)$ and $(1 + i, 1)$.
:::
