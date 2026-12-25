---
title: The Hom complex and the tensor product
---

## The Hom complex

Morphisms and homotopies have one common home. A family of morphisms $A^i \to B^{i+n}$ is a map of degree $n$: for $n = 0$ it may be a morphism of complexes, and for $n = -1$ it may be a homotopy.

::: definition def:chcx-hom-complex (Hom complex)
Let $A$ and $B$ be complexes in an additive category. The **Hom complex** $\operatorname{Hom}^\bullet(A, B)$ is the complex of abelian groups with
$$ \operatorname{Hom}^n(A, B) = \prod_{i \in \mathbb{Z}} \operatorname{Hom}(A^i, B^{i+n}), \qquad d(f) = d_B f - (-1)^n f d_A \ \text{ for } f \in \operatorname{Hom}^n(A, B) . $$ {#eq:chcx-hom-complex}
:::

::: lean def:chcx-hom-complex
:::

The sign makes $d^2 = 0$: in $d(d(f))$ the two terms $d_B f d_A$ have opposite signs (@exr:chcx-signs). It follows the *rule of signs*: when a symbol of degree $p$ moves past a symbol of degree $q$, the sign $(-1)^{pq}$ appears. The differential has degree $1$. In terms of elements, @eq:chcx-hom-complex says
$$ d(f(a)) = (df)(a) + (-1)^n f(da) . $$ {#eq:chcx-leibniz-hom}

::: theorem thm:chcx-hom-cohomology (Cohomology of the Hom complex) {lean="none: Mathlib has the Hom complex, but not the identification of its cohomology with morphisms in the homotopy category in this form"}
For all complexes $A$ and $B$ in an additive category and every $n$,
$$ Z^n \operatorname{Hom}^\bullet(A, B) = \operatorname{Hom}_{\mathsf{Ch}(\mathcal{A})}(A, B[n]), \qquad H^n \operatorname{Hom}^\bullet(A, B) = \operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(A, B[n]) . $$
:::

::: proof
An element $f$ of degree $n$ is a family of morphisms $A^i \to B^{i+n} = B[n]^i$. It is a cocycle when $d_B f = (-1)^n f d_A$, that is when $(-1)^n d_B f = f d_A$. Since $d_{B[n]} = (-1)^n d_B$, this says that $f\colon A \to B[n]$ is a morphism of complexes.

Let $g$ have degree $n - 1$, so $g$ is a family of morphisms $A^i \to B[n]^{i-1}$. Put $s = (-1)^n g$. Then
$$ d(g) = d_B g + (-1)^n g d_A = d_{B[n]} s + s d_A . $$
So the coboundaries of degree $n$ are the morphisms $A \to B[n]$ that are homotopic to $0$.
:::

::: example ex:chcx-hom-small (Homotopy classes of order two)
Let $C$ be $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ in the degrees $0$ and $1$. Then $\operatorname{Hom}^\bullet(C, C)$ is $\mathbb{Z} \to \mathbb{Z}^2 \to \mathbb{Z}$ in the degrees $-1, 0, 1$, with $d(s) = (2s, 2s)$ and $d(a, b) = 2a - 2b$. So $H^{-1} = 0$, $H^0 = \mathbb{Z}/2$ and $H^1 = \mathbb{Z}/2$. The value of $H^0$ is the group of @ex:chcx-contractions.
:::

For an object $M$ in degree $0$, the complex $\operatorname{Hom}^\bullet(M, B)$ is $\operatorname{Hom}(M, B^\bullet)$ with the differential $d_B f$. The complex $\operatorname{Hom}^\bullet(A, M)$ has the group $\operatorname{Hom}(A^{-n}, M)$ in degree $n$, and its differential is $f \mapsto (-1)^{n+1} f d_A$. G5 and many other books leave out this sign. This changes neither the cocycles nor the coboundaries.

## The tensor product

::: definition def:chcx-tensor-complex (Tensor product of complexes) {lean="none: Mathlib has no the tensor product of complexes"}
Let $R$ be a ring, $A$ a complex of right $R$-modules and $B$ a complex of left $R$-modules. The **tensor product of complexes** $A \otimes_R B$ is the complex of abelian groups with
$$ (A \otimes_R B)^n = \bigoplus_{i + j = n} A^i \otimes_R B^j, \qquad d(a \otimes b) = da \otimes b + (-1)^i a \otimes db \ \text{ for } a \in A^i . $$ {#eq:chcx-tensor}
:::

The differential passes $a$ to reach $b$, so the sign is $(-1)^i$. If $A$ is a complex of $(S, R)$-bimodules, then $A \otimes_R B$ is a complex of left $S$-modules. The same holds on the right for $B$. For commutative $R$ the two orders agree up to a sign: $a \otimes b \mapsto (-1)^{ij} b \otimes a$ is an isomorphism $A \otimes_R B \cong B \otimes_R A$ (@exr:chcx-swap).

::: theorem thm:chcx-adjunction (Tensor-Hom adjunction for complexes) {lean="none: the statement uses the tensor product of complexes, which Mathlib does not have"}
Let $R$ and $S$ be rings.

1. Let $A$ be a complex of right $R$-modules, $B$ a complex of $(R, S)$-bimodules and $C$ a complex of right $S$-modules. Then
$$ \Psi\colon \operatorname{Hom}^\bullet_S(A \otimes_R B, C) \to \operatorname{Hom}^\bullet_R(A, \operatorname{Hom}^\bullet_S(B, C)), \qquad \Psi(f)(a)(b) = f(a \otimes b), $$
is an isomorphism of complexes.
2. Let $M$ be a complex of $(S, R)$-bimodules, $N$ a complex of left $R$-modules and $P$ a complex of left $S$-modules. Then
$$ \Phi\colon \operatorname{Hom}^\bullet_S(M \otimes_R N, P) \to \operatorname{Hom}^\bullet_R(N, \operatorname{Hom}^\bullet_S(M, P)), \qquad \Phi(f)(y)(m) = (-1)^{|m||y|} f(m \otimes y), $$
is an isomorphism of complexes. Here $|m|$ and $|y|$ are the degrees of $m$ in $M$ and $y$ in $N$.
:::

::: proof
For part 1, fix the degree $n$ of $f$. The left group is the product of the $\operatorname{Hom}_S(A^i \otimes_R B^j, C^{i+j+n})$ over all $i$ and $j$. The right group is the product of the $\operatorname{Hom}_R(A^i, \operatorname{Hom}_S(B^j, C^{i+j+n}))$. In each factor $\Psi$ is the adjunction of modules, so it is an isomorphism of groups. For the differentials let $a \in A^i$. Then $\Psi(f)(a)$ has degree $n + i$, and
$$ \begin{aligned} (d\Psi(f))(a)(b) &= \bigl(d(\Psi(f)(a))\bigr)(b) - (-1)^n \Psi(f)(da)(b) \\ &= d f(a \otimes b) - (-1)^{n+i} f(a \otimes db) - (-1)^n f(da \otimes b) \\ &= d f(a \otimes b) - (-1)^n f(d(a \otimes b)) = \Psi(df)(a)(b) . \end{aligned} $$

For part 2 read left modules as right modules over the opposite rings. The map $y \otimes m \mapsto (-1)^{|m||y|} m \otimes y$ is an isomorphism of complexes from $N \otimes_{R^{\mathrm{op}}} M$ to $M \otimes_R N$, by the computation of @exr:chcx-swap. Compose $f$ with it and apply part 1 to $N$, $M$ and $P$.
:::

Part 1 has no sign, since the order of $f$, $a$ and $b$ is the same on both sides. In part 2, which is the form of A6 (@thm:hadj-adjunction), $m$ and $y$ change places. By @thm:chcx-hom-cohomology in degree $0$, both parts are also adjunctions of functors on the homotopy categories.

## Shifts in both constructions

::: proposition prop:chcx-shift-signs (Shifts of the Hom complex and the tensor product) {lean="none: the statement uses the tensor product of complexes, which Mathlib does not have"}
There are natural isomorphisms of complexes

1. $\operatorname{Hom}^\bullet(A, B[1]) = \operatorname{Hom}^\bullet(A, B)[1]$, without a sign;
2. $A[1] \otimes_R B = (A \otimes_R B)[1]$, without a sign;
3. $\operatorname{Hom}^\bullet(A[1], B) \cong \operatorname{Hom}^\bullet(A, B)[-1]$, by $(-1)^n$ in degree $n$;
4. $A \otimes_R B[1] \cong (A \otimes_R B)[1]$, by $(-1)^i$ on $A^i \otimes_R B[1]^j$.
:::

::: proof
The groups agree in each degree, so we compare differentials. In part 1, for $f$ of degree $n$ on the left, $d_{B[1]}f - (-1)^n f d_A = -(d_B f - (-1)^{n+1} f d_A)$, and this is the differential of $\operatorname{Hom}^\bullet(A, B)[1]$. In part 2, $a \in A^{i+1}$ has degree $i$ in $A[1]$, and $-da \otimes b + (-1)^i a \otimes db = -\bigl(da \otimes b + (-1)^{i+1} a \otimes db\bigr)$.

In part 3 the differential on the left is $d_B f + (-1)^n f d_A$, and on the right it is $-(d_B f + (-1)^n f d_A)$. So the two differentials are opposite, and $(-1)^n$ exchanges them. In part 4 the differential on the left is $da \otimes b - (-1)^i a \otimes db$, and on the right it is $-da \otimes b - (-1)^i a \otimes db$. The first term changes $i$ by $1$ and the second does not. So $(-1)^i$ turns one differential into the other.
:::

The signs in 3 and 4 follow the rule: the shift passes $f$, or it passes $a$.

::: check chk:chcx-hom-tensor
1. Let $A$ and $B$ be complexes, and let $f \in \operatorname{Hom}^0(A, B)$. When is $f$ a morphism of complexes, and when is it homotopic to $0$?
2. Let $C$ be the complex of @ex:chcx-hom-small. Write the differential of $C \otimes_{\mathbb{Z}} C$ on $C^1 \otimes C^0$ and on $C^0 \otimes C^1$.
3. Let $\mathbb{Z}[1]$ be the group $\mathbb{Z}$ in degree $-1$. Why is $\mathbb{Z}[1] \otimes_{\mathbb{Z}} C = C[1]$, with the sign of the shift?
:::
