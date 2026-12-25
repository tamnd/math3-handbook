---
title: When cohomology is enough
---

## Hereditary rings

A complex of abelian groups is the sum of its cohomology groups, each in its degree. The reason is a property of $\mathbb{Z}$ that Chapter 5 has expressed as $\operatorname{Ext}^2 = 0$.

::: definition def:dcat-hereditary (Hereditary ring) {lean="none: the definition is left to a later pass, with the results that use it"}
A ring $R$ is a (left) **hereditary ring** if every submodule of a projective left $R$-module is projective.
:::

If $K \subseteq P$ with $P$ projective, then $K$ is projective exactly when $\operatorname{pd}(P/K) \leq 1$ (@thm:resl-syzygy). Every module is such a quotient. So $R$ is hereditary exactly when $\operatorname{Ext}_R^2(M, N) = 0$ for all $M$ and $N$ (@prop:exto-dimension). Fields and principal ideal domains are hereditary. The rings $\mathbb{Z}/4$ and $k[x, y]$ are not.

::: theorem thm:dcat-hereditary (Complexes over a hereditary ring) {lean="none: the proof is long and is left to a later pass"}
Let $R$ be hereditary, and let $X$ and $Y$ be complexes of $R$-modules.

1. $X \cong \bigoplus_i H^i(X)[-i]$ in $\mathsf{D}(R)$.
2. There is an isomorphism
$$ \operatorname{Hom}_{\mathsf{D}(R)}(X, Y) \cong \prod\nolimits_i \operatorname{Hom}_R(H^i(X), H^i(Y)) \times \prod\nolimits_i \operatorname{Ext}_R^1(H^i(X), H^{i-1}(Y)) . $$ {#eq:dcat-hereditary-hom}
:::

::: proof
*Part 1.* By @thm:dcat-unbounded we may replace $X$ by a complex $P$ with projective terms. The module $B^{i+1} \subseteq P^{i+1}$ is projective, so $d\colon P^i \to B^{i+1}$ has a section. So $P^i = Z^i \oplus L^i$, where $d$ is $0$ on $Z^i$ and maps $L^i$ isomorphically to $B^{i+1} \subseteq Z^{i+1}$. So $P$ is the direct sum of the complexes $L^{i-1} \to Z^i$ in the degrees $i - 1$ and $i$ (@fig:dcat-hereditary). The arrow is mono with the cokernel $H^i(P)$. So this piece is quasi-isomorphic to $H^i(X)[-i]$.

*Part 2.* The complex $\bigoplus_j H^j(Y)[-j]$ has one term in each degree, so it is also the product of the $H^j(Y)[-j]$. By part 1 and @lem:dcat-coproducts the left side is the product of the groups $\operatorname{Hom}(H^i(X)[-i], H^j(Y)[-j]) \cong \operatorname{Ext}_R^{i-j}(H^i(X), H^j(Y))$ over all $i$ and $j$. Only $i - j = 0$ and $i - j = 1$ give nonzero groups.
:::

::: figure fig:dcat-hereditary {fig=a10-dcat-hereditary width=0.95}
A complex of projective modules over a hereditary ring. Left: each term is $Z^i \oplus L^i$, and the differential is an isomorphism from $L^i$ to the coboundaries in $Z^{i+1}$. Right: the same complex as a sum of complexes with two terms, one for each cohomology module.
:::

The isomorphism of part 1 depends on the choice of the $L^i$, so it is not natural. That is why a morphism has the second component in @eq:dcat-hereditary-hom, which cohomology does not see. For free groups of finite rank the proof is an algorithm.

::: algorithm alg:dcat-split (Splitting a complex of free groups)
Input: a bounded complex $C$ of finitely generated free groups, by its matrices. Output: for each $i$ a basis of $C^i$ in two parts $L^i$ and $Z^i$. Here $d$ sends the $j$-th basis element of $L^{i-1}$ to a multiple $t_{ij}$ of the $j$-th basis element of $Z^i$. Then $H^i(C) \cong \bigoplus_j \mathbb{Z}/t_{ij}$, with $t_{ij} = 0$ for the elements of $Z^i$ that are left over.

For $i$ from the lowest degree to the highest:

1. Find the Smith normal form $pd^iq$ of $d^i$ and its rank $r$. The first $r$ columns of $q$ are a basis of $L^i$, and the others are a basis of $Z^i$.
2. Write $d^{i-1}$ as a matrix $m$ from the basis of $L^{i-1}$ to the basis of $Z^i$.
3. Find the Smith normal form of $m$, and change these two bases with it.
:::

```go file=examples/A10/dcat/dcat.go region=split
// The last n-r columns of q are a basis of the cocycles.
_, q, r := normal(c.D(i), c.Dim(i+1), n)
s.Rest[i], s.Cocycles[i] = columns(q, 0, r), columns(q, r, n)
// m is the differential from Rest[i-1] to Cocycles[i].
m := chcx.Mul(inverse(q, n), chcx.Mul(c.D(i-1), s.Rest[i-1], k), k)[r:]
p, v, _ := normal(m, n-r, k)
s.Cocycles[i] = chcx.Mul(s.Cocycles[i], inverse(p, n-r), n-r)
s.Rest[i-1] = chcx.Mul(s.Rest[i-1], v, k)
s.Order[i] = diagonal(chcx.Mul(p, chcx.Mul(m, v, k), k))
```

Step 3 changes the basis of $L^{i-1}$. This does no harm to the step before, because $d^{i-2}$ has its values in $Z^{i-1}$, whose basis stays. The new basis of $Z^i$ does no harm to the next step, since $d^i$ is $0$ on $Z^i$.

## Two cohomology objects

Now let $\mathcal{A}$ be any abelian category with enough injectives or projectives. How far is a complex from the sum of its cohomology?

::: proposition prop:dcat-two-degrees (The class of a complex) {lean="none: the proof is long and is left to a later pass"}
Let $m \geq 1$, and let $X$ be a complex with $H^0(X) = A$, $H^m(X) = B$ and no other cohomology.

1. The third morphism of the truncation triangle of $X$ is a class $e(X) \in \operatorname{Hom}(B[-m], A[1]) = \operatorname{Ext}^{m+1}(B, A)$. The complex $X$ is isomorphic to $A \oplus B[-m]$ in $\mathsf{D}(\mathcal{A})$ exactly when $e(X) = 0$.
2. Let $X$ be a complex $X^0 \to X^1$, so $m = 1$. Then $e(X)$ is, up to sign, the class in $\operatorname{Ext}^2(B, A)$ of the exact sequence $0 \to A \to X^0 \to X^1 \to B \to 0$.
:::

::: proof
*Part 1.* We have $\tau^{\le 0}X \cong A$ and $\tau^{\ge 1}X \cong B[-m]$. If $e(X) = 0$, then $X \cong A \oplus B[-m]$ by @prop:tria-mono-splits and @exr:tria-split. The truncation triangle is natural in $X$. So an isomorphism from $X$ to $A \oplus B[-m]$ carries $e(X)$ to the class of the sum, which is $0$.

*Part 2.* Let $K$ be the image of $d$. The complex $K \to X^1$ in the degrees $0$ and $1$ is a quotient of $X$ with the kernel $A$, and it is quasi-isomorphic to $B[-1]$. So $e(X)$ is the third morphism of the triangle of $0 \to A \to X \to (K \to X^1) \to 0$. Projection to degree $0$ is a morphism from this sequence to $0 \to A \to X^0 \to K \to 0$. By @thm:dcat-triangulated the third morphisms agree with it. So $e(X)$ is the composite of the projection $(K \to X^1) \to K$ and the class of the second sequence. Up to sign the projection is the class of $0 \to K \to X^1 \to B \to 0$, shifted by $-1$. The composite is the Yoneda product of the two classes by @thm:dcat-ext.
:::

::: example ex:dcat-z4-complex (Two rings, two answers)
Let $X$ be the complex $\mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4$ in the degrees $0$ and $1$. Its cohomology is $\mathbb{Z}/2$ in both degrees. Over $\mathbb{Z}$ it is isomorphic to $\mathbb{Z}/2 \oplus \mathbb{Z}/2[-1]$ by @thm:dcat-hereditary.

Over $\mathbb{Z}/4$ the complex $X$ is a bounded complex of free modules. So $\operatorname{Hom}_{\mathsf{D}(\mathbb{Z}/4)}(X, \mathbb{Z}/2[n])$ is the cohomology of $\operatorname{Hom}^\bullet(X, \mathbb{Z}/2)$, and it is $0$ for $n > 0$. For the sum we find $\operatorname{Ext}^n(\mathbb{Z}/2, \mathbb{Z}/2) \oplus \operatorname{Ext}^{n+1}(\mathbb{Z}/2, \mathbb{Z}/2)$, which has order $4$ for every $n \geq 0$. So $X$ is not the sum, and $e(X)$ is the nonzero element of $\operatorname{Ext}^2_{\mathbb{Z}/4}(\mathbb{Z}/2, \mathbb{Z}/2)$. The sequence $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$ is the splice of the extension $\mathbb{Z}/4$ with itself. So the morphism $h$ of @ex:dcat-extension satisfies $h[1]h \neq 0$ over $\mathbb{Z}/4$.
:::

::: example ex:dcat-two-variables (Two variables)
Let $R = k[x, y]$ for a field $k$, and let $X$ be the complex
$$ R/(x^2, y) \to R/(x, y^2) , \qquad 1 \mapsto y , $$ {#eq:dcat-two-variables}
in the degrees $0$ and $1$. The first module has the basis $1, x$, the second one $1, y$. The kernel is spanned by $x$ and the cokernel by $1$, so $H^0(X) \cong H^1(X) \cong k$. We find the class in $\operatorname{Ext}_R^2(k, k)$ with the Koszul resolution $K$ of Chapter 5. It is $R \to R^2 \to R$, where $de = x\,e_y - y\,e_x$, $de_x = x$ and $de_y = y$. A morphism to the exact sequence is
$$ \varphi_0(1) = 1 , \qquad \varphi_1(e_x) = 0 , \quad \varphi_1(e_y) = 1 , \qquad \varphi_2(e) = x . $$
So $e$ goes to a generator of the kernel $k$. The differentials of $\operatorname{Hom}(K, k)$ are $0$, so the class is not $0$, and $X$ is not isomorphic to $k \oplus k[-1]$. But over each of the rings $k[x]$ and $k[y]$ the same complex splits (@fig:dcat-not-split).
:::

::: figure fig:dcat-not-split {fig=a10-dcat-not-split width=0.95}
The complex @eq:dcat-two-variables. From the generator of $H^1$ one step with $y$ goes to the image of $d$. Back along $d$ and one step with $x$ leads to the generator of $H^0$. Each step is an extension of $k$ by $k$, and the class in $\operatorname{Ext}_R^2(k, k)$ is their product.
:::

::: check chk:dcat-hereditary
1. Which complexes of abelian groups are isomorphic in $\mathsf{D}(\mathsf{Ab})$ to a complex with zero differentials?
2. Find $\operatorname{Hom}_{\mathsf{D}(\mathsf{Ab})}(X, X)$ for $X = \mathbb{Z}/2 \oplus \mathbb{Z}/2[-1]$.
3. Let $X$ have $H^0(X) = \mathbb{Z}/2$, $H^1(X) = \mathbb{Z}/2$ and no other cohomology over $\mathbb{Z}/4$. How many isomorphism classes of such $X$ are there?
:::
