---
title: Noether's theorem
---

Let $\Gamma$ be a closed curve as in Chapter 6: simple, of class $C^2$, with a parametrization $\gamma$ of period $2\pi$ in the positive direction. In @sec:siec-regularizer the operator $aI + bS + K$ on $L^2(\Gamma)$ was a Fredholm operator if $a^2 - b^2$ has no zero. Its index was found in @sec:rhpr-dominant only for Hölder coefficients and on a space of Hölder functions. Now we find it for all continuous coefficients on $L^2(\Gamma)$, and we show that the condition on $a^2 - b^2$ is necessary.

## From the curve to the circle

The operator $S$ satisfies $S^2 = I$ (@thm:plem-l2). With $P_+ = \frac12(I + S)$ and $P_- = \frac12(I - S)$
$$ aI + bS = (a + b) P_+ + (a - b) P_- . $$ {#eq:gkrn-two-halves}
On the circle $P_+$ is the projection $P$ onto $H^2$, and $P_- = I - P$. We write $Q = I - P$.

::: lemma lem:gkrn-transfer (The same operator on the circle) {lean="none: rests on the operator S, which is not in Mathlib"}
Let $(U\varphi)(e^{is}) = \varphi(\gamma(s))$. Then $U$ is a bounded operator from $L^2(\Gamma)$ onto $L^2(\mathbb{T})$ with a bounded inverse, and $U S U^{-1} - (P - Q)$ is compact on $L^2(\mathbb{T})$.
:::

::: proof
The numbers $|\gamma'(s)|$ lie between two positive constants, so $U$ and $U^{-1}$ are bounded. By @eq:plem-compare the operator $USU^{-1}$ is the sum of the operator $S_0 = P - Q$ of the circle and an integral operator on $(-\pi, \pi)$ with a continuous kernel. This is a Hilbert-Schmidt operator (@thm:cst-hilbert-schmidt-kernel), so it is compact (@prop:cst-hs-compact).
:::

## The theorem

::: theorem thm:gkrn-noether (Noether's theorem) {lean="none: rests on thm:gkrn-gohberg-krein"}
Let $a$ and $b$ be continuous functions on $\Gamma$, and let $K$ be a compact operator on $L^2(\Gamma)$. Let $A = aI + bS + K$.

1. $A$ is a Fredholm operator on $L^2(\Gamma)$ if and only if $a(t)^2 \ne b(t)^2$ for all $t \in \Gamma$.
2. In this case
$$ \operatorname{ind} A = \operatorname{wind} \frac{a - b}{a + b} . $$ {#eq:gkrn-noether}
:::

::: proof
*Plan.* We move the operator to the circle, where it is $cP + dQ$ up to a compact operator, with $c = a + b$ and $d = a - b$. Test functions $z^n q$ with $n \to \infty$ see only $c$, and with $n \to -\infty$ they see only $d$. This gives the necessary condition. If $c$ and $d$ have no zeros, we factor $cP + dQ$ into invertible operators and one Toeplitz operator.

*Step 1. The circle.* Multiplication by $a$ on $L^2(\Gamma)$ becomes multiplication by the continuous function $e^{is} \mapsto a(\gamma(s))$ on $L^2(\mathbb{T})$. We write $a$ and $b$ for the new functions too. By @lem:gkrn-transfer $U A U^{-1} = aI + b(P - Q) + K_1 = A_0 + K_1$ with a compact operator $K_1$ and
$$ A_0 = cP + dQ , \qquad c = a + b , \quad d = a - b . $$ {#eq:gkrn-pair}
The operators $U$ and $U^{-1}$ are bijective, so $A$ is a Fredholm operator exactly when $A_0$ is one, and the indices are equal (@thm:fred-index-stable). The winding numbers of the functions on $\Gamma$ and on $\mathbb{T}$ are equal by definition. Also $a^2 - b^2 = cd$.

*Step 2. The condition is necessary.* Let $A_0$ be a Fredholm operator. By @thm:gkrn-atkinson there are a bounded operator $B$ and a compact operator $L$ on $L^2(\mathbb{T})$ with $B A_0 = I + L$. Let $q$ be a trigonometric polynomial. As $n \to \infty$, the functions $z^n q$ and $z^{-n} q$ tend weakly to 0 in $L^2(\mathbb{T})$, so $L(z^{\pm n} q) \to 0$ in norm. For large $n$ we have $A_0(z^n q) = c z^n q$ and $A_0(z^{-n} q) = d z^{-n} q$. So
$$ \lVert q \rVert_2 \le \lVert B \rVert \, \lVert cq \rVert_2 , \qquad \lVert q \rVert_2 \le \lVert B \rVert \, \lVert dq \rVert_2 . $$
By part 2 of @lem:tplz-multiplication $|c| \ge \lVert B \rVert^{-1}$ and $|d| \ge \lVert B \rVert^{-1}$ almost everywhere, and by continuity everywhere. So $cd$ has no zero.

*Step 3. The condition is sufficient.* Let $c$ and $d$ have no zeros. Let $g = \frac cd$. Then $A_0 = d \, (gP + Q)$. We use $PQ = QP = 0$ and find
$$ gP + Q = PgP + QgP + Q = (PgP + Q)(I + QgP) . $$ {#eq:gkrn-pair-factors}
The operator $I + QgP$ is invertible with the inverse $I - QgP$, because $(QgP)^2 = 0$. Multiplication by $d$ is invertible with the inverse $\frac1d$. In the decomposition $L^2(\mathbb{T}) = H^2 \oplus \operatorname{ran} Q$ the operator $PgP + Q$ is $T(g)$ on the first space and the identity on the second one. So its null space is that of $T(g)$, and its range has the codimension of the range of $T(g)$. The function $g$ is continuous without zeros, so by @thm:gkrn-gohberg-krein $T(g)$ is a Fredholm operator, and
$$ \operatorname{ind} A_0 = \operatorname{ind} T(g) = -\operatorname{wind} \frac cd = \operatorname{wind} \frac{a - b}{a + b} . $$
:::

This is **Noether's index theorem**. The operator $d(gP + Q)$ shows the reason for the sign. The Toeplitz operator has the quotient $\frac{a+b}{a-b}$ as its symbol. Noether's formula uses the inverse of this quotient, which is the coefficient $G$ of the Riemann-Hilbert problem of @sec:rhpr-dominant.

The proof gives more on the circle if there is no compact operator. All factors of $A_0$ except $T(g)$ are invertible. So Coburn's lemma holds for $A_0 = aI + bS$ on $L^2(\mathbb{T})$: with $\kappa = \operatorname{wind} \frac{a-b}{a+b}$
$$ \dim \ker(aI + bS) = \max(\kappa, 0) , \qquad \operatorname{codim} \operatorname{ran}(aI + bS) = \max(-\kappa, 0) . $$ {#eq:gkrn-noether-dimensions}
For $K \ne 0$ only the difference of the two numbers is known.

## Three ways to one number

For Hölder coefficients $a$, $b$ and $K = 0$ we know the index from three sources.

- @thm:rhpr-dominant counts on the space $C^\alpha(\Gamma)$. There $\dim \ker A = \kappa$ for $\kappa \ge 0$, and there are $-\kappa$ conditions for $\kappa < 0$. The proof solves the equation by a formula.
- @thm:gkrn-noether counts on $L^2(\Gamma)$, and the proof is a deformation of the symbol.
- By @prop:siec-regularity each solution in $L^2(\Gamma)$ of $A\varphi = f$ with a Hölder function $f$ is a Hölder function. So the null spaces on both spaces are the same.

Then the codimensions agree too, since both indices are $\kappa$. The first way gives the solutions and not only their number. The second way needs no Hölder condition, and it allows a compact operator $K$.

::: example ex:gkrn-noether (An equation with the index 1)
Let $\Gamma = \mathbb{T}$ and
$$ (1 + t) \, \varphi(t) + (1 - t) \, (S\varphi)(t) = f(t) . $$ {#eq:gkrn-noether-example}
Here $a + b = 2$ and $a - b = 2t$, so the index is $\operatorname{wind} t = 1$. By @eq:gkrn-noether-dimensions there is a solution $\varphi \in L^2(\mathbb{T})$ for each $f \in L^2(\mathbb{T})$, and the null space has the dimension 1. In terms of the two halves the equation is $2P_+\varphi + 2t P_-\varphi = f$. For $\varphi = 1 - t^{-1}$ we have $P_+\varphi = 1$ and $P_-\varphi = -t^{-1}$, and $2 - 2 = 0$. So this function spans the null space. @ex:rhpr-dominant finds all solutions with the Riemann-Hilbert problem.

Now change the coefficients. Let $r$ be a continuous function on $\mathbb{T}$ with $|r| < 1$, and let $a + b = 2$ and $a - b = 2(t + r(t))$. The function $r$ need not be a Hölder function, so @thm:rhpr-dominant does not apply. But $|r| < |t|$, and the winding number of $t + r$ is 1. So the equation still has a solution for each $f \in L^2(\mathbb{T})$, with one free constant.
:::

::: pitfall pit:gkrn-same-condition (Fredholm for one half only)
The condition $a^2 \ne b^2$ is two conditions: $a + b \ne 0$ and $a - b \ne 0$. For $a = b = 1$ the operator is $I + S = 2P_+$. Then $a + b = 2$ has no zero, but the null space is the whole range of $P_-$, of infinite dimension. For $a = 1 + t$, $b = t$ on the circle, $a - b = 1$ and $a + b = 1 + 2t$, and the index is $-1$. So look at both functions, and take the quotient in the right order.
:::

::: check chk:gkrn-noether
1. Find the index of $S$, of $tI$, and of $tP_+ + P_-$ on $L^2(\mathbb{T})$.
2. Let $a$ and $b$ be real and continuous on $\Gamma$ with $a^2 \ne b^2$. What is the index of $aI + bS$?
3. Let $a = 0$ and let $b$ be continuous without zeros. Find the index of $bS$ from @eq:gkrn-noether, and directly.
:::
