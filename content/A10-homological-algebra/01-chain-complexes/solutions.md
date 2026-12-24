---
title: Solutions
---

## Check yourself

::: answer chk:chcx-opening
1. $n = 0$ in $\mathbb{F}_2$ means that $n$ is even. So $H^0$ has the basis $1, x^2, x^4, \dots$ and $H^1$ has the basis $x\,dx, x^3\,dx, x^5\,dx, \dots$.
2. The kernel is $\{0, 2, 4, 6\}$ and the image is $\{0, 4\}$. The quotient is $\mathbb{Z}/2$.
:::

::: answer chk:chcx-complexes
1. $C_2$ has the degree $-2$, $C_1$ has the degree $-1$, and $C_0$ has the degree $0$.
2. By @prop:chcx-euler, $2 - 5 + 2 = -\dim H^1$. So $\dim H^1 = 1$.
3. The first is the definition, with the second sequence of @eq:chcx-two-sequences. The second is the left end of @eq:chcx-four-term.
:::

::: answer chk:chcx-covers
1. For every module $Y$ there is a surjection $F \to Y$ from a free module, for instance with one basis element for each element of $Y$. Compose $p$ and $y$ with it. The composite $F \to Y \to X$ is still onto.
2. $f'$ is mono in two places: $w$ is unique, and $f'wu = f'av$ gives $wu = av$. Exactness at $B$ gives $yu = fv$ after a cover from $gyu = 0$.
3. Let $A_2 = A_3 = B_3 = \mathbb{Z}$, $B_1 = C_1 = C_2 = \mathbb{Z}$, $B_2 = \mathbb{Z}^2$ and $A_1 = C_3 = 0$. Let $\alpha_2(a) = (a, 0)$, $\gamma_2(a, c) = c$, $v_1(c) = (0, c)$ and $v_2(a, c) = a + c$, and let all other maps between copies of $\mathbb{Z}$ be the identity. The diagram commutes, and $v_2v_1 = 1$.
:::

::: answer chk:chcx-homotopy
1. On $v_1$: $(1 - g)(v_1) = v_1 - v_0 = d(e_{01}) = ds(v_1)$, and $sd(v_1) = 0$. On $f$: $(1 - g)(f) = f$, $s(f) = 0$, and $sd(f) = s(e_{12} - e_{02} + e_{01}) = f$.
2. For $n = 1$ a morphism is a pair $(a, a)$, and $s = a$ is a homotopy to $0$. So the group is $0$, and $C$ is contractible. For $n = 0$ a morphism is any pair $(a, b)$, and $ds + sd = 0$ for every $s$. So the group is $\mathbb{Z}^2$.
3. Yes. By @prop:chcx-homotopy-cohomology the identity of $H^i(C)$ is $0$, so $H^i(C) = 0$.
:::

::: answer chk:chcx-quasi-isomorphisms
1. $H^i(g)$ and $H^i(g)H^i(f) = H^i(gf)$ are isomorphisms. So $H^i(f) = H^i(g)^{-1}H^i(gf)$ is one.
2. Yes. The complex is contractible, by $s = 1$.
3. No. $\operatorname{Hom}(\mathbb{Z}/2, P)$ is $0$, since $\mathbb{Z}$ has no element of order $2$. But $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}/2) = \mathbb{Z}/2$.
:::

::: answer chk:chcx-shift
1. The chain degree $n$ is the degree $-n$, and $C[1]^{-n} = C^{-n+1} = C_{n-1}$.
2. $Z^0 = 0$, so $\tau^{\le 0}$ is $0$. $B^0 = 0$, so $\tau^{\ge 0}$ is the whole complex.
3. It is $\cdots \to \mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4 \xrightarrow{2} \{0, 2\} \to 0 \to \cdots$. The last map is onto, so the cohomology in degree $n$ is $0$, as it is for the whole complex.
:::

