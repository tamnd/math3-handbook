---
title: Additive categories
---

This section adds the structure of an abelian group to each set of morphisms. A category with this structure is preadditive. In a preadditive category a finite product is also a coproduct, and this object is a biproduct. A preadditive category with a zero object and biproducts is additive, and in it a morphism between biproducts is a matrix of morphisms.

## Preadditive categories

Two homomorphisms $f, g \colon A \to B$ of abelian groups have the sum $(f + g)(x) = f(x) + g(x)$, which is again a homomorphism. With this sum $\operatorname{Hom}(A, B)$ is an abelian group, and the zero map is its zero. Composition distributes over the sum: $h \circ (f + g) = h \circ f + h \circ g$ and $(f + g) \circ k = f \circ k + g \circ k$.

::: definition def:abc-preadditive (Preadditive category)
A **preadditive category** is a category $\mathcal{C}$ together with the structure of an abelian group on each set $\operatorname{Hom}(X, Y)$, such that composition is bilinear: for all morphisms $k \colon W \to X$, $f, g \colon X \to Y$ and $h \colon Y \to Z$,
$$ h \circ (f + g) = h \circ f + h \circ g , \qquad (f + g) \circ k = f \circ k + g \circ k . $$
:::

::: lean def:abc-preadditive
:::

Bilinearity gives $h \circ 0 = 0$ and $0 \circ k = 0$, and $h \circ (-f) = -(h \circ f)$. Three instances follow.

1. The categories $\mathsf{Ab}$, $\mathsf{Mod}_R$ and $\mathsf{Vect}_K$ are preadditive, with the pointwise sum of homomorphisms. For a commutative ring $R$, each $\operatorname{Hom}(M, N)$ is even an $R$-module (@prop:modh-hom-module).
2. The category $\mathrm{Mat}_K$ is preadditive: the $n \times m$ matrices form an abelian group under the sum of matrices, and the product of matrices is bilinear.
3. A ring $R$ is a preadditive category with one object $\ast$. The morphisms $\ast \to \ast$ are the elements of $R$, the composite $a \circ b$ is the product $ab$, and the sum is the sum of $R$. The axioms of a preadditive category with one object are the axioms of a ring.

A preadditive category need not have a zero object, as the ring $\mathbb{Z}$ with one object shows. When it has one, its zero morphisms are the zeros of the groups $\operatorname{Hom}(X, Y)$. An object $Z$ is initial exactly when it is terminal, and then it is a zero object. Indeed $Z$ is initial exactly when each group $\operatorname{Hom}(Z, Y)$ has one element. This holds exactly when $1_Z = 0$, since $f = f \circ 1_Z$ and $f \circ 0 = 0$. The same test $1_Z = 0$ holds exactly when $Z$ is terminal.

## Biproducts

In $\mathsf{Ab}$ the direct sum $A \oplus B$ has the projections $p_1(a, b) = a$ and $p_2(a, b) = b$, and the injections $i_1(a) = (a, 0)$ and $i_2(b) = (0, b)$. With the projections it is a product, and with the injections it is a coproduct (@def:lim-product). Five equations relate the four maps. In a preadditive category $\mathcal{C}$, a **biproduct** of objects $A$ and $B$ is an object $A \oplus B$ with morphisms $i_1 \colon A \to A \oplus B$, $i_2 \colon B \to A \oplus B$, $p_1 \colon A \oplus B \to A$ and $p_2 \colon A \oplus B \to B$ such that
$$ p_1 i_1 = 1_A , \quad p_2 i_2 = 1_B , \quad p_2 i_1 = 0 , \quad p_1 i_2 = 0 , \quad i_1 p_1 + i_2 p_2 = 1_{A \oplus B} . $$
A biproduct of $n$ objects $A_1, \dots, A_n$ is an object with morphisms $i_j \colon A_j \to A_1 \oplus \dots \oplus A_n$ and $p_j$ in the other direction, with $p_k i_j = 1$ for $k = j$, $p_k i_j = 0$ for $k \ne j$, and $\sum_j i_j p_j = 1$. For $n = 0$ the last equation says $1 = 0$, so a biproduct of no objects is a zero object. @fig:abc-biproduct shows the four maps of a biproduct of two objects.

