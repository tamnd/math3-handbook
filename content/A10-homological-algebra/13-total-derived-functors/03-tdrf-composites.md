---
title: Composites
---

## One isomorphism

Let $F\colon \mathcal{A} \to \mathcal{B}$ and $G\colon \mathcal{B} \to \mathcal{C}$ be additive functors. The groups $R^iG(R^jF(A))$ do not determine $R^n(GF)(A)$, and Chapter 10 needed a spectral sequence. For the functors on derived categories there is an isomorphism. We state it for $\mathsf{K}^+$. The same proof works for $\mathsf{K}(R)$ and on the left.

::: theorem thm:tdrf-composite (Derived functor of a composite) {lean="none: Mathlib has the comparison morphism for a composite of derived functors, but not the condition on adapted classes that makes it an isomorphism"}
Let $\mathcal{L}$ be an adapted class for $F$ on $\mathsf{K}^+(\mathcal{A})$ and $\mathcal{M}$ an adapted class for $G$ on $\mathsf{K}^+(\mathcal{B})$, and suppose that $F(L) \in \mathcal{M}$ for all $L \in \mathcal{L}$. Then $\mathcal{L}$ is adapted for $GF$, and there is a canonical isomorphism
$$ \zeta\colon \mathbf{R}(GF) \to \mathbf{R}G \circ \mathbf{R}F . $$ {#eq:tdrf-composite}
:::

::: proof
Let $L \in \mathcal{L}$ be acyclic. Then $F(L)$ is $0$ in $\mathsf{D}(\mathcal{B})$, so it is acyclic. It is in $\mathcal{M}$, so $G(F(L)) = 0$ in $\mathsf{D}(\mathcal{C})$. This is condition 2 for $GF$, and condition 1 does not depend on the functor. So $\mathbf{R}(GF)$ exists.

The two transformations $\eta$ give a natural composite $GF(A) \to \mathbf{R}G(F(A)) \to \mathbf{R}G(\mathbf{R}F(A))$. By the universal property it is $\zeta_A\eta_A$ for exactly one $\zeta$. For $L \in \mathcal{L}$ the first map is an isomorphism because $F(L) \in \mathcal{M}$, and the second one because $L \in \mathcal{L}$. Also $\eta_L$ is an isomorphism for $GF$. So $\zeta_L$ is an isomorphism, and each object of $\mathsf{D}^+(\mathcal{A})$ is isomorphic to such an $L$.
:::

Let $F$ and $G$ be left exact, and let $\mathcal{A}$ and $\mathcal{B}$ have enough injectives. By @prop:tdrf-classes the hypothesis holds if $F$ sends injective objects to $G$-acyclic objects. This is the condition of @thm:grss-grothendieck. It cannot be left out (@fig:tdrf-composite).

::: example ex:tdrf-no-composite (A composite that fails)
Let $F = G = \operatorname{Hom}(\mathbb{Z}/2, -)$ on abelian groups. A group $V$ with $2V = 0$ has $F(V) = V$, so $GF = F$ and $\mathbf{R}(GF) = \mathbf{R}F$. The group $\mathbb{Q}/\mathbb{Z}$ is injective, so $\mathbf{R}(GF)(\mathbb{Q}/\mathbb{Z}) = \mathbf{R}F(\mathbb{Q}/\mathbb{Z}) = \mathbb{Z}/2$. But $\mathbf{R}G(\mathbb{Z}/2)$ has the cohomology $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}/2) = \mathbb{Z}/2$ and $\operatorname{Ext}^1(\mathbb{Z}/2, \mathbb{Z}/2) = \mathbb{Z}/2$. The injective group $\mathbb{Q}/\mathbb{Z}$ goes to $\mathbb{Z}/2$, which is not $G$-acyclic.
:::

::: figure fig:tdrf-composite {fig=a10-tdrf-composite width=0.95}
The hypothesis on a composite. The class $\mathcal{L}$ must land in $\mathcal{M}$, then one resolution of $A$ serves both functors. Below: $\mathbb{Q}/\mathbb{Z}$ lands outside, at $\mathbb{Z}/2$, and a second resolution is necessary.
:::

## The spectral sequence behind it

The truncations of $B = \mathbf{R}F(A)$ give a spectral sequence with the same page $2$ and the same limit as that of Grothendieck (@fig:tdrf-truncation).