::: answer chk:chcx-hom-tensor
1. $f$ is a morphism when $df = 0$. It is homotopic to $0$ when $f = dg$ for some $g$ of degree $-1$, and then $g$ is the homotopy.
2. On $C^1 \otimes C^0$ it is $a \otimes b \mapsto -a \otimes 2b$, that is multiplication by $-2$. On $C^0 \otimes C^1$ it is $a \otimes b \mapsto 2a \otimes b$, that is multiplication by $2$.
3. Write $1$ for the generator in degree $-1$. Then $d(1 \otimes c) = (-1)^{-1}\, 1 \otimes dc = -(1 \otimes dc)$. The differential passes an element of odd degree.
:::

::: answer chk:chcx-double
1. The vertical map out of $C^{1,0}$, since there $p = 1$. It becomes $-3$.
2. $C$ is $0$ for $q < 0$ and for small $p$, so @thm:chcx-acyclic-rows applies. The terms are $\operatorname{Tot}(C)^n = C^{n,0} \oplus C^{n-1,1}$.
3. The inclusion $H \to C$ is a morphism of double complexes. On each row it is a quasi-isomorphism, since the row of $C$ has cohomology only at $p = 0$, and there it is $H^{0,q}$. So $\operatorname{Tot}(H) \to \operatorname{Tot}(C)$ is a quasi-isomorphism by @cor:chcx-rows-qis. $\operatorname{Tot}(H)$ is the complex $H^{0,\bullet}$.
:::

## Exercises

::: solution exr:chcx-small
$d(d(n)) = d(2n, 0) = 3 \cdot 0 = 0$. $d^0$ is one to one, so $H^0 = 0$. $Z^1 = \{(u, 0)\}$ and $B^1 = \{(2n, 0)\}$, so $H^1 \cong \mathbb{Z}/2$. The image of $d^1$ is $3\mathbb{Z}$, so $H^2 = \mathbb{Z}/3$.
:::

::: solution exr:chcx-euler
By @prop:chcx-euler, $1 - \dim H^1 = 2 - 5 + 4 - 1 = 0$, so $\dim H^1 = 1$. The rank of $d^0$ is $2 - 1 = 1$. $H^3 = 0$ says that $d^2$ is onto, so its rank is $1$. $H^2 = 0$ gives the rank $4 - 1 = 3$ for $d^1$. Check: $5 - 3 - 1 = 1$.
:::

::: solution exr:chcx-shift-write
The terms of all three are $C^0, C^1, C^2$ in this order. In $C[1]$ they have the degrees $-1, 0, 1$ and the maps are $-d^0, -d^1$. In $C[-1]$ they have the degrees $1, 2, 3$ and the maps are $-d^0, -d^1$. In $C[2]$ they have the degrees $-2, -1, 0$ and the maps are $d^0, d^1$.
:::

::: solution exr:chcx-vector-square
$\operatorname{Tot}(C)$ is $k \to k^2 \to k$ in the degrees $0, 1, 2$, with $1 \mapsto (\alpha, \beta)$ and $(u, v) \mapsto -\beta u + \alpha v$, where $u$ belongs to $C^{1,0}$. If $(\alpha, \beta) \neq (0, 0)$, the first map has rank $1$ and the second is onto. The kernel of the second has dimension $1$, so it is the image of the first, and the complex is acyclic. If $\alpha = \beta = 0$, all maps are $0$, the cohomology is $k$, $k^2$, $k$, and the complex is not acyclic.
:::

::: solution exr:chcx-homotopy-cohomology
Let $\iota\colon Z^i(A) \to A^i$ be the inclusion. Then $d\iota = 0$, so $(f - g)\iota = ds\iota + sd\iota = d^{i-1}_B(s\iota)$. This morphism factors through $B^i(B)$. So the morphism $Z^i(A) \to Z^i(B) \to H^i(B)$ that $f - g$ induces is $0$. It is $H^i(f) - H^i(g)$ after the epi $Z^i(A) \to H^i(A)$, so $H^i(f) = H^i(g)$.
:::

