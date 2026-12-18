---
title: Tensor products of algebras
---

## Algebras over a commutative ring

The complex numbers are a real vector space and a ring, and the two structures fit: $(rz)w = r(zw) = z(rw)$ for real $r$. The ring $k[x]$ is a vector space over $k$ in the same way, and so are the matrix ring $M_n(k)$ and the group algebra $k[G]$. Each of these is a ring with a copy of the scalars in its centre.

::: definition def:tnsm-algebra (Algebra over a commutative ring)
Let $R$ be a commutative ring. An **algebra over a ring** $R$, or an **$R$-algebra**, is a ring $A$ with a ring homomorphism $\iota : R \to A$ whose image lies in the centre of $A$: $\iota(r)a = a\iota(r)$ for all $r \in R$ and $a \in A$. A homomorphism of $R$-algebras $A \to B$ is a ring homomorphism $f$ with $f(\iota_A(r)) = \iota_B(r)$ for all $r$.
:::

An $R$-algebra $A$ is an $R$-module by $ra = \iota(r)a$. Since $\iota(r)$ is central, the product is $R$-bilinear: $(ra)b = r(ab) = a(rb)$. Conversely, an $R$-module $A$ with an associative $R$-bilinear product and an identity $1$ is an $R$-algebra, with $\iota(r) = r1$. A homomorphism of $R$-algebras is $R$-linear, since $f(ra) = f(\iota(r))f(a) = rf(a)$. The algebra $A$ is commutative when it is commutative as a ring.

Some examples. The polynomial ring $R[x]$ and the matrix ring $M_n(R)$, with $\iota(r) = rI$, are $R$-algebras. The group algebra $k[G]$ of @def:lmod-group-algebra is a $k$-algebra, and it is not commutative when $G$ is not abelian. A homomorphism $\varphi : R \to S$ of commutative rings makes $S$ a commutative $R$-algebra, with $\iota = \varphi$. Each ring is a $\mathbb{Z}$-algebra in exactly one way, with $\iota(n) = n \cdot 1$.

## The product on a tensor product

::: theorem thm:tnsm-algebra (The tensor product of two algebras)
Let $A$ and $B$ be algebras over a commutative ring $R$.

1. There is exactly one $R$-bilinear product on $A \otimes_R B$ with
$$ (a \otimes b)(a' \otimes b') = aa' \otimes bb' . $$ {#eq:tnsm-algebra-product}
With it, $A \otimes_R B$ is an $R$-algebra with identity $1 \otimes 1$. This is the **tensor product of algebras** $A$ and $B$.
2. The maps $A \to A \otimes_R B$, $a \mapsto a \otimes 1$, and $B \to A \otimes_R B$, $b \mapsto 1 \otimes b$, are homomorphisms of $R$-algebras, and their images commute. If $A$ and $B$ are commutative, so is $A \otimes_R B$.
3. Let $A$, $B$ and $C$ be commutative, and let $f : A \to C$ and $g : B \to C$ be homomorphisms of $R$-algebras. There is exactly one homomorphism of $R$-algebras $h : A \otimes_R B \to C$ with $h(a \otimes b) = f(a)g(b)$.
:::

::: proof
1. Fix $a' \in A$ and $b' \in B$. The map $A \times B \to A \otimes_R B$, $(a, b) \mapsto aa' \otimes bb'$, is $R$-bilinear, since the products in $A$ and $B$ are. By @thm:tnsm-universal it gives an $R$-linear map $\mu_{a', b'}$ of $A \otimes_R B$ with $a \otimes b \mapsto aa' \otimes bb'$. The map $(a', b') \mapsto \mu_{a', b'}$ from $A \times B$ to $\operatorname{End}_R(A \otimes_R B)$ is $R$-bilinear too: check on each pure tensor $a \otimes b$. So @thm:tnsm-universal gives an $R$-linear map $w' \mapsto \mu_{w'}$ with $\mu_{a' \otimes b'} = \mu_{a', b'}$. Put $ww' = \mu_{w'}(w)$. This product is $R$-bilinear and satisfies @eq:tnsm-algebra-product. It is the only such product, since every element is a sum of pure tensors.

Both $(ww')w''$ and $w(w'w'')$ are additive in each of $w$, $w'$ and $w''$. On pure tensors both equal $aa'a'' \otimes bb'b''$, by associativity in $A$ and $B$. So the product is associative. In the same way $(1 \otimes 1)w = w = w(1 \otimes 1)$. Bilinearity gives the two distributive laws, so $A \otimes_R B$ is a ring. The product is $R$-bilinear, so it is an $R$-algebra.

