---
title: Chain complexes
---

The torus of @sec:shom-examples gave a sequence of free abelian groups, one for each dimension, and a boundary map from each to the next lower one. Two boundaries in a row gave zero. This section studies such sequences as algebra, apart from any space. Their homology is a quotient of a kernel by an image, and for finitely generated free groups it is read from the Smith normal forms of integer matrices.

## Complexes and their homology

::: definition def:shom-chain-complex (Chain complex)
A **chain complex of abelian groups** $C$ is a family of abelian groups $C_n$, one for each $n \in \mathbb{Z}$, with homomorphisms $\partial_n \colon C_n \to C_{n-1}$ such that
$$ \partial_{n-1} \circ \partial_n = 0 \qquad \text{for each } n . $$ {#eq:shom-dd-zero}
The map $\partial_n$ is the **boundary homomorphism** of degree $n$. The elements of $Z_n(C) = \ker \partial_n$ are the $n$-cycles, and the elements of $B_n(C) = \operatorname{im} \partial_{n+1}$ are the $n$-boundaries. The **homology group** of degree $n$ is the quotient
$$ H_n(C) = Z_n(C) / B_n(C) . $$
:::

::: lean def:shom-chain-complex
:::

The condition @eq:shom-dd-zero says that $B_n(C) \subseteq Z_n(C)$, so the quotient is defined. Two cycles in the same class are homologous: they differ by a boundary. We often drop the index and write $\partial \partial = 0$. In all our examples $C_n = 0$ for $n < 0$, and in the finite examples also for large $n$. We write such a complex as a row of maps from left to right,
$$ \cdots \to C_2 \xrightarrow{\partial_2} C_1 \xrightarrow{\partial_1} C_0 \to 0 . $$

A complex is exact at $C_n$ when $\ker \partial_n = \operatorname{im} \partial_{n+1}$, in the sense of @def:quo-exact-sequence. So $H_n(C) = 0$ says that $C$ is exact at $C_n$, and the homology measures how far the complex is from exact.

For example, let $C_1 = C_0 = \mathbb{Z}$ with $\partial_1$ the multiplication by $2$, and let all other groups be $0$. Then $Z_1 = \ker \partial_1 = 0$, $Z_0 = \mathbb{Z}$ and $B_0 = 2 \mathbb{Z}$. So $H_1(C) = 0$ and $H_0(C) = \mathbb{Z}/2$. A free complex can have homology with torsion, and this happens for $\mathbb{R}P^2$ in @sec:shom-simplicial.

## Chain maps

::: definition def:shom-chain-map (Chain map)
Let $C$ and $D$ be chain complexes. A **chain map** $f \colon C \to D$ is a family of homomorphisms $f_n \colon C_n \to D_n$ with
$$ \partial_n \circ f_n = f_{n-1} \circ \partial_n \qquad \text{for each } n . $$
:::

::: lean def:shom-chain-map
:::

The square of maps from $C_n$ to $D_{n-1}$ commutes: we can apply $f$ and then the boundary of $D$, or the boundary of $C$ and then $f$. The identity is a chain map, and so is a composite of chain maps.

::: proposition prop:shom-chain-map-homology (Chain maps act on homology)
A chain map $f \colon C \to D$ sends cycles to cycles and boundaries to boundaries. So it induces homomorphisms
$$ f_* \colon H_n(C) \to H_n(D) , \qquad f_*[z] = [f_n(z)] . $$
For chain maps $f \colon C \to D$ and $g \colon D \to E$ we have $(g \circ f)_* = g_* \circ f_*$, and the identity of $C$ induces the identity of $H_n(C)$.
:::

::: proof
If $\partial z = 0$, then $\partial f(z) = f(\partial z) = 0$. If $z = \partial c$, then $f(z) = f(\partial c) = \partial f(c)$. So $f_n$ maps $Z_n(C)$ into $Z_n(D)$ and $B_n(C)$ into $B_n(D)$, and it induces a homomorphism of the quotients. Both formulas for composites hold on representatives: $(g \circ f)_*[z] = [g(f(z))] = g_* f_* [z]$.
:::

::: lean prop:shom-chain-map-homology
:::

## Chain homotopies

Two chain maps can induce the same map on homology without being equal. The algebraic reason is a chain homotopy. Section 6.5 builds one from each homotopy of maps between spaces.

::: definition def:shom-chain-homotopy (Chain homotopy)
Let $f, g \colon C \to D$ be chain maps. A **chain homotopy** from $f$ to $g$ is a family of homomorphisms $s_n \colon C_n \to D_{n+1}$ with
$$ \partial_{n+1} \circ s_n + s_{n-1} \circ \partial_n = g_n - f_n \qquad \text{for each } n . $$ {#eq:shom-chain-homotopy}
When there is one, $f$ and $g$ are chain homotopic.
:::

::: lean def:shom-chain-homotopy
:::

The maps $s_n$ go up one degree, so they are not a chain map. Each of the two terms of @eq:shom-chain-homotopy is a composite $C_n \to D_n$.

::: proposition prop:shom-chain-homotopy (Chain homotopic maps agree on homology)
If $f, g \colon C \to D$ are chain homotopic, then $f_* = g_* \colon H_n(C) \to H_n(D)$ for each $n$.
:::

::: proof
Let $z$ be an $n$-cycle. Then $\partial z = 0$, so @eq:shom-chain-homotopy gives $g(z) - f(z) = \partial s(z) + s(\partial z) = \partial s(z)$. This is a boundary, so $[g(z)] = [f(z)]$.
:::

::: lean prop:shom-chain-homotopy
:::

Chain homotopy is an equivalence relation on the chain maps from $C$ to $D$. A chain map $f \colon C \to D$ is a chain homotopy equivalence if there is a chain map $g \colon D \to C$ with two properties. The map $g \circ f$ is chain homotopic to the identity of $C$, and $f \circ g$ is chain homotopic to the identity of $D$. Then $g_* f_*$ and $f_* g_*$ are identities, by @prop:shom-chain-map-homology and @prop:shom-chain-homotopy. So $f_*$ is an isomorphism in each degree.

For example, let $C$ have $C_1 = C_0 = \mathbb{Z}$ with $\partial_1 = 1$. The zero map $C \to C$ and the identity of $C$ are chain homotopic by $s_0 = 1 \colon C_0 \to C_1$ and $s_1 = 0$. Indeed, in degree $0$ we get $\partial_1 s_0 = 1$, and in degree $1$ we get $s_0 \partial_1 = 1$. So $H_n(C) = 0$ for all $n$, which we can also see by hand.

## Homology from matrices

Let $C$ be a complex with $C_n = \mathbb{Z}^{c_n}$, with $c_n = 0$ for $n < 0$ and for $n > N$. Then each $\partial_n$ is multiplication by an integer matrix $D_n$ with $c_{n-1}$ rows and $c_n$ columns. Its rank $r_n$ is the rank over $\mathbb{Q}$. By @thm:fab-smith there are unimodular matrices $U$ and $V$ such that $U D_n V$ is in Smith form, with the diagonal entries $d_1 \mid d_2 \mid \cdots \mid d_{r_n}$ that are positive, and zeros after them. These $d_i$ are the invariant factors of $D_n$, and $U D_n V$ has the same rank $r_n$ as $D_n$. A4 proves the same form for matrices over each principal ideal domain (@thm:snf-smith). This was the promise of A4: the Smith normal form computes homology.

::: theorem thm:shom-snf-homology (Homology by the Smith normal form) {lean="none: Mathlib has the Smith normal form, but not the homology of a chain complex of free groups by it"}
Let $C$ be a chain complex with $C_n = \mathbb{Z}^{c_n}$, and let $\partial_n$ have the rank $r_n$. Let $d_1, \ldots, d_{r_{n+1}}$ be the positive invariant factors of $\partial_{n+1}$. Then
$$ H_n(C) \cong \mathbb{Z}^{c_n - r_n - r_{n+1}} \oplus \mathbb{Z}/d_1 \oplus \cdots \oplus \mathbb{Z}/d_{r_{n+1}} . $$ {#eq:shom-snf-homology}
:::

The factors $\mathbb{Z}/1 = 0$ drop out, so the torsion of $H_n(C)$ comes from the invariant factors of $\partial_{n+1}$ that are larger than $1$.

::: proof
Let $U D_{n+1} V$ be in Smith form, with $U$ and $V$ unimodular. The columns of $U^{-1}$ form a basis $e_1, \ldots, e_{c_n}$ of $\mathbb{Z}^{c_n}$. The columns of $D_{n+1} V$ are $d_1 e_1, \ldots, d_r e_r$ followed by zeros, where $r = r_{n+1}$. They span $B_n = \operatorname{im} \partial_{n+1}$, since $V$ is invertible. So $B_n$ has the basis $d_1 e_1, \ldots, d_r e_r$.

The vectors $e_1, \ldots, e_r$ are cycles. Indeed $d_i e_i$ is a boundary, hence a cycle, so $d_i \, \partial_n(e_i) = 0$, and $\partial_n(e_i) = 0$ since $\mathbb{Z}^{c_{n-1}}$ has no torsion. Let $A$ be the span of $e_1, \ldots, e_r$ and $W = Z_n \cap \langle e_{r+1}, \ldots, e_{c_n} \rangle$. Each cycle $z$ is $a + w$ with $a \in A$ and $w$ in the span of the other basis vectors, and $w = z - a$ is a cycle. So $Z_n = A \oplus W$.

The group $Z_n$ is the kernel of $D_n$. By @thm:fab-subgroup-free it is free. Its rank is the dimension $c_n - r_n$ of the kernel of $D_n$ over $\mathbb{Q}$. Indeed, a basis of $Z_n$ stays linearly independent over $\mathbb{Q}$. It also spans that kernel over $\mathbb{Q}$: a rational vector in the kernel, multiplied by a common denominator of its entries, lies in $Z_n$. So $W$ is free of rank $c_n - r_n - r$. Now $B_n \subseteq A$, and
$$ H_n = \frac{A \oplus W}{B_n} \cong \frac{A}{B_n} \oplus W \cong \mathbb{Z}/d_1 \oplus \cdots \oplus \mathbb{Z}/d_r \oplus \mathbb{Z}^{c_n - r_n - r} . $$
:::

For the example $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ above, $c_1 = c_0 = 1$, $r_1 = 1$ and the invariant factor of $\partial_1$ is $2$. The theorem gives $H_0 \cong \mathbb{Z}^{1 - 0 - 1} \oplus \mathbb{Z}/2$ and $H_1 \cong \mathbb{Z}^{1 - 1 - 0} = 0$, as before.

The proof gives more than the groups. The vectors $e_i$ with $d_i > 1$ are cycles whose classes generate the torsion, and a basis of $W$ gives cycles whose classes form a basis of the free part. A computer finds them from $U$ and $V$.

## The algorithm

The computation needs two steps: the Smith normal form of each boundary matrix, and the count of @thm:shom-snf-homology. The proof of @thm:fab-smith is the first step, written as row and column operations.

::: algorithm alg:shom-snf (Smith normal form of an integer matrix)
1. input: an integer matrix $A$ with $m$ rows and $n$ columns; set $t = 0$
2. if the block $A[t..m, t..n]$ is zero, return the entries $a_{00}, \ldots, a_{t-1, t-1}$ and the rank $t$
3. move an entry of the block with the least nonzero absolute value to the place $(t, t)$, by a swap of two rows and a swap of two columns
4. for each row $i > t$, subtract $q$ times row $t$ from row $i$, with $q = \lfloor a_{it} / a_{tt} \rfloor$. Do the same for the columns $j > t$. If a nonzero entry remains in row $t$ or column $t$, go to step 3
5. if an entry $a_{ij}$ with $i, j > t$ is not divisible by $a_{tt}$, add row $i$ to row $t$ and go to step 4
6. if $a_{tt} < 0$, multiply row $t$ by $-1$; set $t = t + 1$ and go to step 2
:::

Each pass through step 3 lowers the least absolute value in the block, so the loops stop. The operations are invertible over $\mathbb{Z}$, so they keep the invariant factors. The result has $a_{00} \mid a_{11} \mid \cdots$, since step 5 makes $a_{tt}$ divide all later entries.

::: algorithm alg:shom-homology (Homology from boundary matrices)
1. input: the ranks $c_0, \ldots, c_N$ and the boundary matrices $D_1, \ldots, D_N$, with $D_n$ of size $c_{n-1} \times c_n$
2. for each $n$ from $1$ to $N$, find the invariant factors of $D_n$ by @alg:shom-snf, and let $r_n$ be their number; put $r_0 = r_{N+1} = 0$
3. for each $n$ from $0$ to $N$, let $b_n = c_n - r_n - r_{n+1}$
4. let $T_n$ be the list of invariant factors of $D_{n+1}$ that are larger than $1$
5. return $H_n \cong \mathbb{Z}^{b_n} \oplus \bigoplus_{d \in T_n} \mathbb{Z}/d$ for each $n$
:::

The functions `SNF` and `Homology` of `examples/G5/homology/homology.go` follow the two algorithms. The entries of the matrices of a complex are $0$ and $\pm 1$, but the intermediate entries of @alg:shom-snf can grow. The program works with `math/big` integers, so they cannot overflow.

::: example ex:shom-triangle (The boundary of a triangle)
Let $C_1 = \mathbb{Z}^3$ with the basis $[0, 1]$, $[0, 2]$, $[1, 2]$, and $C_0 = \mathbb{Z}^3$ with the basis $0$, $1$, $2$. Put $\partial [i, j] = j - i$. Then
$$ D_1 = \begin{pmatrix} -1 & -1 & 0 \\ 1 & 0 & -1 \\ 0 & 1 & 1 \end{pmatrix} . $$
The third column is the second minus the first, and the first two are independent, so $r_1 = 2$. @alg:shom-snf reduces $D_1$ to $\operatorname{diag}(1, 1, 0)$. With $r_0 = r_2 = 0$ we get $H_0 \cong \mathbb{Z}^{3 - 0 - 2} = \mathbb{Z}$ and $H_1 \cong \mathbb{Z}^{3 - 2 - 0} = \mathbb{Z}$. The cycle $[0, 1] - [0, 2] + [1, 2]$ generates $H_1$: it runs once round the triangle.
:::

::: check chk:shom-chain-complex
1. Let $C_2 = \mathbb{Z}$, $C_1 = \mathbb{Z}^2$ and $C_0 = \mathbb{Z}$, with $\partial_2(x) = (3x, 0)$ and $\partial_1(x, y) = 0$. Find $H_0$, $H_1$ and $H_2$.
2. Show that a chain map $f \colon C \to D$ with $f_n = 0$ for all $n$ induces the zero map, and that it is chain homotopic to $f' = 0$ by $s = 0$.
3. A complex has $c_0 = 4$, $c_1 = 6$, $c_2 = 4$, $r_1 = 3$ and $r_2 = 3$, with all invariant factors equal to $1$. Find its homology.
:::