::: solution exr:chcx-homotopy-equivalences
1. Homotopy equivalences are the isomorphisms of $\mathsf{K}(\mathcal{A})$. In any category, if two of $f$, $g$ and $gf$ are isomorphisms, then so is the third. For instance $f = g^{-1}(gf)$.
2. Let $A = C = 0$, and let $B$ be $\mathbb{Z}$ in degree $0$. Then $gf = 1_0$, but $B$ is not isomorphic to $0$ in $\mathsf{K}(\mathsf{Ab})$, since $H^0(B) \neq 0$.
:::

::: solution exr:chcx-vector-spaces
Choose the decomposition of the hint. Then $d$ is $0$ on $B^i \oplus W^i$ and maps $L^i$ isomorphically onto $B^{i+1}$. Let $W$ be the complex with the terms $W^i$ and the differentials $0$. The inclusion $j\colon W \to C$ and the projection $q\colon C \to W$ are morphisms of complexes, and $qj = 1$. Let $s$ on $B^{i+1}$ be the inverse of $d\colon L^i \to B^{i+1}$, and $0$ on $W$ and $L$. On $L^i$ we have $sd = 1$ and $ds = 0$, on $B^i$ we have $ds = 1$ and $sd = 0$, and on $W^i$ both are $0$. So $1 - jq = ds + sd$. And $W^i \cong Z^i/B^i = H^i(C)$.

Let $f\colon C \to C'$ be a quasi-isomorphism. In the homotopy category it is isomorphic to a morphism between complexes with all differentials $0$. On such complexes $H^i$ is the term of degree $i$, so this morphism is an isomorphism in each degree. So $f$ is an isomorphism in the homotopy category.
:::

::: solution exr:chcx-bounded-projective
$Z^{i}(C) = 0$ for $i > n$, and $0$ is projective. Suppose that $Z^{i+1}(C)$ is projective. Since $C$ is acyclic, $B^{i+1}(C) = Z^{i+1}(C)$, and the sequence $0 \to Z^i(C) \to C^i \to Z^{i+1}(C) \to 0$ is exact. It splits, since its last term is projective (@thm:proj-equivalent). So $Z^i(C)$ is a direct summand of the projective module $C^i$, and it is projective (@prop:proj-direct-sum). The splittings give retractions $C^i \to Z^i(C)$ for every $i$, so $C$ is contractible by @exr:chcx-split.
:::

::: solution exr:chcx-signs
For $f$ of degree $n$ the element $df$ has degree $n + 1$, so
$$ d(df) = d_B(d_B f - (-1)^n f d_A) + (-1)^n (d_B f - (-1)^n f d_A) d_A = -(-1)^n d_B f d_A + (-1)^n d_B f d_A = 0 . $$
For $a \in A^i$ the element $da$ has degree $i + 1$, so
$$ d(d(a \otimes b)) = (-1)^{i+1} da \otimes db + (-1)^i da \otimes db = 0 . $$
:::

::: solution exr:chcx-swap
Write $\sigma$ for the map. It is an isomorphism in each degree. For $a \in A^i$ and $b \in B^j$,
$$ d\sigma(a \otimes b) = (-1)^{ij}\bigl(db \otimes a + (-1)^j b \otimes da\bigr), $$
$$ \sigma d(a \otimes b) = (-1)^{(i+1)j}\, b \otimes da + (-1)^{i + i(j+1)}\, db \otimes a . $$
The two agree, since $(i + 1)j = ij + j$ and $i + i(j + 1) = ij + 2i$. Without the sign the map is not a morphism in general. Let $R = \mathbb{Z}$, and let $A = B$ be $\mathbb{Z} \xrightarrow{1} \mathbb{Z}$ in the degrees $0$ and $1$. For the generators $a$ of $A^1$ and $b$ of $B^0$, $d(b \otimes a) = db \otimes a$, but the image of $d(a \otimes b) = -a \otimes db$ is $-db \otimes a$.
:::

