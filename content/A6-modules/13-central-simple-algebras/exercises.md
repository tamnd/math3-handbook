---
title: Exercises
---

::: exercise exr:csa-arith {level=1}
Work in $(2, -3)_{\mathbb{Q}}$.

1. Compute $(1 + i)(j + ij)$ and $(j + ij)(1 + i)$.
2. Compute $N(1 + i)$, $N(j + ij)$ and the norms of the two products, and check $N(xy) = N(x)N(y)$.
3. Find the inverse of $1 + j$.
:::

::: exercise exr:csa-square-minus-one {level=1}
1. Find all $x \in \mathbb{H}$ with $x^2 = -1$.
2. The polynomial $t^2 + 1$ has at most two roots in a field. Why does part 1 not contradict this?
:::

::: exercise exr:csa-which-division {level=1}
Decide which of $(-1, 2)_{\mathbb{Q}}$, $(-1, -3)_{\mathbb{Q}}$ and $(3, -3)_{\mathbb{Q}}$ are division rings. For each one that is not, give a nonzero element of norm $0$.
:::

::: exercise exr:csa-compose-rotations {level=2}
Let $r_1$ be the rotation by $\pi/2$ about $i$, and $r_2$ the rotation by $\pi/2$ about $j$, as in @prop:csa-rotations. Find the axis and the angle of $r_2 \circ r_1$ with a product of two quaternions. Check the answer with the $3 \times 3$ matrices of $r_1$ and $r_2$.
:::

::: exercise exr:csa-iso-rules {level=2}
Let $a, b, c \in k$ be nonzero, with $1 + 1 \neq 0$ in $k$. Show the following isomorphisms with @lem:csa-quaternion-maps.

1. $(a, b)_k \cong (b, a)_k$.
2. $(a, b)_k \cong (a, -ab)_k$.
3. $(a, b)_k \cong (ac^2, b)_k$.
4. $(a, 1 - a)_k \cong M_2(k)$ for $a \neq 1$.
:::

::: exercise exr:csa-det-norm {level=2}
Let $\varphi : (-1, -1)_{\mathbb{F}_p} \to M_2(\mathbb{F}_p)$ be the isomorphism given by @eq:csa-fp-matrices.

1. Show that $\det \varphi(x) = N(x)$ for each $x$.
2. Deduce that $(-1, -1)_{\mathbb{F}_3}$ has exactly $33$ elements of norm $0$.
:::

::: exercise exr:csa-real-quaternions {level=2}
Let $a, b \in \mathbb{R}$ be nonzero. Show that $(a, b)_{\mathbb{R}} \cong \mathbb{H}$ when $a < 0$ and $b < 0$, and $(a, b)_{\mathbb{R}} \cong M_2(\mathbb{R})$ otherwise.
:::

::: exercise exr:csa-conjugate-fields {level=2}
Let
$$ A = \begin{bmatrix} 0 & 2 \\ 1 & 0 \end{bmatrix}, \qquad B = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix} $$
in $M_2(\mathbb{Q})$. Both square to $2$, so $\sqrt 2 \mapsto A$ and $\sqrt 2 \mapsto B$ are two maps $\mathbb{Q}(\sqrt 2) \to M_2(\mathbb{Q})$. Find an invertible $U$ with $UAU^{-1} = B$, as @thm:csa-skolem-noether promises. (Hint: compare the bases $e_1, Ae_1$ and $e_1, Be_1$ of $\mathbb{Q}^2$.)
:::

::: exercise exr:csa-no-embedding {level=2}
Subalgebras share the $1$ of the larger algebra.

1. Let $B \subseteq M_4(k)$ be the matrices $\begin{bmatrix} X & 0 \\ 0 & X \end{bmatrix}$ with $X \in M_2(k)$. Find $C_{M_4(k)}(B)$ and check @thm:csa-double-centralizer.
2. Show that $M_2(k)$ is not isomorphic to a subalgebra of $M_3(k)$.
3. Show that $\mathbb{H}$ is not isomorphic to a subalgebra of $M_2(\mathbb{R})$, and that it is isomorphic to a subalgebra of $M_4(\mathbb{R})$.
:::

::: exercise exr:csa-simple-needed {level=2}
1. Let $f, g : k \times k \to M_2(k)$ be $f(x, y) = \operatorname{diag}(x, y)$ and $g(x, y) = x \cdot 1$. Show that both are homomorphisms of algebras and that no unit $u$ gives $g = ufu^{-1}$. Which hypothesis of @thm:csa-skolem-noether fails?
2. Let $B = \{ \operatorname{diag}(x, x, y) \}$ in $M_3(k)$. Find $C_{M_3(k)}(B)$, and show that the dimension formula of @thm:csa-double-centralizer fails.
:::

