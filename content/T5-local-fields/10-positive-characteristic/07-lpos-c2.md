---
title: Enough variables
---

A homogeneous linear equation in two unknowns has a nontrivial solution over each field. For equations of higher degree the number of unknowns also helps, but how many are enough depends on the field. Over $\mathbb{R}$ no number is enough for $x_1^2 + \dots + x_n^2 = 0$. In this section we show that finite fields need little, and $\mathbb{F}_q((t))$ needs only a bit more.

A *form* of degree $d \geq 1$ is a homogeneous polynomial of this degree. Each form has the zero $(0, \dots, 0)$, and we call every other zero nontrivial.

::: definition def:lpos-cr (The property $C_r$)
Let $r \geq 0$ be a whole number. A field $k$ is a **$C_r$ field** if for each $d \geq 1$ each form of degree $d$ over $k$ in more than $d^r$ variables has a nontrivial zero in $k$.
:::

::: lean def:lpos-cr
:::

For $r = 0$ this says that each form in two variables has a nontrivial zero, and this holds exactly for the algebraically closed fields. A field with the property $C_r$ has the property $C_{r + 1}$ too.

## Finite fields

::: theorem thm:lpos-chevalley-warning (Chevalley-Warning theorem)
Let $f_1, \dots, f_m \in \mathbb{F}_q[x_1, \dots, x_n]$ be polynomials of degree at most $d_1, \dots, d_m$ with $d_1 + \dots + d_m < n$. Then the number of common zeros in $\mathbb{F}_q^n$ is divisible by $p$.
:::

::: proof
We first compute $s_a = \sum_{x \in \mathbb{F}_q} x^a$ for $0 \leq a < q - 1$, with $0^0 = 1$. For $a = 0$ it is $q = 0$. For $a > 0$ let $g$ be a generator of the cyclic group $\mathbb{F}_q^\times$. Then $g^a \neq 1$. The multiplication by $g$ permutes $\mathbb{F}_q$, so $s_a = g^as_a$, and $s_a = 0$.