::: solution exr:chcx-split
Let $\iota^i\colon Z^i(C) \to C^i$ be the inclusion. Suppose that $1 = ds + sd$. Then $C$ is acyclic, as in @chk:chcx-homotopy. Since $d(ds) = 0$, we have $d^{i-1}s^i = \iota^i r^i$ for some $r^i\colon C^i \to Z^i(C)$. Then $\iota^i r^i \iota^i = ds\iota^i = \iota^i$, so $r^i\iota^i = 1$.

Conversely, let $C$ be acyclic with retractions $r^i$. Write $d^i = \iota^{i+1}e^i$. Then $e^i\colon C^i \to Z^{i+1}(C)$ is epi with the kernel $Z^i(C)$. The morphism $1 - \iota^i r^i$ is $0$ on $Z^i(C)$, so it is $t^{i+1}e^i$ for some $t^{i+1}\colon Z^{i+1}(C) \to C^i$. We have $e^i t^{i+1} e^i = e^i - e^i\iota^i r^i = e^i$, so $e^i t^{i+1} = 1$. Put $s^{i+1} = t^{i+1}r^{i+1}\colon C^{i+1} \to C^i$. Then
$$ s^{i+1}d^i + d^{i-1}s^i = t^{i+1}r^{i+1}\iota^{i+1}e^i + \iota^i e^{i-1} t^i r^i = t^{i+1}e^i + \iota^i r^i = 1 . $$
:::

::: solution exr:chcx-dual-snake
The dual of @eq:chcx-snake-rule reads: if $m\colon \operatorname{coker} a \to T$ is mono, and $y'\colon B' \to T$ and $w'\colon C \to T$ satisfy $y'f' = m\pi$ and $w'g = y'b$, then $m\delta' = w'\kappa$. By the dual of @prop:chcx-covers such $m$, $y'$ and $w'$ exist. Let $p$, $y$ and $w$ be as in the construction of $\delta$, with $gy = \kappa p$ and $f'w = by$. Then
$$ m\delta p = m\pi w = y'f'w = y'by = w'gy = w'\kappa p = m\delta' p . $$
Since $m$ is mono and $p$ is epi, $\delta = \delta'$.
:::

::: solution exr:chcx-two-totals
1. The nonzero terms form a staircase from $C^{0,1}$ up and to the left: $C^{-1,1}$, $C^{-1,2}$, $C^{-2,2}$, and so on. The row $q$ is $C^{-q,q} \to C^{-q+1,q}$ for $q \geq 1$, and the map is the identity of $k$. So all rows are exact.
2. The total complexes have only the degrees $0$ and $1$. Write $x_i$ for the component in $C^{-i,i}$ and $y_i$ for the component in $C^{-i,i+1}$. Then $D$ is $y_0 = x_1$ and $y_i = x_{i+1} + (-1)^i x_i$ for $i \geq 1$. For every sequence $y$ these equations determine $x_1, x_2, \dots$ one after another. So $D$ is bijective on products.
3. On sums $D$ is one to one, as a restriction of the map in part 2. If $y_i = 0$ for all $i > N$, then $x_{i+1} = -(-1)^i x_i$ for $i > N$. So there are signs $\varepsilon_i$, which do not depend on $y$, such that $\varepsilon_i x_i$ is the same element $\lambda(y)$ for all large $i$. The map $\lambda$ is linear, and it is not $0$, since $y = (1, 0, 0, \dots)$ gives $x_i = \pm 1$ for all $i$. The solution $x$ is finite exactly when $\lambda(y) = 0$. So the image of $D$ is $\ker \lambda$, and the cokernel of $D$ is $k$. In the proof of @thm:chcx-acyclic-rows the staircase that starts at $C^{0,1}$ never ends, because there is no $p_0$.
:::

::: solution exr:chcx-keeps-qis
Let $0 \to M' \to M \to M'' \to 0$ be exact, and read it as a complex $C$. It is acyclic, so $0 \to C$ is a quasi-isomorphism. Since $F(0) = 0$, the morphism $0 \to F(C)$ is a quasi-isomorphism. So $F(C)$ is acyclic, that is $0 \to F(M') \to F(M) \to F(M'') \to 0$ is exact.
:::