::: exercise exr:csa-quadratic-subfields {level=2}
1. Let $c \in \mathbb{Q}$ be a nonsquare. Show that $\mathbb{Q}(\sqrt c)$ is isomorphic to a subfield $K$ of $M_2(\mathbb{Q})$ with $C(K) = K$. Deduce that $M_2(\mathbb{Q})$ has subfields of degree $2$ that are not isomorphic.
2. Show that $\mathbb{Q}(\sqrt c)$ is isomorphic to a subfield of $(-1, -1)_{\mathbb{Q}}$ only if $c < 0$, and find such subfields for $c = -1, -2, -3$.
:::

::: exercise exr:csa-count-zeros {level=3}
Let $p$ be an odd prime. Show that $x^2 + y^2 + 1 = 0$ has $p - 1$ solutions in $\mathbb{F}_p^2$ when $p \equiv 1 \pmod 4$, and $p + 1$ solutions when $p \equiv 3 \pmod 4$. (Hint: in the first case $-1 = s^2$, and $x^2 + y^2 = (x + sy)(x - sy)$. In the second case, take one solution and draw the lines through it.)
:::

::: exercise exr:csa-degree-two {level=3}
Let $1 + 1 \neq 0$ in $k$, and let $A$ be central simple over $k$ of dimension $4$. Show that $A \cong (a, b)_k$ for some $a, b$. (Hint: if $A$ is a division ring, take $x \notin k$, complete the square in its minimal polynomial to get $i$ with $i^2 = a$, and apply @thm:csa-skolem-noether to $i \mapsto -i$.)
:::

::: exercise exr:csa-tensor-quaternions {level=3}
Let $A = (a, b)_k$ with basis $1, i, j, ij$, and $A' = (a, b')_k$ with basis $1, i', j', i'j'$.

1. Show that $i \otimes 1$ and $j \otimes j'$ generate a subalgebra $B \cong (a, bb')_k$ of $A \otimes A'$.
2. Show that $1 \otimes j'$ and $i \otimes i'$ generate a subalgebra $B' \cong M_2(k)$ that commutes with $B$.
3. Deduce $A \otimes A' \cong (a, bb')_k \otimes M_2(k)$, so $[(a, b)_k][(a, b')_k] = [(a, bb')_k]$ in $\operatorname{Br}(k)$.
:::

::: exercise exr:csa-brauer1929 {level=4 source=brauer1929}
Brauer's paper of 1929 defines the group of classes of algebras and studies their splitting fields. Let $D$ be a central division algebra over $k$ of degree $n$, and let $K \supseteq k$ be a field with $[K : k] = m$ finite that splits $D$.

1. The isomorphism $D \otimes K \cong M_n(K)$ makes $V = K^n$ a left $D$-module. Show that $V$ is a free $D$-module, and deduce that $n$ divides $m$.
2. Let $m = n$. Show that $V \cong D$ as left $D$-modules. Use the action of $K$ on $V$ and $\operatorname{End}_D(D) \cong D^{\mathrm{op}}$ to show that $K$ is isomorphic to a maximal subfield of $D$.
:::

::: exercise exr:csa-cartan-brauer-hua {level=4}
Let $D$ be a division ring, and let $K \subseteq D$ be a division subring with $uKu^{-1} \subseteq K$ for each unit $u$ of $D$.

1. Let $a \in K$ and $b \notin K$. Put $a_1 = bab^{-1}$ and $a_2 = (1 + b)a(1 + b)^{-1}$. Show that $a - a_2 = (a_2 - a_1)b$, and deduce $ab = ba$.
2. Deduce that $K = D$ or $K$ lies in the center of $D$.
3. Find the division subrings of $\mathbb{H}$ with this property.
:::

::: exercise exr:csa-compute-split {level=2 compute=true}
For each odd prime $p < 50$, find the zero $(x, y)$ of $x^2 + y^2 + 1$ in $\mathbb{F}_p^2$ with the least $x$, and for that $x$ the least $y$. Write down the matrix $J$ of @eq:csa-fp-matrices, and check by a program that $i \mapsto I$, $j \mapsto J$ is multiplicative on the $16$ pairs of basis vectors. The function `Split` of `examples/A6/quaternion` with $a = b = -1$ does this. For which $p$ is $x = 0$, and why?
:::

::: exercise exr:csa-lean {level=2 lean=true}
In Mathlib, `littleWedderburn` is @thm:csa-little-wedderburn, as an instance that makes a finite division ring a field. Show that two elements of a finite division ring commute.

```lean
example (D : Type*) [DivisionRing D] [Finite D] (a b : D) : a * b = b * a := by
  sorry
```
:::