Now we consider the polynomial
$$ N(x) = \prod_{i = 1}^m \bigl( 1 - f_i(x)^{q - 1} \bigr) . $$ {#eq:lpos-indicator}
For $y \in \mathbb{F}_q$ the power $y^{q - 1}$ is $1$ if $y \neq 0$, and $0$ if $y = 0$. So $N(x)$ is $1$ at each common zero and $0$ at each other point. The sum of $N(x)$ over all $x \in \mathbb{F}_q^n$ is the number of common zeros modulo $p$.

The degree of $N(x)$ is at most $(q - 1)(d_1 + \dots + d_m) < (q - 1)n$. So in each monomial $x_1^{a_1} \cdots x_n^{a_n}$ of $N(x)$ some exponent $a_j$ is smaller than $q - 1$. The sum of the monomial over $\mathbb{F}_q^n$ is the product $s_{a_1} \cdots s_{a_n}$, and the factor $s_{a_j}$ is $0$. So the whole sum is $0$.
:::

::: lean thm:lpos-chevalley-warning
:::

This is the **Chevalley-Warning theorem**. We use it mostly for forms.

::: corollary cor:lpos-common-zero (Forms over a finite field) {lean="none: this library has the statement only for one form, not for a system of forms"}
If $f_1, \dots, f_m$ are forms over $\mathbb{F}_q$ and the sum of their degrees is smaller than the number of variables, then they have a common nontrivial zero. In particular $\mathbb{F}_q$ is a $C_1$ field.
:::

::: proof
The point $0$ is a common zero, and the number of common zeros is divisible by $p \geq 2$.
:::

So each quadratic form in three variables over $\mathbb{F}_q$ has a nontrivial zero. The number of variables cannot be smaller: the norm of $\mathbb{F}_{q^d}$ over $\mathbb{F}_q$ is a form of degree $d$ in $d$ variables with only the trivial zero (@exr:lpos-warning).

## Laurent series over a finite field

::: theorem thm:lpos-lang (Lang's theorem for Laurent series) {lean="none: Mathlib has the Chevalley-Warning theorem, but not Lang's theorem for Laurent series fields"}
The field $K = \mathbb{F}_q((t))$ is a $C_2$ field: each form of degree $d$ over $K$ in $n > d^2$ variables has a nontrivial zero in $K$.
:::

::: proof
Let $f(x_1, \dots, x_n)$ be the form. We multiply it by a power of $t$, so that its coefficients are in $\mathcal{O} = \mathbb{F}_q[[t]]$. We show that $f$ has a primitive zero modulo $t^m$ for each $m \geq 1$. Then $f$ has a nontrivial zero in $K$ by part 2 of @prop:lhen-compactness.

Let $N \geq 0$ be a whole number, which we choose later. We look for a zero among the polynomials of degree at most $N$ in $t$,
$$ x_i = x_{i0} + x_{i1}t + \dots + x_{iN}t^N \qquad (1 \leq i \leq n) , $$ {#eq:lpos-unknown-digits}
with $n(N + 1)$ unknown digits $x_{ij} \in \mathbb{F}_q$. We put this into $f$ and sort by powers of $t$. This gives
$$ f(x) = F_0 + F_1t + F_2t^2 + \cdots , $$
where each $F_\ell$ is $0$ or a form of degree $d$ in the digits with coefficients in $\mathbb{F}_q$. Let $M = dN + m$. The $M$ forms $F_0, \dots, F_{M - 1}$ have a common nontrivial zero by @cor:lpos-common-zero, if
$$ d(dN + m) < n(N + 1) . $$ {#eq:lpos-count-unknowns}
Since $n > d^2$, this holds for all large $N$. We fix such an $N$ and such a zero. It gives a vector $x \neq 0$ with $f(x) \equiv 0 \pmod{t^M}$.

Let $t^s$ be the largest power of $t$ that divides all $x_i$. Then $s \leq N$, because some $x_i$ is a nonzero polynomial of degree at most $N$. The vector $y = t^{-s}x$ is primitive, and $f(y) = t^{-ds}f(x)$ is divisible by $t^{M - ds}$. Here $M - ds \geq M - dN = m$. So $y$ is a primitive zero modulo $t^m$.
:::

The proof is a count of unknowns and equations. In @fig:lpos-lang the count is a picture.

::: example ex:lpos-lang-count (Five variables and four variables)
Let $d = 2$ and $m = 5$. For $n = 5$ the inequality @eq:lpos-count-unknowns is $4N + 10 < 5N + 5$. It holds for $N \geq 6$. So $35$ digits satisfy $17$ quadratic equations, and $2 \cdot 17 = 34 < 35$. For $n = 4$ the inequality is $4N + 10 < 4N + 4$, and it is false for each $N$.
:::

::: figure fig:lpos-lang {fig=t5-lpos-lang width=0.85}
Unknowns and equations for a quadratic form and $m = 5$. The full line is the sum $2(2N + 5)$ of the degrees of the equations. The dots on the steeper line are the $5(N + 1)$ unknowns for five variables. They pass the full line at $N = 6$. The open dots for four variables have the slope of the full line and stay below it.
:::

For $n = d^2$ this is more than a failure of the method. The bound $d^2$ is sharp.

::: example ex:lpos-sharp (Four variables are not enough)
Let $q$ be odd and $u \in \mathbb{F}_q^\times$ not a square. The form
$$ f(x, y, z, w) = (x^2 - uy^2) + t(z^2 - uw^2) $$
has only the trivial zero in $\mathbb{F}_q((t))$. For $x^2 - uy^2$ is the norm of $x + y\sqrt u$ from the unramified quadratic extension, and so its valuation is even or $\infty$ (@prop:lunr-norm-units). The valuation of the second part is odd or $\infty$. Two such numbers have the sum $0$ only if both are $0$.

The same construction works for each local field and each degree $d$, with the norm form of the unramified extension of degree $d$ and with $1, \pi, \dots, \pi^{d - 1}$ as factors. For $\mathbb{Q}_p$ and $d = 3$ this is @exr:lpos-nine.
:::

::: corollary cor:lpos-five (Quadratic forms in five variables) {lean="none: the proof needs Lang's theorem, which Mathlib does not have"}
Each quadratic form in at least five variables over $\mathbb{F}_q((t))$ has a nontrivial zero. This includes even $q$.
:::

Chapter 11 proves the same statement for $\mathbb{Q}_p$, with another method.

## Why the count fails for $\mathbb{Q}_p$

The elements of $\mathbb{Z}_p$ have digits too. Why can we not copy the proof? The step that fails is the sorting by powers of $t$. In $\mathbb{F}_q[[t]]$ two series are added digit by digit, so the coefficient $F_\ell$ is a form of degree $d$ in the digits. In $\mathbb{Z}_p$ there are carries. By @thm:lwit-integral the digit number $\ell$ of a sum is a polynomial in the digits of the summands, but its degree can be $p^\ell$. So the sum of the degrees grows like a power of $p$, while the number of unknowns grows only linearly in $N$. The inequality then fails for all large $m$.

This shows that the proof does not work. It does not show that the theorem is false for $\mathbb{Q}_p$. The next section answers that question.

::: check chk:lpos-c2
1. Check the theorem of Chevalley and Warning for $x^2 + y^2 + z^2 = 0$ over $\mathbb{F}_3$ by a count of the zeros.
2. Which $N$ is enough in the proof of @thm:lpos-lang for a cubic form in $10$ variables and $m = 5$?
3. Let $k$ be a $C_1$ field and $\ell/k$ a finite extension of degree $d$. Show that each $a \in k$ is a norm from $\ell$. Hint: the form $N_{\ell/k}(x) - ay^d$ has $d + 1$ variables.
:::