::: theorem thm:tdrf-spectral (Spectral sequence of the truncations) {lean="none: the statement uses the spectral sequence of the truncations of a complex, which Mathlib does not have"}
Let $G\colon \mathcal{B} \to \mathcal{C}$ be left exact, let $\mathcal{B}$ have enough injectives, and let $B$ be a complex in $\mathcal{B}$ with $H^i(B) = 0$ for $i < 0$. There is a natural convergent first quadrant spectral sequence
$$ E_2^{a,b} = R^aG(H^b(B)) \Rightarrow H^{a+b}(\mathbf{R}G(B)) . $$ {#eq:tdrf-spectral}
For $B = \mathbf{R}F(A)$ with $A$ in $\mathcal{A}$, under the hypothesis of @thm:grss-grothendieck, it is $R^aG(R^bF(A)) \Rightarrow R^{a+b}(GF)(A)$.
:::

::: proof
The map $B \to \tau^{\geq 0}B$ is a quasi-isomorphism. So we may replace $B$ by $\tau^{\geq 0}B$, which is bounded below, and $\mathbf{R}G(B)$ is defined. Write $T = \mathbf{R}G$ and $B_p = \tau^{\leq -p}B$ for $p \in \mathbb{Z}$. By @prop:chcx-truncation the quotient $B_p/B_{p+1}$ is quasi-isomorphic to $H^{-p}(B)[p]$. So there is a triangle
$$ B_{p+1} \to B_p \to H^{-p}(B)[p] \to B_{p+1}[1] , $$ {#eq:tdrf-truncation-triangle}
and it is natural in $B$. Put
$$ D^{p,q} = H^{p+q}(T(B_p)), \qquad E^{p,q} = H^{p+q}\bigl(T(H^{-p}(B)[p])\bigr) = R^{2p+q}G(H^{-p}(B)) . $$
*The couple.* The long exact cohomology sequences of $T$ applied to @eq:tdrf-truncation-triangle form an exact couple, with $i$ of bidegree $(-1, 1)$, $j$ of bidegree $(0, 0)$ and $k$ of bidegree $(1, 0)$. The proof of @thm:spsq-derived-couple works in the abelian category $\mathcal{C}$, with the covers of Chapter 1 in place of elements. So the couple gives pages $E_r$ for $r \geq 1$ with $d_r$ of bidegree $(r, 1-r)$.

*The indices.* Put $E_{r+1}^{a,b} = E_r^{p,q}$ for $p = -b$ and $q = a + 2b$. Then $a = 2p + q$ and $a + b = p + q$, so page $1$ of the couple becomes $R^aG(H^b(B))$ on page $2$. The differential $d_r$ changes $b = -p$ by $-r$ and $a = 2p + q$ by $r + 1$. This is the rule @eq:spsq-bidegree for page $r + 1$.

*Convergence.* Let $n = p + q$. We have $B_p = 0$ in $\mathsf{D}(\mathcal{B})$ for $p > 0$. The third object of $B_p \to B$ is $\tau^{\geq 1-p}B$, and it has a resolution by injectives in the degrees $\geq 1 - p$. So $D^{p,n-p} \to H^n(T(B))$ is an isomorphism for $p \leq -n$. Let $\Phi^p$ be the image of $D^{p,n-p}$ in $H^n(T(B))$. This is a finite filtration, with $\Phi^{-n} = H^n(T(B))$ and $\Phi^1 = 0$. For large $r$ @eq:spsq-explicit has the numerator $\ker k = \operatorname{im} j$ and the denominator $j(\ker(D^{p,q} \to H^n(T(B))))$. As $\ker j = iD^{p+1,q-1}$, the quotient is $\Phi^p/\Phi^{p+1}$.

For $B = \mathbf{R}F(A)$ the limit is $H^n(\mathbf{R}G(\mathbf{R}F(A))) \cong R^n(GF)(A)$ by @thm:tdrf-composite.
:::

::: figure fig:tdrf-truncation {fig=a10-tdrf-truncation width=0.9}
The complex $B$ is built from its cohomology objects by the truncations $B_p$. The functor $\mathbf{R}G$ turns each block $H^b(B)[-b]$ into the row $b$ of page $2$, and the triangles between the blocks give the differentials.
:::

The spectral sequence sees the blocks and the triangles between them one page at a time. The complex $\mathbf{R}G(B)$ has all of it.

::: check chk:tdrf-composites
1. Let $G$ be exact. What does @thm:tdrf-composite say?
2. Suppose that $H^b(B) = 0$ for $b \neq 0, 1$. Which differentials of @eq:tdrf-spectral can be different from $0$, and what is the resulting long exact sequence?
3. Write the two sides of @eq:tdrf-spectral for $G = \operatorname{Hom}(\mathbb{Z}/2, -)$ and $B = \mathbf{R}G(\mathbb{Q}/\mathbb{Z})$.
:::