2. The map $a \mapsto a \otimes 1$ is additive, sends $1$ to $1 \otimes 1$, and $(a \otimes 1)(a' \otimes 1) = aa' \otimes 1$. It sends $\iota_A(r)$ to $\iota_A(r) \otimes 1 = r(1 \otimes 1)$. The same holds for $b \mapsto 1 \otimes b$, and $(a \otimes 1)(1 \otimes b) = a \otimes b = (1 \otimes b)(a \otimes 1)$. If $A$ and $B$ are commutative, $ww'$ and $w'w$ are bilinear in $(w, w')$ and agree on pure tensors, so they are equal.

3. The map $(a, b) \mapsto f(a)g(b)$ is $R$-bilinear, since $f$ and $g$ are $R$-linear and the product of $C$ is $R$-bilinear. So @thm:tnsm-universal gives an $R$-linear $h$ with $h(a \otimes b) = f(a)g(b)$. Since $C$ is commutative,
$$ h\bigl((a \otimes b)(a' \otimes b')\bigr) = f(aa')g(bb') = f(a)g(b) \cdot f(a')g(b') = h(a \otimes b)\,h(a' \otimes b') . $$
Both sides of $h(ww') = h(w)h(w')$ are bilinear in $(w, w')$, so the rule holds for all $w$ and $w'$. Also $h(1 \otimes 1) = 1$. Any such $h$ satisfies $h(a \otimes b) = h(a \otimes 1)h(1 \otimes b) = f(a)g(b)$, so $h$ is unique.
:::

Part 3 says that a homomorphism from $A \otimes_R B$ to a commutative algebra $C$ is the same as a pair of homomorphisms, one from $A$ to $C$ and one from $B$ to $C$. The base change of an $R$-algebra $A$ along $R \to S$ is the $S$-algebra $S \otimes_R A$. For example, the product on $\mathbb{Z}[i] \otimes \mathbb{Z}/p$ from the theorem is the product of $\mathbb{Z}[i]/(p)$ in @ex:tnsm-gaussian-mod-p.

::: example ex:tnsm-polynomials (Two polynomial rings)
Let $k$ be a field. The maps $k[x] \to k[x, y]$ and $k[y] \to k[x, y]$ are $k$-algebra homomorphisms. Part 3 gives $h : k[x] \otimes_k k[y] \to k[x, y]$ with $h(x^i \otimes y^j) = x^i y^j$. The elements $x^i \otimes y^j$ form a basis of $k[x] \otimes_k k[y]$, since $k[x] = \bigoplus_i kx^i$ and tensor products commute with direct sums (@prop:tnsm-direct-sums). The monomials $x^iy^j$ form a basis of $k[x, y]$. So $h$ sends a basis to a basis, and
$$ k[x] \otimes_k k[y] \cong k[x, y] . $$
The same argument gives $A \otimes_R R[y] \cong A[y]$ for every commutative $R$-algebra $A$, and $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{R}[y] \cong \mathbb{C}[y]$ in particular.
:::

## Matrix algebras

The algebras $M_m(k)$ and $M_n(k)$ are not commutative, so part 3 does not apply. The Kronecker product of A2 (@def:tp-kronecker) gives the map instead.

::: proposition prop:tnsm-matrix-algebras (Matrix algebras)
Let $k$ be a field. The map $\kappa : M_m(k) \otimes_k M_n(k) \to M_{mn}(k)$ with $\kappa(A \otimes B) = A \otimes B$, the Kronecker product, is an isomorphism of $k$-algebras.
:::

::: proof
The entries $a_{ij}b_{kl}$ of the Kronecker product are bilinear in $(A, B)$, so $\kappa$ exists by @thm:tnsm-universal. Rule 1 of @prop:tp-kronecker-rules gives
$$ \kappa\bigl((A \otimes B)(C \otimes D)\bigr) = \kappa(AC \otimes BD) = AC \otimes BD = (A \otimes B)(C \otimes D) , $$
so $\kappa$ is multiplicative on pure tensors, and then everywhere by bilinearity. Also $\kappa(I_m \otimes I_n) = I_{mn}$. Let $E_{ij}$ be the matrix units. By @def:tp-kronecker, $E_{ij} \otimes E_{kl}$ is the matrix unit of $M_{mn}(k)$ in row $(i - 1)n + k$ and column $(j - 1)n + l$. As $(i, j, k, l)$ runs over all $m^2n^2$ choices, these are all the matrix units of $M_{mn}(k)$, each once. The $E_{ij} \otimes E_{kl}$ form a basis of the source by @thm:tnsm-free. So $\kappa$ sends a basis to a basis.
:::

::: figure fig:tnsm-kronecker {fig=a6-tnsm-kronecker width=0.8}
The isomorphism $M_2(k) \otimes M_2(k) \cong M_4(k)$ on matrix units. The cell in row $r$ and column $c$ of a $4 \times 4$ matrix is the image of the label in it. The block in place $(i, j)$, in its own tint, holds the four products $E_{ij} \otimes E_{kl}$.
:::

For example, $(E_{12} \otimes E_{21})(E_{21} \otimes E_{11}) = E_{12}E_{21} \otimes E_{21}E_{11} = E_{11} \otimes E_{21}$. In @fig:tnsm-kronecker the three cells are $E_{23}$, $E_{31}$ and $E_{21}$ of $M_4(k)$, and indeed $E_{23}E_{31} = E_{21}$. The same proof works over any commutative ring $R$. The same argument with the basis $E_{ij}$ of $M_m(R)$ gives $M_m(R) \otimes_R A \cong M_m(A)$, by $E_{ij} \otimes a \mapsto aE_{ij}$, for each $R$-algebra $A$.

## Two copies of the complex numbers

The tensor product of two fields need not be a field. The first example is the smallest one.

::: proposition prop:tnsm-cc (The algebra $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C}$)
The map $\psi : \mathbb{C} \otimes_{\mathbb{R}} \mathbb{C} \to \mathbb{C} \times \mathbb{C}$ with $\psi(z \otimes w) = (zw, z\bar w)$ is an isomorphism of $\mathbb{R}$-algebras. The elements
$$ e_1 = \tfrac{1}{2}(1 \otimes 1 - i \otimes i), \qquad e_2 = \tfrac{1}{2}(1 \otimes 1 + i \otimes i) $$
are idempotents with $e_1 + e_2 = 1 \otimes 1$ and $e_1e_2 = 0$, and $\psi(e_1) = (1, 0)$, $\psi(e_2) = (0, 1)$.
:::

::: proof
The maps $f(z) = (z, z)$ and $g(w) = (w, \bar w)$ from $\mathbb{C}$ to $\mathbb{C} \times \mathbb{C}$ are homomorphisms of $\mathbb{R}$-algebras, since complex conjugation is one. By part 3 of @thm:tnsm-algebra, $\psi(z \otimes w) = f(z)g(w) = (zw, z\bar w)$ is a homomorphism. On the real basis it gives
$$ \psi(1 \otimes 1) = (1, 1), \quad \psi(1 \otimes i) = (i, -i), \quad \psi(i \otimes 1) = (i, i), \quad \psi(i \otimes i) = (-1, 1) . $$
The sums and differences of the first and last are $(0, 2)$ and $(2, 0)$, and those of the middle two are $(2i, 0)$ and $(0, 2i)$. So the images span $\mathbb{C} \times \mathbb{C}$ over $\mathbb{R}$, and $\psi$ is an isomorphism, since both sides have dimension $4$. The same sums give $\psi(e_1) = (1, 0)$ and $\psi(e_2) = (0, 1)$. These are idempotents with sum $(1, 1)$ and product $0$, and $\psi$ is one to one, so the same holds for $e_1$ and $e_2$.
:::

A direct check: $(i \otimes i)^2 = i^2 \otimes i^2 = 1 \otimes 1$, so $e_1^2 = \frac14(1 \otimes 1 - 2\, i \otimes i + 1 \otimes 1) = e_1$. The factor $e_1$ is where $i \otimes 1 = 1 \otimes i$, and $e_2$ is where $i \otimes 1 = -(1 \otimes i)$. A2 met $\psi$ as a map of vector spaces in @exr:tp-c-tensor-c. Now it is a map of rings, and it shows zero divisors: $(i \otimes 1 - 1 \otimes i)(i \otimes 1 + 1 \otimes i) = -1 \otimes 1 + 1 \otimes 1 = 0$. By @prop:rcrt-idempotent-split, the idempotent $e_1$ splits the ring into $e_1(\mathbb{C} \otimes \mathbb{C}) \times e_2(\mathbb{C} \otimes \mathbb{C})$, two copies of $\mathbb{C}$.

::: figure fig:tnsm-cc {fig=a6-tnsm-cc width=0.9}
The coordinates of $\psi(z \otimes w) = (zw, z\bar w)$ for the four basis tensors and the two idempotents. (a) The first coordinate $zw$. (b) The second coordinate $z\bar w$. The tensors $1 \otimes 1$ and $i \otimes i$ agree in (b) and are opposite in (a), so half their difference is $e_1$, which is $1$ in (a) and $0$ in (b). Half their sum is $e_2$.
:::

::: check chk:tnsm-algebras
1. Show that $\mathbb{Q} \otimes_{\mathbb{Z}} \mathbb{Z}[x] \cong \mathbb{Q}[x]$ as rings.
2. Which matrix unit of $M_4(k)$ is $\kappa(E_{21} \otimes E_{12})$?
3. Compute $\psi(i \otimes 1 - 1 \otimes i)$ and $\psi(i \otimes 1 + 1 \otimes i)$, and check that their product is $0$.
:::