::: figure fig:abc-biproduct {fig=f6-abc-biproduct width=0.95}
A biproduct of two objects with its four maps, and the same four maps for $\mathbb{Z} \oplus \mathbb{Z}$ in $\mathsf{Ab}$. Left: the objects $A$, $A \oplus B$ and $B$, the injections $i_1$, $i_2$ and the projections $p_1$, $p_2$. The equations $p_1 \circ i_1 = 1$, $p_2 \circ i_2 = 1$, $p_2 \circ i_1 = 0$, $p_1 \circ i_2 = 0$ and $i_1 \circ p_1 + i_2 \circ p_2 = 1$ make $A \oplus B$ a product and a coproduct. Right: the four maps for $\mathbb{Z} \oplus \mathbb{Z} = \mathbb{Z}^2$ as integer matrices. The program checks the five equations as products of integer matrices. It also checks that the projections and the injections give the product and the coproduct on all maps from $\mathbb{Z}$ and to $\mathbb{Z}$ with entries from $-3$ to $3$.
:::

::: theorem thm:abc-biproduct (Biproducts are products and coproducts)
Let $\mathcal{C}$ be a preadditive category, and let $A$ and $B$ be objects.

1. If $(A \oplus B, i_1, i_2, p_1, p_2)$ is a biproduct, then $(A \oplus B, p_1, p_2)$ is a product and $(A \oplus B, i_1, i_2)$ is a coproduct of $A$ and $B$.
2. If $(P, p_1, p_2)$ is a product of $A$ and $B$, let $i_1 \colon A \to P$ and $i_2 \colon B \to P$ be the morphisms with $p_1 i_1 = 1$, $p_2 i_1 = 0$, $p_1 i_2 = 0$ and $p_2 i_2 = 1$. Then $(P, i_1, i_2, p_1, p_2)$ is a biproduct. The dual statement holds for a coproduct.
:::

::: proof
For part 1, let $f_1 \colon X \to A$ and $f_2 \colon X \to B$, and put $u = i_1 f_1 + i_2 f_2$. Then $p_1 u = p_1 i_1 f_1 + p_1 i_2 f_2 = f_1 + 0 = f_1$, and $p_2 u = f_2$ in the same way. If $v \colon X \to A \oplus B$ also satisfies $p_1 v = f_1$ and $p_2 v = f_2$, then
$$ v = (i_1 p_1 + i_2 p_2) v = i_1 f_1 + i_2 f_2 = u . $$
So $A \oplus B$ is a product. The axioms of a preadditive category and of a biproduct do not change when we reverse all the morphisms and swap $i_k$ with $p_k$. So the dual argument, with $u = g_1 p_1 + g_2 p_2$ for $g_1 \colon A \to Y$ and $g_2 \colon B \to Y$, shows that $A \oplus B$ is a coproduct.

For part 2, the four equations $p_k i_j$ hold by the choice of $i_1$ and $i_2$. Put $e = i_1 p_1 + i_2 p_2$. Then $p_1 e = p_1 i_1 p_1 + p_1 i_2 p_2 = p_1$, and $p_2 e = p_2$ in the same way. The identity $1_P$ also satisfies $p_1 1_P = p_1$ and $p_2 1_P = p_2$. By the uniqueness in the universal property of the product, $e = 1_P$. The dual argument proves the statement for a coproduct.
:::

::: lean thm:abc-biproduct
:::

