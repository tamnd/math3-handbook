---
title: The parametric form
---

The proof looks at a family of convex bodies with a parameter $Q$, and at their successive minima for $\mathbb{Z}^n$ (@def:dgeo-successive-minima). In this section $L_1, \dots, L_n$ are independent real forms in $n$ variables, $M$ is the matrix of their coefficients, so that $L(x) = Mx$, and $D = \det M$.

## The bodies

::: definition def:dsub-parametric-body (Parametric body) {lean="none: Mathlib has no successive minima of a lattice"}
Let $c = (c_1, \dots, c_n) \in \mathbb{R}^n$ with $c_1 + \dots + c_n = 0$, and let $Q \geq 1$. The *parametric body* is
$$ \Pi_c(Q) = \{x \in \mathbb{R}^n : \lvert L_i(x)\rvert \leq Q^{c_i} \text{ for } i = 1, \dots, n\} . $$
Its minima $\lambda_i(Q) = \lambda_i(\Pi_c(Q), \mathbb{Z}^n)$ are the *successive minima at $Q$*.
:::

The body is the image of a box under $M^{-1}$, so it is a parallelepiped. Its norm is $\lvert x\rvert_{\Pi_c(Q)} = \max_i\lvert L_i(x)\rvert Q^{-c_i}$, and its volume is $2^n\prod_iQ^{c_i}/\lvert D\rvert = 2^n/\lvert D\rvert$ for all $Q$. Part 1 of @thm:dgeo-second-theorem and @cor:dgeo-second-general give
$$ \frac{\lvert D\rvert}{n!} \leq \lambda_1(Q)\cdots\lambda_n(Q) \leq \frac{C_n}{2^n}\,\lvert D\rvert . $$ {#eq:dsub-product}
For $n = 3$ the two constants are $\frac16$ and $C_3/8 = 9.923\ldots$. A point $x$ with $\lvert x\rvert_{\Pi_c(Q)} \leq Q^{-\delta}$ satisfies $\lvert L_1(x)\cdots L_n(x)\rvert \leq Q^{-n\delta}$.

@fig:dsub-body shows the bodies for $n = 2$, the forms $x_1$ and $\sqrt2\,x_1 - x_2$, and $c = (1, -1)$.

::: figure fig:dsub-body {fig=t8-dsub-body width=0.9}
The parallelograms $\lvert x_1\rvert \leq Q$, $\lvert\sqrt2\,x_1 - x_2\rvert \leq 1/Q$ for $Q = 3, 8, 20$, drawn in the coordinates $x_1/Q$ and $Q(\sqrt2\,x_1 - x_2)$, where each is the square $\lvert u\rvert \leq 1$. The points $(2, 3)$, $(5, 7)$ and $(12, 17)$ attain the first minima $\frac23$, $\frac58$ and $\frac35$.
:::

::: example ex:dsub-minima (Minima of a body in space)
Take the forms $x_0$, $\sqrt2\,x_0 - x_1$, $\sqrt3\,x_0 - x_2$ and $c = (1, -\frac12, -\frac12)$. Here $\lvert D\rvert = 1$. The body is $\lvert q\rvert \leq Q$, $\lvert q\sqrt2 - p_1\rvert \leq Q^{-1/2}$, $\lvert q\sqrt3 - p_2\rvert \leq Q^{-1/2}$, as in Dirichlet's theorem for two numbers. A program finds the minima and the vectors that attain them.

| $Q$ | $\lambda_1$ | $\lambda_2$ | $\lambda_3$ | product |
| --- | --- | --- | --- | --- |
| $10$ | $0.7$ at $(7, 10, 12)$ | $0.7672\ldots$ at $(3, 4, 5)$ | $0.9920\ldots$ at $(8, 11, 14)$ | $0.5328\ldots$ |
| $100$ | $0.41$ at $(41, 58, 71)$ | $0.9618\ldots$ at $(75, 106, 130)$ | $1.1269\ldots$ at $(22, 31, 38)$ | $0.4444\ldots$ |
| $1000$ | $0.5453\ldots$ at $(41, 58, 71)$ | $0.8150\ldots$ at $(280, 396, 485)$ | $1.142$ at $(1142, 1615, 1978)$ | $0.5075\ldots$ |

All products lie between $\frac16$ and $9.92$, as @eq:dsub-product says.
:::

For one vector $x$ the function $t \mapsto \log\lvert x\rvert_{\Pi_c(e^t)} = \max_i(\log\lvert L_i(x)\rvert - c_it)$ is a maximum of linear functions. So $\log\lambda_i(e^t)$ is a broken line in $t$, and by @eq:dsub-product the sum of the $n$ broken lines is bounded. @fig:dsub-minima-graph shows them for @ex:dsub-minima.

::: figure fig:dsub-minima-graph {fig=t8-dsub-minima-graph width=0.95}
The numbers $\log\lambda_1(Q)$, $\log\lambda_2(Q)$ and $\log\lambda_3(Q)$ for the body of @ex:dsub-minima, against $\log Q$ for $1 \leq Q \leq 10^4$. Each graph is a broken line. Their sum, drawn dashed, stays between $\log\frac16$ and $\log 9.92$.
:::

The polar body is needed in @sec:dsub-three. Let $L^*_i(y) = (M^{-\mathsf T}y)_i$ be the *dual forms*, so that $y \cdot x = \sum_iL^*_i(y)L_i(x)$. By part 2 of @prop:dgeo-polar, the polar of $\Pi_c(Q)$ is $M^{\mathsf T}$ times the polar of the box $\lvert u_i\rvert \leq Q^{c_i}$. By part 4 it lies between $\frac1n\Pi^\dagger$ and $\Pi^\dagger$, where $\Pi^\dagger$ is the parametric body of the forms $L^*_i$ with the exponents $-c$. The dual lattice of $\mathbb{Z}^n$ is $\mathbb{Z}^n$. Let $\mu_i(Q)$ be the minima of $\Pi^\dagger$. Then $\mu_i \leq \lambda_i^* \leq n\mu_i$, and @thm:dgeo-dual-minima gives
$$ \frac1n \leq \lambda_i(Q)\,\mu_{n+1-i}(Q) \leq c(n) , \qquad c(3) = 10.94\ldots . $$ {#eq:dsub-dual-minima}

## The parametric theorem

::: theorem thm:dsub-parametric (Parametric subspace theorem) {lean="none: rests on the subspace theorem, which is not in Mathlib"}
Let $L_1, \dots, L_n$ be independent forms with real algebraic coefficients, let $c \in \mathbb{R}^n$ with $\sum c_i = 0$, and let $\delta > 0$. There are finitely many proper subspaces of $\mathbb{Q}^n$ that contain every $x \in \mathbb{Z}^n$, $x \neq 0$, with $\lvert x\rvert_{\Pi_c(Q)} \leq Q^{-\delta}$ for some $Q \geq 1$.
:::

This is the **[[parametric-subspace-theorem|parametric subspace theorem]]**. It follows from @thm:dsub-subspace, since $\lvert x\rvert \leq AQ^{\max c_i}$ for a constant $A$. The proof for $n = 3$ goes the other way.

::: proposition prop:dsub-reduction (From the parametric theorem to the theorem) {lean="none: Mathlib has no successive minima of a lattice"}
Let $L_1, \dots, L_n$ be independent forms with real algebraic coefficients. If @thm:dsub-parametric holds for them, for every $c$ and every $\delta > 0$, then @thm:dsub-subspace holds for them.
:::

::: proof
Let $x \neq 0$ satisfy @eq:dsub-subspace. Let $K$ be the field generated by the coefficients, $d = [K : \mathbb{Q}]$, and let $b \geq 1$ be an integer such that all $b$ times a coefficient are algebraic integers.

*Points with some $L_i(x) = 0$.* The integer points of the real hyperplane $L_i = 0$ span a subspace $V_i$ of $\mathbb{Q}^n$. It is proper, since $V_i \otimes \mathbb{R}$ lies in the hyperplane. This gives $n$ subspaces.

*The size of the forms.* Let $L_i(x) \neq 0$ for all $i$. The number $L_i(x) \in K$ has a denominator dividing $b$, and its conjugates are at most $B\lvert x\rvert$, where $B$ is $n$ times the largest conjugate of a coefficient. Liouville's inequality (@lem:dgsc-liouville) gives $\lvert L_i(x)\rvert \geq b^{-d}(B\lvert x\rvert)^{-(d-1)}$. So for $\lvert x\rvert \geq Q_0$, with $Q_0 \geq 2$ depending on the forms only,
$$ \lvert x\rvert^{-d} \leq \lvert L_i(x)\rvert \leq \lvert x\rvert^2 \qquad (i = 1, \dots, n) . $$
The points with $\lvert x\rvert < Q_0$ are finitely many, and each lies on the line it spans.

*The exponents.* Let $\lvert x\rvert \geq Q_0$, $Q = \lvert x\rvert$, and $a_i = \log\lvert L_i(x)\rvert/\log Q$, so that $a_i \in [-d, 2]$. By @eq:dsub-subspace, $s = a_1 + \dots + a_n < -\delta$. Put $c_i = a_i - s/n$. Then $\sum c_i = 0$, and
$$ \lvert L_i(x)\rvert = Q^{c_i + s/n} < Q^{c_i - \delta/n} . $$
So $x$ is in $Q^{-\delta/n}\Pi_c(Q)$.

*Compactness.* The exponents $c$ lie in the compact set $H = \{c : \sum c_i = 0, \lvert c_i\rvert \leq d + 2\}$. Cover $H$ by finitely many balls $\lvert c - c'\rvert \leq \delta/(2n)$ in the sup norm, with centers $c' \in H$. If $c$ is in the ball around $c'$, then $\lvert L_i(x)\rvert < Q^{c'_i - \delta/(2n)}$, so $x$ is in $Q^{-\delta/(2n)}\Pi_{c'}(Q)$. For each of the finitely many centers $c'$, @thm:dsub-parametric with $\frac{\delta}{2n}$ gives finitely many subspaces.
:::

For $R > 0$ we have $\Pi_c(Q) = \Pi_{c/R}(Q^R)$ and $Q^{-\delta} = (Q^R)^{-\delta/R}$. So @thm:dsub-parametric for $c$ and $\delta$ is the theorem for $c/R$ and $\delta/R$, and we may assume $\lvert c_i\rvert \leq 1$ for all $i$.

::: check chk:dsub-parametric
1. Compute the volume of $\Pi_c(Q)$ in @ex:dsub-minima from the matrix of the forms.
2. In the proof of @prop:dsub-reduction, why are the exponents $a_i$ bounded below?
3. Which constant replaces $9.92$ in @eq:dsub-product for $n = 2$?
:::
