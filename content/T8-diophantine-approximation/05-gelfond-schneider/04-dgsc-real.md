---
title: The real case by one determinant
---

Let $\alpha > 0$ be a real algebraic number with $\alpha \neq 1$, and let $\beta$ be a real algebraic number that is irrational. In this section $\alpha^\beta$ is the positive number $e^{\beta\log\alpha}$. We prove that it is transcendental.

Suppose that $\gamma = \alpha^\beta$ is algebraic. Let $T_0, T_1, S \geq 2$ be integers with $T_0T_1 = S^2$, and let $L = S^2$. We take the $L$ functions
$$ f_{ij}(x) = x^i\alpha^{jx} \qquad (0 \leq i < T_0, \ 0 \leq j < T_1) $$ {#eq:dgsc-functions}
and the $L$ points $\xi = s + t\beta$ with $0 \leq s, t < S$. The points are distinct. If $s + t\beta = s' + t'\beta$ with $t \neq t'$, then $\beta = (s' - s)/(t - t')$ would be rational. If $t = t'$, then $s = s'$. @fig:dgsc-points shows them. All values are algebraic:
$$ f_{ij}(s + t\beta) = (s + t\beta)^i\alpha^{js}\gamma^{jt} . $$ {#eq:dgsc-values}

::: figure fig:dgsc-points {fig=t8-dgsc-points width=0.9}
The $16$ points $s + t\sqrt2$ with $0 \leq s, t \leq 3$. Each row has one value of $t$. On the line at the bottom all points are together, and no two of them coincide.
:::

Let $\Delta$ be the determinant of the $L \times L$ matrix with the entries $f_{ij}(\xi)$. A determinant of the values of $L$ functions at $L$ points is called an **interpolation determinant**. The plan has four steps.

1. The determinant $\Delta$ is an element of a number field.
2. It is not zero, because the functions have few common real zeros.
3. It is small, because it is the value at $1$ of an analytic function with a zero of high order at $0$.
4. It is not that small, by Liouville's inequality.

This is the method of Laurent [@laurent1994]. The older proofs construct an auxiliary function with Siegel's lemma. Here no such function is needed.

## Not zero

We count real zeros with multiplicity. A function has a zero of multiplicity at least $m$ at $x$ if it and its first $m - 1$ derivatives are zero at $x$.

::: lemma lem:dgsc-real-zeros (Few real zeros) {lean="none: Mathlib has Rolle's theorem but no count for exponential polynomials"}
Let $w_1, \dots, w_k$ be distinct real numbers, and let $P_1, \dots, P_k$ be nonzero polynomials with real coefficients, $k \geq 1$. Let $D = \sum_j(1 + \deg P_j)$. Then the function
$$ F(x) = P_1(x)e^{w_1x} + \dots + P_k(x)e^{w_kx} $$
has at most $D - 1$ real zeros, counted with multiplicity.
:::

::: proof
We use induction on $D$. If $D = 1$, then $F(x) = ce^{w_1x}$ with $c \neq 0$, and there is no zero. Let $D \geq 2$. The factor $e^{-w_1x}$ changes neither the zeros nor their multiplicities. So we may assume $w_1 = 0$, and then the other $w_j$ are not $0$. We have
$$ F'(x) = P_1'(x) + \sum_{j \geq 2}\bigl(P_j' + w_jP_j\bigr)(x)\,e^{w_jx} . $$
For $j \geq 2$ the polynomial $P_j' + w_jP_j$ has the degree of $P_j$. If $\deg P_1 \geq 1$, then $P_1'$ has one degree less. If $P_1$ is constant, then this term is gone, and $k \geq 2$. In both cases $F'$ is a function of the same type with $D - 1$ in place of $D$. So $F'$ has at most $D - 2$ zeros.

Suppose that $F$ has $D$ zeros with multiplicity. Then there are points $x_1 < \dots < x_r$ and integers $m_i \geq 1$ with sum $D$ such that $F$ has a zero of multiplicity at least $m_i$ at $x_i$. The derivative has a zero of multiplicity at least $m_i - 1$ at $x_i$. By Rolle's theorem (@thm:rolle) it has another zero in each of the $r - 1$ gaps. This gives $\sum(m_i - 1) + (r - 1) = D - 1$ zeros of $F'$, a contradiction.
:::

In @fig:dgsc-real-zeros the polynomials are $1$ and $-x^2$, so $D = 1 + 3 = 4$ and there are at most three real zeros. They are $2$, $4$ and $-0.76666\ldots$, so the bound is reached. For complex zeros there is no such bound: $e^x - 1$ has the zeros $2\pi ik$. This is why the method of this section is for real $\alpha$ and $\beta$.

::: figure fig:dgsc-real-zeros {fig=t8-dgsc-real-zeros width=0.9}
Left: $F(x) = 2^x - x^2$ with its three zeros. Right: the quotient $1 - x^22^{-x}$ has the same zeros. Its derivative has a zero in each gap, at $0$ and at $2/\log2 = 2.885\ldots$
:::

::: lemma lem:dgsc-nonzero (The determinant is not zero) {lean="none: a step of the proof on paper"}
Let $\alpha > 0$ with $\alpha \neq 1$, let $L = T_0T_1$, and let $\xi_1, \dots, \xi_L$ be distinct real numbers. Then the interpolation determinant of the $L$ functions @eq:dgsc-functions at these points is not zero.
:::

::: proof
If it is zero, then the rows are linearly dependent. So there are real numbers $c_{ij}$, not all zero, such that $F(x) = \sum c_{ij}x^i\alpha^{jx}$ is zero at all $\xi_\mu$. Collect the terms with the same $j$. We get polynomials of degree less than $T_0$ times $e^{jx\log\alpha}$. The numbers $j\log\alpha$ are distinct, because $\log\alpha \neq 0$. At most $T_1$ of the polynomials are not zero. So $D \leq T_0T_1 = L$, and $F$ has at most $L - 1$ real zeros. But it has $L$ zeros.
:::

## Small

::: lemma lem:dgsc-small (An interpolation determinant is small) {lean="none: a step of the proof on paper; the maximum principle is in Mathlib"}
Let $f_1, \dots, f_L$ be entire functions, let $\xi_1, \dots, \xi_L \in \mathbb{C}$, and let $R \geq \max_\mu\lvert\xi_\mu\rvert$. Let $\Delta = \det\bigl(f_\lambda(\xi_\mu)\bigr)$ and $E \geq 1$. Then
$$ \lvert\Delta\rvert \leq E^{-L(L-1)/2}\,L!\,\prod_{\lambda=1}^L\max_{\lvert z\rvert \leq ER}\lvert f_\lambda(z)\rvert . $$ {#eq:dgsc-small}
:::

::: proof
Consider the entire function $\Psi(z) = \det\bigl(f_\lambda(z\xi_\mu)\bigr)$ of one variable. Then $\Psi(1) = \Delta$.

*The zero at $0$.* Let $f_\lambda(z) = \sum_na_{\lambda n}z^n$. Row $\lambda$ of the matrix is $\sum_na_{\lambda n}z^n(\xi_1^n, \dots, \xi_L^n)$. The determinant is linear in each row. So the coefficient of $z^m$ in $\Psi$ is the sum of the numbers
$$ a_{1n_1}a_{2n_2} \cdots a_{Ln_L}\det\bigl(\xi_\mu^{n_\lambda}\bigr) \qquad (n_1 + \dots + n_L = m) . $$
If two of the $n_\lambda$ are equal, then two rows of this determinant are equal, and it is zero. If they are distinct, then $m \geq 0 + 1 + \dots + (L-1) = L(L-1)/2$. So $\Psi$ has at $0$ a zero of order at least $L(L-1)/2$, or it is zero everywhere.

*The maximum principle.* We may assume $\Psi \neq 0$. By @prop:cif-factor, $\Psi(z) = z^{L(L-1)/2}G(z)$ with an entire function $G$. On the disc $\lvert z\rvert \leq E$ the largest value of $\lvert G\rvert$ is on the circle (@cor:cif-maximum-boundary). So
$$ \lvert\Delta\rvert = \lvert G(1)\rvert \leq \max_{\lvert z\rvert = E}\lvert G(z)\rvert = E^{-L(L-1)/2}\max_{\lvert z\rvert = E}\lvert\Psi(z)\rvert . $$
The determinant $\Psi(z)$ is a sum of $L!$ products with one factor from each row (@thm:det-formula). For $\lvert z\rvert = E$ the factor from row $\lambda$ is a value of $f_\lambda$ at a point of absolute value at most $ER$.
:::

::: example ex:dgsc-four-points (Four functions and four points)
Let $\alpha = 2$, $\beta = \sqrt2$ and $T_0 = T_1 = S = 2$. The functions are $1$, $x$, $2^x$, $x2^x$, and the points are $0$, $1$, $\sqrt2$, $1 + \sqrt2$. The determinant is $\Delta = 0.21512\ldots$ It is not zero, as @lem:dgsc-nonzero says. The order of the zero of $\Psi$ at $0$ is at least $4 \cdot 3/2 = 6$. So halving $z$ should divide $\Psi(z)$ by about $2^6 = 64$ if $z$ is small. The values are
$$ \Psi(\tfrac12) = 1.40461\ldots \cdot 10^{-3}, \quad \Psi(\tfrac14) = 1.43146\ldots \cdot 10^{-5}, \quad \Psi(\tfrac18) = 1.81042\ldots \cdot 10^{-7} . $$
The last quotient is $79.06\ldots$ The program computes $\Delta$ with intervals, so its sign is proved.
:::

## Large, and the contradiction

::: lemma lem:dgsc-large (Liouville's inequality for the determinant) {lean="none: a step of the proof on paper"}
Let $K = \mathbb{Q}(\alpha, \beta, \gamma)$ and $d = [K : \mathbb{Q}]$. Let $b \geq 1$ be an integer for which $b\alpha$, $b\beta$ and $b\gamma$ are algebraic integers. Let $H \geq 1$ be at least $\operatorname{house}(\alpha)$, $\operatorname{house}(\gamma)$ and $1 + \operatorname{house}(\beta)$. If $\Delta \neq 0$, then
$$ \frac{\log\lvert\Delta\rvert}{L} \geq -d(T_0 + 2T_1S)\log b - (d-1)\bigl(\log L + T_0\log(SH) + 2T_1S\log H\bigr) . $$ {#eq:dgsc-large}
:::

::: proof
The entry @eq:dgsc-values is a polynomial in $\alpha$, $\beta$, $\gamma$ with integer coefficients. The degree is at most $T_0 + 2T_1S$. So $b^{T_0 + 2T_1S}$ times the entry is an algebraic integer, and $b^{L(T_0 + 2T_1S)}\Delta$ is one too. An embedding of $K$ maps the entry to a number whose absolute value is at most $(SH)^{T_0}H^{2T_1S}$, because $\lvert s + t\sigma(\beta)\rvert \leq SH$. The determinant has $L! \leq L^L$ products of $L$ entries. So $\operatorname{house}(\Delta) \leq \bigl(L(SH)^{T_0}H^{2T_1S}\bigr)^L$. Now use @lem:dgsc-liouville.
:::

::: proposition prop:dgsc-real-case (The real case) {lean="none: not in Mathlib"}
Let $\alpha > 0$ and $\beta$ be real algebraic numbers with $\alpha \neq 1$ and $\beta$ irrational. Then the positive number $\alpha^\beta$ is transcendental.
:::

::: proof
Suppose that $\gamma = \alpha^\beta$ is algebraic. Take $E = e$ and $R = S(1 + \lvert\beta\rvert)$. For $\lvert z\rvert \leq eR$ we have $\lvert f_{ij}(z)\rvert \leq (eR)^{T_0}e^{T_1eR\lvert\log\alpha\rvert}$. With $L! \leq L^L$, @lem:dgsc-small gives
$$ \frac{\log\lvert\Delta\rvert}{L} \leq -\frac{L-1}{2} + \log L + T_0\log(eR) + eT_1R\lvert\log\alpha\rvert . $$ {#eq:dgsc-upper}
By @lem:dgsc-nonzero, $\Delta \neq 0$, so @eq:dgsc-large is also true. Now choose for an integer $n \geq 2$
$$ S = n^2, \qquad T_0 = n^3, \qquad T_1 = n, \qquad L = n^4 . $$ {#eq:dgsc-choice}
Then $T_0T_1 = S^2 = L$. The numbers $T_0$ and $T_1S$ are both $n^3$, and $\log S = 2\log n$. The two bounds together give
$$ \frac{n^4 - 1}{2} \leq Cn^3\log n $$
with a constant $C$ that depends on $\alpha$, $\beta$, $d$, $b$ and $H$, but not on $n$. This is false for large $n$.
:::

The choice @eq:dgsc-choice is a compromise. The gain is $L/2$ in the exponent. The costs are $T_0\log S$ from the powers of $x$ and $T_1S$ from the exponentials. Both must be smaller than $L = T_0T_1 = S^2$. So $T_1$ must be larger than $\log S$, and smaller than $S$.

::: example ex:dgsc-large-n (How large is large?)
Let $\alpha = 2$ and $\beta = \sqrt2$. Suppose that $\gamma = 2^{\sqrt2}$ is an algebraic integer in a field $K$ of degree $4$, with $\operatorname{house}(\gamma) \leq 3$. Then $b = 1$ and $H = 3$ are allowed. The table has the two bounds for $\frac1L\log\lvert\Delta\rvert$.

| $n$ | $L$ | lower bound @eq:dgsc-large | upper bound @eq:dgsc-upper |
| --- | --- | --- | --- |
| $10$ | $10^4$ | $-2.3731 \cdot 10^4$ | $6.045 \cdot 10^3$ |
| $50$ | $6250000$ | $-4.1700 \cdot 10^6$ | $-1.3432 \cdot 10^6$ |
| $100$ | $10^8$ | $-3.7519 \cdot 10^7$ | $-3.4359 \cdot 10^7$ |
| $108$ | $136048896$ | $-4.7844 \cdot 10^7$ | $-4.8128 \cdot 10^7$ |
| $200$ | $1.6 \cdot 10^9$ | $-3.3342 \cdot 10^8$ | $-6.6379 \cdot 10^8$ |

At $n = 108$ the upper bound is less than the lower bound for the first time. So no such $\gamma$ exists. The proof uses a determinant with more than $10^8$ rows. We never compute it.
:::

::: check chk:dgsc-real
1. What is $D$ in @lem:dgsc-real-zeros for $x^2 + (x + 1)3^x - 5^x$, and what does the lemma say?
2. Where does the proof of @prop:dgsc-real-case use that $\alpha$ is real?
3. Why would the choice $T_0 = T_1 = S$ not give a contradiction?
:::