So in a preadditive category, a finite product and a finite coproduct of the same objects are the same object. In $\mathsf{Ab}$ the product $A \times B$ and the direct sum $A \oplus B$ agree, as A3 shows. In $\mathsf{Grp}$ the product $G \times H$ and the free product $G \ast H$ differ, and @exr:abc-grp-not-additive shows that $\mathsf{Grp}$ has no preadditive structure. @exr:abc-prove-biproduct writes out the coproduct half of part 1 without duality.

## Additive categories and additive functors

::: definition def:abc-additive (Additive category and additive functor)
An **additive category** is a preadditive category that has a zero object and a biproduct of each two objects. A functor $F \colon \mathcal{C} \to \mathcal{D}$ between preadditive categories is an **additive functor** if $F(f + g) = F(f) + F(g)$ for all morphisms $f, g \colon X \to Y$ of $\mathcal{C}$.
:::

::: lean def:abc-additive
:::

An additive category has a biproduct of each finite family of objects, by induction on the number of objects. An additive functor keeps the five equations of a biproduct, since they use only composites, sums, zeros and identities. So it sends each biproduct to a biproduct. It also sends zero morphisms to zero morphisms, since $F(0) = F(0 + 0) = F(0) + F(0)$. Three instances of additive categories follow.

1. The categories $\mathsf{Ab}$, $\mathsf{Mod}_R$ and $\mathsf{Vect}_K$, with the direct sum as biproduct (@def:modh-direct-sum).
2. The category $\mathrm{Mat}_K$. The biproduct of $m$ and $n$ is $m + n$, with $i_1$ the $(m + n) \times m$ matrix $\left(\begin{smallmatrix} I_m \\ 0 \end{smallmatrix}\right)$ and $p_1$ the $m \times (m + n)$ matrix $\left(\begin{smallmatrix} I_m & 0 \end{smallmatrix}\right)$.
3. The full subcategory of $\mathsf{Ab}$ of the [[free-abelian-group|free abelian groups]] of finite rank, and the full subcategory of the finite abelian groups. Each contains $0$ and is closed under direct sums.

Three instances of additive functors follow.

1. For an object $X$ of a preadditive category $\mathcal{C}$, the hom-functor $\operatorname{Hom}(X, -)$ is an additive functor $\mathcal{C} \to \mathsf{Ab}$, since $(f + g) \circ h = f \circ h + g \circ h$. So is $\operatorname{Hom}(-, X) \colon \mathcal{C}^{\mathrm{op}} \to \mathsf{Ab}$.
2. For an abelian group $B$, the functor $- \otimes B \colon \mathsf{Ab} \to \mathsf{Ab}$ is additive, since $(f + g) \otimes 1 = f \otimes 1 + g \otimes 1$. The functor $A \mapsto A / 2A$ is additive, and it is isomorphic to $- \otimes \mathbb{Z}/2$.
3. The forgetful functor $\mathsf{Mod}_R \to \mathsf{Ab}$ is additive, since it does not change the sums of homomorphisms.

The functor $A \mapsto A \oplus A$ on $\mathsf{Ab}$ is additive, and the functor $\mathsf{Ab} \to \mathsf{Set}$ that forgets the group is not a functor between preadditive categories at all. A functor between additive categories that keeps the biproducts is additive, since $f + g$ is the composite $X \to X \oplus X \to Y \oplus Y \to Y$ of the diagonal, the matrix $\left(\begin{smallmatrix} f & 0 \\ 0 & g \end{smallmatrix}\right)$ and the codiagonal.

## Matrices of morphisms

A homomorphism $f \colon \mathbb{Z}^2 \to \mathbb{Z}^3$ is given by a $3 \times 2$ integer matrix, and each entry is a homomorphism $\mathbb{Z} \to \mathbb{Z}$. @fig:abc-matrices extracts the entries with the injections and the projections of the biproducts.

