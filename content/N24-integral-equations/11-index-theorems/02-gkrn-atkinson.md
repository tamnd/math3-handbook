---
title: Invertible modulo compact operators
---

To find the index of an operator from the definition we must know its null space and its range. This section gives a test that needs neither of them. An operator is a Fredholm operator exactly when it has an inverse up to compact operators.

## Atkinson's theorem

::: theorem thm:gkrn-atkinson (Atkinson's theorem) {lean="none: Mathlib has the version with an inverse modulo operators of finite rank, but not the one with compact operators"}
Let $X$ and $Y$ be Banach spaces and $A \in B(X, Y)$. The following are equivalent.

1. $A$ is a Fredholm operator.
2. There is an operator $B \in B(Y, X)$ such that $I - BA$ and $I - AB$ have finite rank.
3. There are operators $B_1, B_2 \in B(Y, X)$ such that $I - B_1 A$ and $I - A B_2$ are compact.
:::

::: proof
The two halves are inside the proof of @thm:fred-index-stable. We recall them.

*From 1 to 2.* Let $A$ be a Fredholm operator. Its range is closed by @lem:fred-closed-range. The null space has a closed complement $X_1$, and the range has a complement $Y_1$ of finite dimension. Then $A$ maps $X_1$ bijectively onto $\operatorname{ran} A$. The inverse of this map is bounded (@thm:omap-bounded-inverse). Let $Q$ be the bounded projection of $Y$ onto $\operatorname{ran} A$ along $Y_1$, and let $B = (A|_{X_1})^{-1} Q$. Then
$$ BA = I - P_1 , \qquad AB = I - P_2 , $$ {#eq:gkrn-generalized-inverse}
where $P_1$ is the projection onto $\ker A$ along $X_1$, and $P_2 = I - Q$ is the projection onto $Y_1$ along $\operatorname{ran} A$. Both have finite rank, namely $\dim \ker A$ and $\operatorname{codim} \operatorname{ran} A$.

*From 2 to 3.* Operators of finite rank are compact.

*From 3 to 1.* Let $K_1 = I - B_1 A$ and $K_2 = I - A B_2$. If $Ax = 0$, then $K_1 x = x$. So $\ker A \subseteq \ker(I - K_1)$, and this space has finite dimension by @thm:fred-riesz. For the range, $\operatorname{ran} A \supseteq \operatorname{ran} (A B_2) = \operatorname{ran} (I - K_2)$, and this range has finite codimension by @prop:fred-solvability.
:::

The equivalence is **Atkinson's theorem**. In part 3 the operators $B_1$ and $B_2$ can be different, but they are equal up to a compact operator (@exr:gkrn-two-inverses). So $B_1$ satisfies both conditions, and $B_2$ does too. In @sec:siec-regularizer an operator $B$ with this property has the name [[regularizer]]. There we needed only one half of the theorem, from a regularizer to the Fredholm property. Now we have the converse, and the converse gives necessary conditions. If $A$ is a Fredholm operator, then there *is* a $B$ with $BA = I + \text{compact}$, and we can test this equation with functions of our choice.

::: corollary cor:gkrn-adjoint (The adjoint operator) {lean="none: rests on thm:gkrn-atkinson"}
Let $H$ be a Hilbert space and $A \in B(H)$. Then $A$ is a Fredholm operator if and only if $A^*$ is one. In this case $\operatorname{codim} \operatorname{ran} A = \dim \ker A^*$ and $\operatorname{ind} A^* = -\operatorname{ind} A$.
:::

::: proof
If $I - BA$ and $I - AB$ are compact, then their adjoints $I - A^* B^*$ and $I - B^* A^*$ are compact (@thm:fred-schauder). So $A^*$ is a Fredholm operator, and the converse follows from $A^{**} = A$. The range of $A$ is closed, and its orthogonal complement is $\ker A^*$. So the codimension is $\dim \ker A^*$. The same holds with $A$ and $A^*$ exchanged. This gives the sign.
:::

## The Calkin algebra

Let $H$ be a Hilbert space of infinite dimension, and let $\mathcal{K}$ be the set of compact operators on $H$. It is a closed two-sided ideal of $B(H)$ (@prop:fred-ideal). So we can compute with operators and ignore compact differences, in the same way as we compute with integers modulo $n$.

::: definition def:gkrn-calkin (Calkin algebra) {lean="none: Mathlib has the quotient of a normed ring by a closed ideal, but no name for this algebra"}
The **Calkin algebra** of $H$ is the quotient $B(H) / \mathcal{K}$. We write $[A] = A + \mathcal{K}$ for the class of $A$. The operations are $[A] + [B] = [A + B]$, $[A][B] = [AB]$ and $[A]^* = [A^*]$, and the norm is the quotient norm (@def:bsp-quotient-norm)
$$ \lVert [A] \rVert = \inf_{K \in \mathcal{K}} \lVert A + K \rVert . $$ {#eq:gkrn-calkin-norm}
:::

The product does not depend on the choice of the operators, because $(A + K)(B + L) - AB = AL + KB + KL$ is compact. The same formula gives $\lVert [A][B] \rVert \le \lVert A + K \rVert \, \lVert B + L \rVert$ for all compact $K$ and $L$. So $\lVert [A][B] \rVert \le \lVert [A] \rVert \, \lVert [B] \rVert$. The quotient is complete by @thm:bsp-quotient-banach. It is a [[banach-algebra]] with the unit $[I]$. This unit is not 0, since $I$ is not compact in infinite dimension.

::: corollary cor:gkrn-calkin (Fredholm operators and invertible classes) {lean="none: rests on thm:gkrn-atkinson"}
Let $A \in B(H)$.

1. $A$ is a Fredholm operator if and only if $[A]$ is invertible in the Calkin algebra.
2. The index of a Fredholm operator depends only on its class. If $[A]$ and $[B]$ are invertible, then $\operatorname{ind}(AB) = \operatorname{ind} A + \operatorname{ind} B$.
3. If $s \mapsto A_s$ is continuous from $[0, 1]$ to $B(H)$ and each $A_s$ is a Fredholm operator, then $\operatorname{ind} A_s$ does not depend on $s$.
:::

::: proof
Condition 3 of @thm:gkrn-atkinson says that $[A]$ has a left inverse $[B_1]$ and a right inverse $[B_2]$. In an algebra they are then equal, and $[A]$ is invertible. This is part 1. Part 2 is @thm:fred-index-stable together with @prop:fred-index-product. For part 3, $\operatorname{ind} A_s$ is locally constant by @prop:fred-open, and $[0, 1]$ is connected.
:::

Part 3 is the tool of this chapter. To find an index, we join the operator to a simple one by a path of Fredholm operators. @fig:gkrn-quotient shows why this can work: the index is constant on each strip, and the strips do not meet.

::: figure fig:gkrn-quotient {fig=n24-gkrn-quotient width=0.85}
Above: the bounded operators in a picture where two operators on one vertical line differ by a compact operator. The colored strips are the Fredholm operators with the index $-1$, 0 and 1. The strips of the other indices are not drawn, and in the white part lie the operators that are not Fredholm operators. Below: the Calkin algebra, where each vertical line is one point. The invertible operators are inside the strip of index 0, and they do not fill it.
:::

::: example ex:gkrn-quotient (The class of the shift)
The right shift $T(z)$ has $T(z^{-1}) T(z) = I$, and $E_0 = I - T(z) T(z^{-1})$ is the projection onto the constant functions. It has rank 1. So $[T(z)]$ is invertible in the Calkin algebra, with the inverse $[T(z^{-1})]$. The index is $-1$ (@prop:fred-shift-index). Suppose that $T(z) + K$ is invertible for some compact $K$. Then its index is 0, against part 2 of the corollary. So no compact change makes the shift invertible, although its class is invertible.

The operator with $D z^k = \frac{1}{k+1} z^k$ is injective, and its range is dense. But it is compact, and $[D] = 0$. So $D$ is not a Fredholm operator. Its range is not closed.
:::

::: pitfall pit:gkrn-index-zero (Index 0 does not mean invertible)
The operator $I - E_0$ has the index 0, but it has the null vector 1. In general an operator of index 0 is the sum of an invertible operator and an operator of finite rank. To see this, add an operator that maps $\ker A$ bijectively onto a complement of $\operatorname{ran} A$ and is 0 on a complement of $\ker A$. The index gives only the *difference* of two dimensions. To get the dimensions themselves we need more information. For Toeplitz operators, Coburn's lemma in @sec:gkrn-spectrum gives it.
:::

## The essential spectrum

The spectrum of an operator is the set of all $\lambda$ for which $A - \lambda$ is not invertible (@def:sptr-spectrum). In the same way we can ask for which $\lambda$ the class $[A] - \lambda$ is not invertible. In this chapter the *essential spectrum* of $A \in B(H)$ is this set:
$$ \sigma_{\mathrm{ess}}(A) = \{ \lambda \in \mathbb{C} : [A - \lambda] \text{ is not invertible} \} = \{ \lambda \in \mathbb{C} : A - \lambda \text{ is not a Fredholm operator} \} . $$ {#eq:gkrn-essential}
It is contained in $\sigma(A)$. It is closed, by @prop:fred-open, and it does not change if we add a compact operator to $A$. The volume N12 studies it for self-adjoint operators.

::: remark rem:gkrn-essential (Several meanings)
In the literature the name is used for several sets. Some authors also take those $\lambda$ into the set for which $A - \lambda$ is a Fredholm operator with an index different from 0. For self-adjoint operators the difference disappears. If $A$ is self-adjoint and $A - \lambda$ is a Fredholm operator, then its index is 0. For real $\lambda$ this follows from @cor:gkrn-adjoint, and for other $\lambda$ the operator is invertible. For the shift the two sets are different. The operator $T(z) - \lambda$ is a Fredholm operator for each $|\lambda| < 1$, but its index is $-1$ (@exr:gkrn-shift-spectrum).
:::

::: check chk:gkrn-atkinson
1. Let $P$ be the orthogonal projection onto a closed subspace $M$ of $H$. When is $P$ a Fredholm operator, and what is its index? What is the class $[P]$ then?
2. Let $A^2$ be a Fredholm operator. Is $A$ a Fredholm operator?
3. Let $A \in B(H)$ and $\lVert I - A - K \rVert < 1$ for a compact operator $K$. Show that $A$ is a Fredholm operator with the index 0.
:::
