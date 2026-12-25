---
title: The Witt polynomials
---

::: definition def:lwit-witt-polynomial (Witt polynomial)
For $n \geq 0$ the $n$-th **Witt polynomial** for the prime $p$ is
$$ w_n(X_0, \dots, X_n) = \sum_{i = 0}^{n} p^iX_i^{p^{n - i}} . $$ {#eq:lwit-witt-polynomial}
:::

::: lean def:lwit-witt-polynomial
:::

The first ones are $w_0 = X_0$, $w_1 = X_0^p + pX_1$ and $w_2 = X_0^{p^2} + pX_1^p + p^2X_2$. For $n \geq 1$ we have
$$ w_n(X_0, \dots, X_n) = w_{n - 1}(X_0^p, \dots, X_{n - 1}^p) + p^nX_n . $$ {#eq:lwit-recursion}

The congruence of Chapter 4 holds in each ring. We state it for an ideal $J$ that contains $p$. The case $J = pR$ and $m = 1$ says that $x \equiv y$ modulo $p$ implies $x^{p^n} \equiv y^{p^n}$ modulo $p^{n + 1}$.

::: lemma lem:lwit-congruence (The $p$-th power improves a congruence)
Let $R$ be a ring and $J$ an ideal of $R$ with $p \in J$. Let $m \geq 1$, and let $x, y \in R$ with $x \equiv y \pmod{J^m}$. Then $x^{p^n} \equiv y^{p^n} \pmod{J^{m + n}}$ for all $n \geq 0$.
:::

::: proof
It is enough to treat $n = 1$. Write $x = y + z$ with $z \in J^m$. Then
$$ x^p - y^p = \sum_{i = 1}^{p - 1} \binom pi y^{p - i}z^i + z^p . $$
In the sum the binomial coefficients are divisible by $p \in J$, and $z^i \in J^m$. So these terms lie in $J^{m + 1}$. The last term lies in $J^{pm}$, and $pm \geq m + 1$.
:::

::: lean lem:lwit-congruence
:::

Which sequences $u_0, u_1, \ldots$ are values of the polynomials $w_0, w_1, \ldots$ at one sequence $x_0, x_1, \ldots$? If we may divide by $p$, each sequence is. The next lemma answers the question in a ring where we may not divide. It is due to Dwork.

::: lemma lem:lwit-dwork (Which sequences are values) {lean="none: Mathlib has no Dwork lemma for ghost components"}
Let $R$ be a ring in which $p$ is not a zero divisor. Let $\varphi: R \to R$ be a ring homomorphism with $\varphi(x) \equiv x^p \pmod{pR}$ for all $x \in R$. A sequence $u_0, u_1, \ldots$ in $R$ has the form $u_n = w_n(x_0, \dots, x_n)$ with $x_i \in R$ if and only if
$$ u_n \equiv \varphi(u_{n - 1}) \pmod{p^nR} \qquad \text{for all } n \geq 1 . $$ {#eq:lwit-dwork}
The sequence $x_0, x_1, \ldots$ is then unique.
:::

::: proof
First we show that for all $x_0, \dots, x_{n - 1} \in R$
$$ w_{n - 1}(x_0^p, \dots, x_{n - 1}^p) \equiv \varphi(w_{n - 1}(x_0, \dots, x_{n - 1})) \pmod{p^nR} . $$ {#eq:lwit-dwork-step}
Since $\varphi$ is a homomorphism, the right side is $\sum p^i\varphi(x_i)^{p^{n - 1 - i}}$. The left side is $\sum p^i(x_i^p)^{p^{n - 1 - i}}$. By @lem:lwit-congruence with $J = pR$ the two powers agree modulo $p^{n - i}$, and the factor $p^i$ gives the claim.

Let $u_n = w_n(x_0, \dots, x_n)$ for all $n$. By @eq:lwit-recursion $u_n \equiv w_{n - 1}(x_0^p, \dots, x_{n - 1}^p)$ modulo $p^n$, and this is $\varphi(u_{n - 1})$ modulo $p^n$ by @eq:lwit-dwork-step.

Conversely assume @eq:lwit-dwork. We must take $x_0 = u_0$. Suppose that $x_0, \dots, x_{n - 1}$ are found. By @eq:lwit-recursion we need an element $x_n$ with
$$ p^nx_n = u_n - w_{n - 1}(x_0^p, \dots, x_{n - 1}^p) . $$
By @eq:lwit-dwork-step the right side is congruent to $u_n - \varphi(u_{n - 1})$ modulo $p^n$, so it is divisible by $p^n$. As $p$ is not a zero divisor, there is exactly one $x_n$.
:::

## Whole coefficients

::: theorem thm:lwit-integral (Existence of the polynomials $\Phi_n$)
Let $\Phi \in \mathbb{Z}[X, Y]$. There is exactly one sequence of polynomials $\Phi_n \in \mathbb{Z}[X_0, \dots, X_n, Y_0, \dots, Y_n]$, $n = 0, 1, 2, \ldots$, with
$$ w_n(\Phi_0, \dots, \Phi_n) = \Phi\big(w_n(X_0, \dots, X_n), \, w_n(Y_0, \dots, Y_n)\big) \qquad \text{for all } n \geq 0 . $$ {#eq:lwit-integral}
The same holds for $\Phi$ in one unknown or in more than two unknowns.
:::

::: lean thm:lwit-integral
:::

With rational coefficients the theorem is trivial: we solve @eq:lwit-integral for $\Phi_n$, one after the other, and divide by $p^n$. The content is that the divisions leave no remainder.

::: proof
Let $R = \mathbb{Z}[X_0, X_1, \ldots, Y_0, Y_1, \ldots]$ with countably many variables. The prime $p$ is not a zero divisor in $R$. Let $\varphi: R \to R$ be the homomorphism with $\varphi(X_i) = X_i^p$ and $\varphi(Y_i) = Y_i^p$ for all $i$.

We check the hypothesis on $\varphi$. In $R/pR = \mathbb{F}_p[X_0, \ldots, Y_0, \ldots]$ the map $g \mapsto g^p$ is a homomorphism, and it fixes $\mathbb{F}_p$. It has the values $X_i^p$, $Y_i^p$ at the variables, so it is the reduction of $\varphi$. Hence $\varphi(g) \equiv g^p \pmod{pR}$ for all $g \in R$.

Now let $u_n$ be the right side of @eq:lwit-integral. By @eq:lwit-recursion
$$ w_n(X_0, \dots, X_n) \equiv w_{n - 1}(X_0^p, \dots, X_{n - 1}^p) = \varphi(w_{n - 1}(X_0, \dots, X_{n - 1})) \pmod{p^n} , $$
and the same holds for the $Y_i$. We put this into $\Phi$, which has whole coefficients and commutes with $\varphi$. So $u_n \equiv \varphi(u_{n - 1})$ modulo $p^n$ for $n \geq 1$. By @lem:lwit-dwork there is exactly one sequence $\Phi_0, \Phi_1, \ldots$ in $R$ with $w_n(\Phi_0, \dots, \Phi_n) = u_n$.

The construction gives $p^n\Phi_n$ from $u_n$ and $\Phi_0, \dots, \Phi_{n - 1}$. By induction no variable with an index larger than $n$ occurs in $\Phi_n$. For another number of unknowns the proof is the same.
:::

The three operations of a ring give the polynomials that we need:

- $S_n \in \mathbb{Z}[X_0, \dots, X_n, Y_0, \dots, Y_n]$ for the sum, $\Phi = X + Y$;
- $P_n \in \mathbb{Z}[X_0, \dots, X_n, Y_0, \dots, Y_n]$ for the product, $\Phi = XY$;
- $I_n \in \mathbb{Z}[X_0, \dots, X_n]$ for the negative, $\Phi = -X$.

For $n = 0$ we have $S_0 = X_0 + Y_0$, $P_0 = X_0Y_0$ and $I_0 = -X_0$, since $w_0 = X_0$.

::: example ex:lwit-s-one (The polynomial $S_1$)
For $n = 1$ the equation is $S_0^p + pS_1 = X_0^p + pX_1 + Y_0^p + pY_1$. So
$$ S_1 = X_1 + Y_1 + \frac{X_0^p + Y_0^p - (X_0 + Y_0)^p}p = X_1 + Y_1 - \sum_{i = 1}^{p - 1} \frac1p\binom pi X_0^iY_0^{p - i} . $$ {#eq:lwit-s-one}
The last sum is the right side of @eq:lwit-carry-power. For $p = 2$ and for $p = 3$ this is
$$ S_1 = X_1 + Y_1 - X_0Y_0 , \qquad S_1 = X_1 + Y_1 - X_0^2Y_0 - X_0Y_0^2 . $$
In general $S_n = X_n + Y_n + Q_n$, where $Q_n$ has whole coefficients and contains only $X_i, Y_i$ with $i < n$. Indeed, in @eq:lwit-integral the variables $X_n$ and $Y_n$ occur only in $p^nX_n + p^nY_n$ on the right side.
:::

::: example ex:lwit-negative (The negative, and the prime 2)
Let $p$ be odd. Then $w_n(-X_0, \dots, -X_n) = -w_n(X_0, \dots, X_n)$, since all exponents $p^{n - i}$ are odd. So $I_n = -X_n$ for all $n$.

Let $p = 2$. Then $I_0 = -X_0$, and $I_0^2 + 2I_1 = -X_0^2 - 2X_1$ gives
$$ I_1 = -X_1 - X_0^2 . $$ {#eq:lwit-negative-two}
The square in $w_1$ loses the sign of $X_0$, and the next component must repair this.
:::

::: check chk:lwit-polynomials
1. Write down $w_3$ for $p = 2$.
2. Let $R = \mathbb{Z}$ and $\varphi = \operatorname{id}$. Why does $\varphi$ satisfy the hypothesis of @lem:lwit-dwork? Find $x_0, x_1, x_2 \in \mathbb{Z}$ with $w_n(x_0, \dots, x_n) = 3$ for $n = 0, 1, 2$ and $p = 2$.
3. Which of the sequences $1, 3, 3^2, 3^3, \ldots$ and $3, 3^2, 3^4, 3^8, \ldots$ in $\mathbb{Z}$ satisfy @eq:lwit-dwork for $p = 2$ and $\varphi = \operatorname{id}$?
:::