::: figure fig:abc-matrices {fig=f6-abc-matrices width=0.95}
A morphism $f \colon \mathbb{Z}^2 \to \mathbb{Z}^3$ in $\mathsf{Ab}$ is a $3 \times 2$ matrix of morphisms $\mathbb{Z} \to \mathbb{Z}$, and composition is the product of matrices. Left: the entry $f_{ij} = p_i \circ f \circ i_j \colon \mathbb{Z} \to \mathbb{Z}$ is the composite of the injection $i_j$, the map $f$ and the projection $p_i$. Right: for $f$ with the rows $(1, 2)$, $(0, 3)$, $(4, -1)$ and $g \colon \mathbb{Z}^3 \to \mathbb{Z}$ with the row $(1, -1, 2)$, the composite $g \circ f$ is the row $(9, -3)$. The program checks each $f_{ij}$ against $p_i \circ f \circ i_j$, and checks $g(f(x)) = 9 x_1 - 3 x_2$ for all $x$ in $\mathbb{Z}^2$ with entries from $-3$ to $3$.
:::

::: proposition prop:abc-matrices (Morphisms between biproducts are matrices)
Let $\mathcal{C}$ be an additive category, and let $A = A_1 \oplus \dots \oplus A_n$ and $B = B_1 \oplus \dots \oplus B_m$ be biproducts. For $f \colon A \to B$ put $f_{ij} = p_i f i_j \colon A_j \to B_i$. Then
$$ f = \sum_{i = 1}^{m} \sum_{j = 1}^{n} i_i f_{ij} p_j , $$
so $f \mapsto (f_{ij})$ is a bijection from $\operatorname{Hom}(A, B)$ to the $m \times n$ matrices with entries $f_{ij} \in \operatorname{Hom}(A_j, B_i)$. It sends $f + g$ to $(f_{ij} + g_{ij})$. For $g \colon B \to C = C_1 \oplus \dots \oplus C_l$, the composite has the entries $(g f)_{kj} = \sum_i g_{ki} f_{ij}$.
:::

::: proof
Insert $1_B = \sum_i i_i p_i$ and $1_A = \sum_j i_j p_j$ on both sides of $f$. Bilinearity gives $f = \sum_{i, j} i_i (p_i f i_j) p_j$, which is the displayed formula. So the entries determine $f$. Conversely, for any matrix $(h_{ij})$ the morphism $h = \sum_{i, j} i_i h_{ij} p_j$ has $p_k h i_l = h_{kl}$, since $p_k i_i = 0$ for $i \ne k$ and $p_j i_l = 0$ for $j \ne l$. So the map is a bijection. The sum is entrywise by bilinearity. For the composite,
$$ (g f)_{kj} = p_k g f i_j = p_k g \Big( \sum_i i_i p_i \Big) f i_j = \sum_i g_{ki} f_{ij} . $$
:::

::: lean prop:abc-matrices
:::

In $\mathsf{Ab}$ with $A_j = B_i = \mathbb{Z}$, each $f_{ij}$ is multiplication by an integer, and @prop:abc-matrices gives the integer matrix of $f$ (@prop:modh-free-matrices). The biproduct maps themselves are matrices: $i_1 = \left(\begin{smallmatrix} 1 \\ 0 \end{smallmatrix}\right)$ and $p_1 = \left(\begin{smallmatrix} 1 & 0 \end{smallmatrix}\right)$. For a ring $R$ and a module $M$, the endomorphisms of $M^n$ are the $n \times n$ matrices over the ring $\operatorname{End}(M)$. For $M = R$ this ring is $R^{\mathrm{op}}$ when maps act on the left, and the matrices of A4 come back.

::: check chk:abc-additive
1. In $\mathsf{Ab}$, write the four maps of the biproduct $\mathbb{Z}/2 \oplus \mathbb{Z}/3$, and check the five equations.
2. Let $f \colon A \oplus B \to A \oplus B$ have the matrix $\left(\begin{smallmatrix} 1 & h \\ 0 & 1 \end{smallmatrix}\right)$ with $h \colon B \to A$. Find the inverse of $f$.
3. Is the ring $\mathbb{Z}$, as a category with one object, an additive category?
:::
