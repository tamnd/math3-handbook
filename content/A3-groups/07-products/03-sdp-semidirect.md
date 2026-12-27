---
title: Semidirect products
---

The group $S_3$ has the normal subgroup $N = A_3 = \langle (1\ 2\ 3) \rangle$ and the subgroup $H = \langle (1\ 2) \rangle$. They meet in $\{e\}$ and $NH = S_3$, but $H$ is not normal, so $S_3$ is not their direct product. Still, every element of $S_3$ is a product $nh$ in exactly one way, and we can multiply such products. Move $h_1$ to the right past $n_2$:
$$ (n_1 h_1)(n_2 h_2) = n_1 (h_1 n_2 h_1^{-1}) \, h_1 h_2 . $$ {#eq:sdp-move}
Since $N$ is normal, $h_1 n_2 h_1^{-1}$ lies in $N$. So the product is known once we know $N$, $H$ and how $H$ acts on $N$ by conjugation. In $S_3$ the transposition reverses the 3-cycle: $(1\ 2)(1\ 2\ 3)(1\ 2)^{-1} = (1\ 3\ 2)$. This is the reversed outer triangle in the right panel of @fig:sdp-opening. This section builds a product from any such action.

## Complements

::: definition def:sdp-complement (Complement)
Let $N$ be a normal subgroup of a group $G$. A **complement** of $N$ is a subgroup $H$ of $G$ with $N \cap H = \{e\}$ and $NH = G$.
:::

::: lean def:sdp-complement
:::

If $H$ is a complement of $N$, then every element of $G$ is a product $nh$ with $n \in N$ and $h \in H$ in exactly one way. If $n_1 h_1 = n_2 h_2$, then $n_2^{-1} n_1 = h_2 h_1^{-1}$ lies in $N \cap H = \{e\}$. The map $G/N \to H$ that sends the coset $nhN = hN$ to $h$ is well defined, and it is an isomorphism. So a complement is a copy of $G/N$ inside $G$.

For each $h \in H$, conjugation by $h$ (@def:hom-conjugation) maps $N$ to $N$, since $N$ is normal. Its restriction
$$ \varphi_h \colon N \to N, \qquad \varphi_h(n) = h n h^{-1} $$
is an automorphism of $N$. Moreover $\varphi_{h_1 h_2} = \varphi_{h_1} \circ \varphi_{h_2}$, so $h \mapsto \varphi_h$ is a homomorphism from $H$ to $\operatorname{Aut}(N)$. With this notation, @eq:sdp-move reads $(n_1 h_1)(n_2 h_2) = n_1 \varphi_{h_1}(n_2) \, h_1 h_2$.

## The construction

Now we start from two groups and a homomorphism, and build the group.

::: definition def:sdp-semidirect (Semidirect product)
Let $N$ and $H$ be groups, and let $\varphi \colon H \to \operatorname{Aut}(N)$, $h \mapsto \varphi_h$, be a homomorphism. The **semidirect product** $N \rtimes_\varphi H$ is the set $N \times H$ with the product
$$ (n_1, h_1)(n_2, h_2) = (n_1 \varphi_{h_1}(n_2), \ h_1 h_2) . $$ {#eq:sdp-semidirect}
:::

::: lean def:sdp-semidirect
:::

If every $\varphi_h$ is the identity, then @eq:sdp-semidirect is the product of @def:sdp-direct-product, and $N \rtimes_\varphi H = N \times H$. The symbol $\rtimes$ joins $\times$ to the triangle of $N \trianglelefteq G$, and the point of the triangle is on the side of the normal factor $N$. When $\varphi$ is clear from the context, we write $N \rtimes H$.

::: theorem thm:sdp-semidirect-group (The semidirect product is a group)
Let $G = N \rtimes_\varphi H$. Then

1. $G$ is a group, with identity $(e, e)$ and $(n, h)^{-1} = (\varphi_{h^{-1}}(n^{-1}), h^{-1})$;
2. $\hat N = \{(n, e)\}$ is a normal subgroup isomorphic to $N$, and $\hat H = \{(e, h)\}$ is a subgroup isomorphic to $H$ and a complement of $\hat N$;
3. conjugation by $(e, h)$ acts on $\hat N$ by $\varphi_h$: $(e, h)(n, e)(e, h)^{-1} = (\varphi_h(n), e)$.
:::

::: proof
For the associativity, multiply three elements in both ways:
$$ \big((n_1, h_1)(n_2, h_2)\big)(n_3, h_3) = (n_1 \varphi_{h_1}(n_2) \varphi_{h_1 h_2}(n_3), \ h_1 h_2 h_3) , $$
$$ (n_1, h_1)\big((n_2, h_2)(n_3, h_3)\big) = (n_1 \varphi_{h_1}(n_2 \varphi_{h_2}(n_3)), \ h_1 h_2 h_3) . $$
Since $\varphi_{h_1}$ is a homomorphism, $\varphi_{h_1}(n_2 \varphi_{h_2}(n_3)) = \varphi_{h_1}(n_2) \varphi_{h_1}(\varphi_{h_2}(n_3))$. Since $\varphi$ is a homomorphism, $\varphi_{h_1} \circ \varphi_{h_2} = \varphi_{h_1 h_2}$. So the two results agree. The element $(e, e)$ is an identity, since $\varphi_e$ is the identity map and $\varphi_h(e) = e$. For the inverse,
$$ (n, h)(\varphi_{h^{-1}}(n^{-1}), h^{-1}) = (n \varphi_h(\varphi_{h^{-1}}(n^{-1})), e) = (n n^{-1}, e) = (e, e) , $$
and a right inverse in a set with an associative product and an identity is a two-sided inverse when every element has one.

The map $(n, h) \mapsto h$ is a homomorphism from $G$ onto $H$, by the second place of @eq:sdp-semidirect. Its kernel is $\hat N$, so $\hat N$ is normal. On $\hat N$ the product is $(n_1, e)(n_2, e) = (n_1 n_2, e)$, and on $\hat H$ it is $(e, h_1)(e, h_2) = (e, h_1 h_2)$. So these are subgroups isomorphic to $N$ and $H$. They meet in $(e, e)$, and $(n, e)(e, h) = (n, h)$, so $\hat N \hat H = G$. Finally,
$$ (e, h)(n, e) = (\varphi_h(n), h) = (\varphi_h(n), e)(e, h) , $$
which is the third claim.
:::

::: lean thm:sdp-semidirect-group
:::

The construction undoes the analysis of the first part of the section.

::: theorem thm:sdp-internal-semidirect (Groups with a complement)
Let $N$ be a normal subgroup of $G$ with a complement $H$, and let $\varphi_h(n) = h n h^{-1}$. Then the map $N \rtimes_\varphi H \to G$, $(n, h) \mapsto nh$, is an isomorphism.
:::

::: proof
The map is a bijection, by the unique factorization $g = nh$. It is a homomorphism by @eq:sdp-move: the product $(n_1, h_1)(n_2, h_2) = (n_1 \varphi_{h_1}(n_2), h_1 h_2)$ maps to $n_1 h_1 n_2 h_1^{-1} h_1 h_2 = (n_1 h_1)(n_2 h_2)$.
:::

::: lean thm:sdp-internal-semidirect
:::

So a group with a normal subgroup $N$ and a complement $H$ is known up to isomorphism from $N$, $H$ and the action of $H$ on $N$. The direct product is the case where every $\varphi_h$ is the identity, that is, where $H$ is normal too (@exr:sdp-projection).

## Computing in a semidirect product

A program can multiply in $N \rtimes_\varphi H$ from the tables of $N$ and $H$ and a table of the automorphisms $\varphi_h$.

::: algorithm alg:sdp-multiply (Multiplication in a semidirect product)
Input: the Cayley tables of $N$ and $H$, a table $\Phi$ with $\Phi[h][n] = \varphi_h(n)$, and two pairs $(n_1, h_1)$ and $(n_2, h_2)$. Output: their product.

1. Look up $m = \Phi[h_1][n_2]$, the image $\varphi_{h_1}(n_2)$.
2. Return $(n_1 m, \ h_1 h_2)$, with both products read from the tables.
:::

```go file=examples/A3/products/products.go region=multiply
n := s.N[x.N][s.Phi[x.H][y.N]] // n1 phi_h1(n2)
h := s.H[x.H][y.H]             // h1 h2
return Pair{n, h}
```

The package `products` checks that a table $\Phi$ is an action by automorphisms before it builds the group. For instance, $h \mapsto \mu_{2^h}$, multiplication by $2^h$, is not an action of $\mathbb{Z}/2$ on $\mathbb{Z}/7$, since $\mu_2 \circ \mu_2 = \mu_4$ is not the identity. The tests build $\mathbb{Z}/n \rtimes \mathbb{Z}/2$ for $n \leq 10$ and compare it with the dihedral group, as in the next result.

## Examples

::: proposition prop:sdp-dihedral (The dihedral group)
Let $n \geq 3$, and let $\mathbb{Z}/2 = \{0, 1\}$ act on $\mathbb{Z}/n$ by $\varphi_1(x) = -x$. Then $D_n \cong \mathbb{Z}/n \rtimes_\varphi \mathbb{Z}/2$.
:::

::: proof
In $D_n$ the subgroup $N = \langle r \rangle$ of the turns has index 2, so it is normal by @prop:hom-index-two. The subgroup $H = \{e, s\}$ meets it in $\{e\}$, since $s$ is not a turn, and $|N| \cdot |H| = 2n$. So $H$ is a complement of $N$. By @prop:grp-dihedral-relations, $s r^k s^{-1} = r^{-k}$. Under the isomorphism $\mathbb{Z}/n \to N$, $k \mapsto r^k$, conjugation by $s$ becomes $k \mapsto -k$. Now apply @thm:sdp-internal-semidirect.
:::

@fig:sdp-dihedral-twist shows the action for the triangle. The reflection $s$ is a mirror, and in a mirror a counterclockwise turn becomes a clockwise one.

::: figure fig:sdp-dihedral-twist {fig=a3-sdp-dihedral-twist width=0.9}
Left: the turn $r$ moves the corners of the triangle counterclockwise, $p_1 \to p_2 \to p_3$. Right: after conjugation by the reflection $s$ in the dashed line, the turn moves them clockwise, $p_1 \to p_3 \to p_2$. So $s r s^{-1} = r^{-1}$, and $\mathbb{Z}/2$ acts on $\mathbb{Z}/3$ by $x \mapsto -x$.
:::

::: example ex:sdp-examples (Semidirect products)
1. *The symmetric group.* For $n \geq 2$, $A_n$ is normal in $S_n$ (@def:alt-alternating-group), and $\langle (1\ 2) \rangle$ is a complement, since $(1\ 2)$ is odd. So $S_n \cong A_n \rtimes \mathbb{Z}/2$, where $\mathbb{Z}/2$ acts on $A_n$ by conjugation with $(1\ 2)$. For $n = 3$ this is $D_3$ again.
2. *The affine group of $\mathbb{Z}/p$.* Let $p$ be a prime. The maps $f_{a,b}(x) = ax + b$ of $\mathbb{Z}/p$, with $a \in U(p)$ and $b \in \mathbb{Z}/p$, form a group under composition:
$$ f_{a_1, b_1} \circ f_{a_2, b_2} = f_{a_1 a_2, \ a_1 b_2 + b_1} . $$
Write $f_{a,b}$ as the pair $(b, a)$. Then the rule reads $(b_1, a_1)(b_2, a_2) = (b_1 + a_1 b_2, a_1 a_2)$, which is @eq:sdp-semidirect for $\mathbb{Z}/p \rtimes U(p)$ with $\varphi_a = \mu_a$, multiplication by $a$. The translations $f_{1,b}$ form the normal factor, and the maps $f_{a,0}$ form a complement. The group has order $p(p-1)$. @fig:sdp-affine-line shows three of its 20 elements for $p = 5$.
3. *The isometries of the plane.* Let $E$ be the set of the maps $x \mapsto Ax + b$ of $\mathbb{R}^2$, with $A$ an orthogonal matrix (@def:orthogonal-matrix) and $b \in \mathbb{R}^2$. They keep distances. Composition gives
$$ A_1(A_2 x + b_2) + b_1 = A_1 A_2 x + (A_1 b_2 + b_1) , $$
the same pattern as in the affine group. So $E \cong \mathbb{R}^2 \rtimes \mathrm{O}(2)$, where $\mathrm{O}(2)$ acts on the group $\mathbb{R}^2$ of translations by $\varphi_A(b) = Ab$. The translations form the normal factor. Conjugating the translation by $b$ with $x \mapsto Ax$ gives the translation by $Ab$. @fig:sdp-plane-isometries shows one element. Volume G2 proves that every map of the plane that keeps distances has this form.
:::

::: figure fig:sdp-affine-line {fig=a3-sdp-affine-line width=0.95}
Three elements of the affine group of $\mathbb{Z}/5$, with an arrow from $x$ to its image. The translation $x \mapsto x + 1$ is a 5-cycle. The multiplication $x \mapsto 2x$ fixes 0 and is a 4-cycle on the rest. The map $x \mapsto 2x + 1$ fixes 4 and moves the other residues in the 4-cycle $(0\ 1\ 3\ 2)$.
:::

::: figure fig:sdp-plane-isometries {fig=a3-sdp-plane-isometries width=0.65}
The isometry $x \mapsto Ax + b$ with $A$ the quarter turn and $b = (3, 1)$. The flag $x$ is first turned about the origin (dashed) and then moved by $b$.
:::

::: check chk:sdp-semidirect
1. In $\mathbb{Z}/7 \rtimes \mathbb{Z}/3$ with $\varphi_1 = \mu_2$, compute $(1, 1)(3, 1)$ and $(3, 1)(1, 1)$.
2. In the affine group of $\mathbb{Z}/5$, find the inverse of $x \mapsto 2x + 1$.
3. For which $a \in U(9)$ is $h \mapsto \mu_{a^h}$ an action of $\mathbb{Z}/3$ on $\mathbb{Z}/9$?
:::
