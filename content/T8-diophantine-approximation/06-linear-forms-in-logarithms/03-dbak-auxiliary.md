---
title: Baker's auxiliary function
---

Gelfond's function of one variable treats two logarithms. What replaces it for $n$ logarithms? Baker's answer in 1966 was a function of $n - 1$ variables, used only on the diagonal. We first prove @thm:dbak-homogeneous without the number $1$. The case with $1$ follows in @sec:dbak-proof.

## The assumption and the constants

Let $\log\alpha_1, \dots, \log\alpha_n$ be linearly independent over $\mathbb{Q}$, and suppose that a linear combination with algebraic coefficients, not all zero, is $0$. No $\log\alpha_i$ is $0$, so $n \geq 2$. We number the $\alpha_i$ so that the last coefficient is not zero, and divide by it. This gives algebraic numbers $\beta_1, \dots, \beta_{n-1}$ with
$$ \beta_1\log\alpha_1 + \dots + \beta_{n-1}\log\alpha_{n-1} = \log\alpha_n . $$ {#eq:dbak-relation}
Let $K \subset \mathbb{C}$ be a number field that contains all $\alpha_i$ and $\beta_r$, let $d$ be its degree, and let $D \geq 1$ be an integer for which all $D\alpha_i$ and $D\beta_r$ are algebraic integers.

The proof has a parameter $N$, a large integer. Baker calls it $h$, but here $h$ is the height. In this section and the next two, $c$ stands for a number $c \geq 1$ that depends only on $n$, on $K$ and $D$, and on the $\alpha_i$, the $\beta_r$ and the logarithms. It never depends on $N$ or on an index. Its value can change from one formula to the next. A statement for *large* $N$ holds for all $N$ above such a number.

The proof has four steps.

1. *Auxiliary function.* Siegel's lemma gives $\Phi \neq 0$, a sum of exponentials with integer coefficients that are not too large. Many derivatives of $\Phi$ vanish at the points $(l, \dots, l)$ for $1 \leq l \leq N$.
2. *Small.* By the maximum principle, a function with many zeros is small near them, also at more points $(l, \dots, l)$.
3. *Zero.* Its values there are algebraic numbers up to a known factor. Liouville's inequality says that they are $0$ or not so small. So they are $0$. Steps 2 and 3 are repeated many times.
4. *Not zero.* In the end there are more zeros than coefficients. A determinant that is not $0$ shows that all coefficients are $0$, a contradiction.

## The function

Let $L = \lfloor N^{2 - 1/(4n)}\rfloor$. The index $\lambda = (\lambda_1, \dots, \lambda_n)$ runs over the $(L + 1)^n$ integer vectors with $0 \leq \lambda_i \leq L$. For a vector $\lambda \in \mathbb{Z}^n$ put
$$ \ell(\lambda) = \sum_{i=1}^n\lambda_i\log\alpha_i, \qquad \gamma_r(\lambda) = \lambda_r + \lambda_n\beta_r \quad (1 \leq r \leq n - 1) . $$ {#eq:dbak-gamma}
By @eq:dbak-relation we have $\ell(\lambda) = \sum_{r=1}^{n-1}\gamma_r(\lambda)\log\alpha_r$. Take integers $p(\lambda)$ and define
$$ \Phi(z_1, \dots, z_{n-1}) = \sum_\lambda p(\lambda)\exp\Bigl(\sum_{r=1}^{n-1}\gamma_r(\lambda)z_r\log\alpha_r\Bigr) . $$ {#eq:dbak-phi}
On the diagonal $z_1 = \dots = z_{n-1} = z$ the exponent is $\ell(\lambda)z$. So at an integer $z = l$ the value is $\sum_\lambda p(\lambda)\alpha_1^{\lambda_1l}\cdots\alpha_n^{\lambda_nl}$, an element of $K$. So the relation lets $n - 1$ variables produce the powers of all $n$ numbers. For $n = 2$ this is the function of Gelfond's proof.

What about derivatives? For $m = (m_1, \dots, m_{n-1})$ with integers $m_r \geq 0$ write $\lvert m\rvert = m_1 + \dots + m_{n-1}$ and $\gamma(\lambda)^m = \gamma_1(\lambda)^{m_1}\cdots\gamma_{n-1}(\lambda)^{m_{n-1}}$. Each derivative $\partial/\partial z_r$ multiplies a term by $\gamma_r(\lambda)\log\alpha_r$. So we define the functions of one variable
$$ \varphi_m(z) = \sum_\lambda p(\lambda)\gamma(\lambda)^me^{\ell(\lambda)z} , $$ {#eq:dbak-phi-m}
and on the diagonal
$$ \frac{\partial^{\lvert m\rvert}\Phi}{\partial z_1^{m_1}\cdots\partial z_{n-1}^{m_{n-1}}}(z, \dots, z) = (\log\alpha_1)^{m_1}\cdots(\log\alpha_{n-1})^{m_{n-1}}\,\varphi_m(z) . $$ {#eq:dbak-derivatives}
The powers of the logarithms are divided out in $\varphi_m$, and the numbers $\varphi_m(l)$ are the algebraic numbers of the proof. From @eq:dbak-phi-m and $\ell = \sum\gamma_r\log\alpha_r$ we also get
$$ \varphi_m' = \sum_{r=1}^{n-1}\log\alpha_r \cdot \varphi_{m + e_r} , $$ {#eq:dbak-phi-prime}
where $e_r$ is the $r$-th unit vector.

::: lemma lem:dbak-values (Size and arithmetic of the values) {lean="none: a step of the proof on paper"}
Let $N$ be large, let $\lvert p(\lambda)\rvert \leq e^{N^3}$ for all $\lambda$, and let $\lvert m\rvert \leq N^2$.

1. $\lvert\varphi_m(z)\rvert \leq \exp\bigl(c(N^3 + L\lvert z\rvert)\bigr)$ for all $z \in \mathbb{C}$.
2. For an integer $l \geq 0$ the number $\varphi_m(l)$ is in $K$, and $D^{\lvert m\rvert + nLl}\varphi_m(l)$ is an algebraic integer.
3. For an integer $l \geq 0$ either $\varphi_m(l) = 0$ or $\lvert\varphi_m(l)\rvert \geq \exp\bigl(-c(N^3 + Ll)\bigr)$.
:::

::: proof
(1) There are $(L + 1)^n \leq e^{N^3}$ terms. We have $\lvert\gamma_r(\lambda)\rvert \leq cL$, so $\lvert\gamma(\lambda)^m\rvert \leq (cL)^{N^2} \leq e^{cN^3}$, and $\lvert e^{\ell(\lambda)z}\rvert \leq e^{cL\lvert z\rvert}$.

(2) Here $e^{\ell(\lambda)l} = \alpha_1^{\lambda_1l}\cdots\alpha_n^{\lambda_nl}$. This is a product of $\lambda_1l + \dots + \lambda_nl \leq nLl$ factors $\alpha_i$. The number $\gamma(\lambda)^m$ is a product of $\lvert m\rvert$ factors, and $D\gamma_r(\lambda)$ is an algebraic integer.

(3) The estimate of part 1 also holds for each conjugate of $\varphi_m(l)$: replace the $\alpha_i$ and $\beta_r$ by their images under an embedding of $K$, which are bounded by $c$. So the house of $\varphi_m(l)$ is at most $\exp(c(N^3 + Ll))$. With part 2 and @lem:dgsc-liouville, a nonzero value satisfies $\lvert\varphi_m(l)\rvert \geq (D^{N^2 + nLl})^{-d}\exp(-c(N^3 + Ll))$, and the first factor has the same form.
:::

::: proposition prop:dbak-auxiliary (The auxiliary function) {lean="none: a step of the proof on paper"}
For large $N$ there are integers $p(\lambda)$, not all zero, with $\lvert p(\lambda)\rvert \leq e^{N^3}$, such that
$$ \varphi_m(l) = 0 \qquad\text{for } \lvert m\rvert \leq N^2 \text{ and } 1 \leq l \leq N . $$ {#eq:dbak-first-zeros}
The function $\Phi$ with these coefficients is not the zero function. All its derivatives of order at most $N^2$ vanish at the points $(l, \dots, l)$ for $1 \leq l \leq N$.
:::

::: proof
*Counting.* The number of vectors $m$ with $\lvert m\rvert \leq N^2$ is at most $(N^2 + 1)^{n-1} \leq 2^{n-1}N^{2n-2}$. So @eq:dbak-first-zeros has at most $M = 2^{n-1}N^{2n-1}$ equations. The number of unknowns is $(L + 1)^n > N^{2n - 1/4}$. This is at least $2dM$ as soon as $N^{3/4} \geq 2^nd$.

*Coefficients.* Multiply the equation for $(m, l)$ by $D^{\lvert m\rvert + nLl}$. By part 2 of @lem:dbak-values its coefficients become algebraic integers of $K$. The house of a coefficient is at most $A = \exp\bigl(c(N^2\log N + LN)\bigr)$, because the factors $\gamma_r$ and $\alpha_i$ and their conjugates are at most $cL$ and $c$. As $LN \leq N^{3 - 1/(4n)}$, we have $A \leq \exp(cN^{3 - 1/(4n)})$ for large $N$.

*Siegel's lemma.* By @cor:dgsc-siegel-number-field there is a solution in integers, not all zero. Its exponent is $dM/((L + 1)^n - dM) \leq 1$. So $\lvert p(\lambda)\rvert \leq c(L + 1)^nA \leq \exp(cN^{3 - 1/(4n)})$. For large $N$ this is at most $e^{N^3}$.

*Not the zero function.* The exponent vectors $(\gamma_1(\lambda), \dots, \gamma_{n-1}(\lambda))$ of different $\lambda$ are different, by @lem:dbak-exponents. The functions $\exp(\sum a_rz_r)$ for distinct vectors $a$ are linearly independent. Indeed, on a line $z_r = s_rz$ the numbers $\sum a_rs_r$ are distinct for a suitable $s$, and exponentials of one variable with distinct exponents are independent. The last statement of the proposition is @eq:dbak-derivatives.
:::

::: lemma lem:dbak-exponents (Different vectors give different exponents) {lean="none: a step of the proof on paper"}
Let $\tau \in \mathbb{Z}^n$ with $\gamma_r(\tau) = 0$ for $1 \leq r \leq n - 1$. Then $\tau = 0$.
:::

::: proof
The hypothesis gives $\ell(\tau) = \sum_r\gamma_r(\tau)\log\alpha_r = 0$. This is a relation between the numbers $\log\alpha_i$ with integer coefficients $\tau_i$, so all $\tau_i$ are $0$. For $\tau = \lambda - \lambda'$ we get the statement on exponents.
:::

This is the first of two places where the independence over $\mathbb{Q}$ is used.

::: example ex:dbak-counting (The count for two and three logarithms)
For $n = 2$ we have $L \approx N^{15/8}$. There are about $N^{15/4}$ unknowns and at most $2N^3$ equations over $K$. For $n = 3$ we have $L \approx N^{23/12}$, about $N^{23/4}$ unknowns and at most $4N^5$ equations. In both cases the number of unknowns is larger by the factor $N^{3/4}$, up to a constant. A larger $L$ would give more unknowns, but the term $L\lvert z\rvert$ of @lem:dbak-values works against us in the next section.
:::

::: check chk:dbak-auxiliary
1. Write $\Phi$ for $n = 3$, $L = 1$, and coefficients that are $0$ except $p(1, 0, 1) = 1$ and $p(0, 1, 0) = -1$.
2. For the function of question 1 compute $\varphi_m(l)$ for $m = (1, 0)$. Which field contains it?
3. In the proof of @prop:dbak-auxiliary, why do we ask for $2dM$ unknowns and not only for more than $M$?
:::
