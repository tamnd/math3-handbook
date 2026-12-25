---
title: Duality and base change
---

## The dual of a perfect complex

For a complex $X$ of left $R$-modules let
$$ X^\vee = \mathbf{R}\operatorname{Hom}_R(X, R) . $$ {#eq:tdrf-dual}
It is a complex of right $R$-modules, with $(\xi r)(x) = \xi(x)r$. In the same way a complex of right modules has a dual of left modules. For a finitely generated projective module, $P^\vee$ is the dual module in degree $0$. The rules of finite-dimensional linear algebra extend to perfect complexes (@def:dcat-perfect).

::: theorem thm:tdrf-perfect-dual (Duals of perfect complexes) {lean="none: the statement uses perfect complexes, which Mathlib does not have"}
Let $P$ be a perfect complex of left $R$-modules.

1. $P^\vee$ is a perfect complex of right $R$-modules, and there is a natural isomorphism $P \to P^{\vee\vee}$ in $\mathsf{D}(R)$.
2. For every $X$ in $\mathsf{D}(R)$ there is a natural isomorphism
$$ P^\vee \otimes^{\mathbf{L}}_R X \cong \mathbf{R}\operatorname{Hom}_R(P, X) . $$ {#eq:tdrf-evaluation}
:::

::: proof
We may take $P$ as a bounded complex of finitely generated projective modules. Then $P^\vee = \operatorname{Hom}^\bullet_R(P, R)$, with the term $\operatorname{Hom}_R(P^{-n}, R)$ in degree $n$. These are finitely generated projective right modules, since $R$ goes to $R$ and direct sums go to direct sums. Also $P$ and $P^\vee$ are K-projective.

*Part 2.* For $\xi$ in $P^\vee$ and $x$ in $X$ put
$$ \vartheta(\xi \otimes x)(p) = (-1)^{|x||p|}\xi(p)x . $$ {#eq:tdrf-evaluation-sign}
This is a morphism $P^\vee \otimes_R X \to \operatorname{Hom}^\bullet_R(P, X)$. To check it, let $|\xi| = m$ and $|x| = j$. In $\vartheta(d(\xi \otimes x))$ the term $\xi(p)\,dx$ has the sign $(-1)^m(-1)^{(j+1)m} = (-1)^{jm}$, because $|p| = -m$ there. This is the sign in $d(\vartheta(\xi \otimes x)(p))$. The term $\xi(dp)x$ has the sign $-(-1)^m(-1)^{j(m+1)}$ in $\vartheta(d\xi \otimes x)$. In $-(-1)^{m+j}\vartheta(\xi \otimes x)(dp)$ it has the sign $-(-1)^{m+j}(-1)^{jm}$, which is the same.

In each degree $\vartheta$ is a finite direct sum of maps $\operatorname{Hom}_R(P^i, R) \otimes_R X^j \to \operatorname{Hom}_R(P^i, X^j)$. Such a map is bijective for $P^i = R$, so it is for finite sums and their direct summands. So $\vartheta$ is an isomorphism of complexes.

*Part 1.* The map $\operatorname{ev}(p)(\xi) = (-1)^{|p||\xi|}\xi(p)$ is a morphism $P \to P^{\vee\vee}$, by the same kind of count. In each degree it is, up to a sign, the map from a finitely generated projective module to its second dual. It is an isomorphism for $R$, so it is one for all of these modules.
:::

::: example ex:tdrf-dual-cyclic (The dual of a finite cyclic group)
Let $R = \mathbb{Z}$ and $P = (\mathbb{Z} \xrightarrow{n} \mathbb{Z})$ in the degrees $-1$ and $0$, a resolution of $\mathbb{Z}/n$. Then $P^\vee$ is $\mathbb{Z} \xrightarrow{-n} \mathbb{Z}$ in the degrees $0$ and $1$, so
$$ \mathbf{R}\operatorname{Hom}(\mathbb{Z}/n, \mathbb{Z}) \cong \mathbb{Z}/n[-1] . $$ {#eq:tdrf-dual-cyclic}
The dual module $\operatorname{Hom}(\mathbb{Z}/n, \mathbb{Z})$ is $0$ and forgets the group. The dual complex does not forget it, and the second dual is $\mathbb{Z}/n$ again (@fig:tdrf-dual).
:::

::: figure fig:tdrf-dual {fig=a10-tdrf-dual width=0.9}
Duality is a mirror at degree $0$. The complex $P$ of $\mathbb{Z}/n$ is in the degrees $-1$ and $0$. Its mirror image has the cohomology $\mathbb{Z}/n$ in degree $1$, and a second reflection gives a complex isomorphic to $P$.
:::

@exr:tdrf-duality-groups treats all complexes with finitely generated cohomology groups.

## Change of rings

Let $\varphi\colon R \to S$ be a homomorphism of rings. A complex of $S$-modules is a complex of $R$-modules by $\varphi$, and this restriction $\mathsf{D}(S) \to \mathsf{D}(R)$ is exact. In the other direction we have $S \otimes^{\mathbf{L}}_R -$.

::: proposition prop:tdrf-base-change (Projection formula and base change) {lean="none: the statement uses the derived tensor product of complexes of modules, which Mathlib does not have"}
1. $S \otimes^{\mathbf{L}}_R -\colon \mathsf{D}(R) \to \mathsf{D}(S)$ is left adjoint to the restriction, and it sends perfect complexes to perfect complexes.
2. The **projection formula in the derived category** holds: for $M$ in $\mathsf{D}(S^{\mathrm{op}})$ and $A$ in $\mathsf{D}(R)$
$$ M \otimes^{\mathbf{L}}_S (S \otimes^{\mathbf{L}}_R A) \cong M \otimes^{\mathbf{L}}_R A . $$ {#eq:tdrf-projection}
3. Let $R$ be commutative, let $R'$ and $S$ be commutative $R$-algebras, and let $S' = R' \otimes_R S$. If $\operatorname{Tor}_i^R(R', S) = 0$ for all $i > 0$, then for all $N$ in $\mathsf{D}(S)$
$$ R' \otimes^{\mathbf{L}}_R N \cong S' \otimes^{\mathbf{L}}_S N \quad \text{in } \mathsf{D}(R') . $$ {#eq:tdrf-base-change}
:::

@exr:tdrf-base-change asks for the proof. The first part is @thm:tdrf-adjunction for the bimodule $M = S$. The spectral sequence @eq:dbcx-change-tor of Chapter 9 is what remains of @eq:tdrf-projection when we know only the cohomology of $S \otimes^{\mathbf{L}}_R A$.

::: example ex:tdrf-base-change (The condition on Tor)
Let $R = \mathbb{Z}$ and $R' = S = N = \mathbb{Z}/2$, so $S' = \mathbb{Z}/2$. Then $S' \otimes^{\mathbf{L}}_S N = \mathbb{Z}/2$, since $S$ is a field. But $R' \otimes^{\mathbf{L}}_R N \cong \mathbb{Z}/2 \oplus \mathbb{Z}/2[1]$. Here $\operatorname{Tor}_1^{\mathbb{Z}}(\mathbb{Z}/2, \mathbb{Z}/2) \neq 0$, and @eq:tdrf-base-change fails.
:::

::: check chk:tdrf-duality
1. Find $(P[1])^\vee$ for a perfect complex $P$.
2. Let $P$ be perfect. Show that $\mathbf{R}\operatorname{Hom}_R(P, -)$ sends a direct sum of complexes to the direct sum of the values.
3. Let $R = \mathbb{Z}/4$. Show that $\mathbb{Z}/2$ is isomorphic to its second dual in $\mathsf{D}(R)$. Is it a perfect complex?
:::