::: solution exr:chcx-total-rank
1. The rank of a tensor product is the product of the ranks, so it is $2^d$. Let $K_{(j)} = K_1 \otimes_R \cdots \otimes_R K_j$ and $R_j = R/(x_1, \dots, x_j)$. We show by induction that the quotient map $K_{(j)} \to R_j[-j]$ is a quasi-isomorphism. For $j = 0$ this is $R = R$. The terms of $K_{j+1}$ are $R$, so the map $K_{(j)} \otimes_R K_{j+1} \to R_j[-j] \otimes_R K_{j+1}$ is a quasi-isomorphism on rows. By @cor:chcx-rows-qis it is a quasi-isomorphism. The target is $R_j \xrightarrow{\pm x_{j+1}} R_j$ in the degrees $j$ and $j + 1$. This map is one to one, since $R_j$ is a polynomial ring in $x_{j+1}, \dots, x_d$, and its cokernel is $R_{j+1}$. For $j = d$ the cohomology is $R_d = k$ in degree $d$.
2. Multiplication by $x_1$ on the finite dimensional space $H^i(C)$ satisfies a polynomial equation, so a nonzero element of $R$ kills $H^i(C)$. Let $Q$ be the field of fractions. Localization is exact (@prop:injf-localization-exact), so $H^i(C \otimes_R Q) = H^i(C) \otimes_R Q = 0$ (@prop:chcx-exact-functors). By @prop:chcx-euler the alternating sum of the ranks of the $C^i$ is $0$, so their sum is even. It is not $0$, since $H(C) \neq 0$.
3. The project has no single answer. Take a nonzero module of finite length and finite projective dimension over a local ring of dimension $d$. The summary of @walker2017 says that the sum of its Betti numbers is at least $2^d$ in a large number of cases. The summary of @iyengarwalker2018 says that there are finite free complexes whose total rank, or whose total length of homology, is smaller than several conjectures predict. Your report must give the rings, the characteristics and the values of $d$ in both.
:::

::: solution exr:chcx-complexity
This is a sketch of what to expect.

1. The cohomology is $\mathbb{Z}$ in degree $0$ and a free group of rank $\binom{n}{k+1}$ in degree $-k$, for $1 \leq k < n$. Compare the output with this. The matrices have $\binom{n+1}{j}$ rows and only $j + 1$ nonzero entries in a column.
2. The rank modulo $p$ is at most the rank over $\mathbb{Q}$, with equality exactly when $p$ divides no nonzero diagonal entry of the Smith normal form. So the largest rank that you find is a lower bound for the true rank. The rank over $\mathbb{Q}$ minus the rank modulo $p$ is the number of nonzero diagonal entries that $p$ divides. It does not tell which power of $p$ divides them. It says nothing about the primes that you did not try.
3. Compare the methods for matrices with few nonzero entries, and the way in which the paper finds the primes that can occur.
:::

::: solution exr:chcx-compute-derivative
The matrix has the entry $n$ in the place of $x^{n-1}\,dx$ and $x^n$, for $1 \leq n \leq N$, and $0$ elsewhere. Its rank modulo $p$ is the number of $n \leq N$ that $p$ does not divide, that is $N - \lfloor N/p \rfloor$. So $\dim H^0 = N + 1 - (N - \lfloor N/p \rfloor) = \lfloor N/p \rfloor + 1$ and $\dim H^1 = \lfloor N/p \rfloor$. The function `Derivative` of the package builds the matrix, and `RankMod` finds the rank. The test `TestDerivative` compares both for $p = 2, 3, 5, 7$ and $N \leq 20$.
:::

::: solution exr:chcx-lean-homotopy
Mathlib has this statement as a lemma on `Homotopy`.

```lean
import Mathlib

open CategoryTheory

example {V : Type*} [Category V] [Abelian V] {A B : CochainComplex V ℤ}
    (f g : A ⟶ B) (h : Homotopy f g) (i : ℤ) :
    HomologicalComplex.homologyMap f i = HomologicalComplex.homologyMap g i :=
  h.homologyMap_eq i
```
:::
