---
title: Taylor polynomials
---

The tangent line $t(x) = f(a) + f'(a)(x - a)$ is the polynomial of degree at most 1 with the same value and the same derivative as $f$ at $a$. A polynomial of degree $n$ has $n + 1$ coefficients, so it can match $f$ and its first $n$ derivatives at $a$. The coefficients take a short form in powers of $x - a$.

::: lemma lem:tay-coefficients (Coefficients from derivatives)
Let $p(x) = \sum_{k=0}^{n} c_k (x - a)^k$. Then $p^{(k)}(a) = k!\, c_k$ for $0 \le k \le n$, and $p^{(k)} = 0$ for $k > n$.
:::

::: proof
By @prop:power-rule and the chain rule, the derivative of order $k$ of $(x - a)^j$ is $j(j - 1) \cdots (j - k + 1)(x - a)^{j - k}$ for $k \le j$, and 0 for $k > j$. At $x = a$ this is 0 unless $k = j$, and for $k = j$ it is $k!$. So only the term with $j = k$ contributes to $p^{(k)}(a)$, and it gives $k!\, c_k$.
:::

::: lean lem:tay-coefficients
:::

So $c_k = p^{(k)}(a)/k!$, and a polynomial of degree at most $n$ is determined by its value and its first $n$ derivatives at one point. This gives the polynomial we want.

::: definition def:taylor-polynomial (Taylor polynomial)
Let $f$ have derivatives up to the order $n$ at $a$. The **Taylor polynomial** of degree $n$ of $f$ at $a$ is
$$ T_n(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!} (x - a)^k = f(a) + f'(a)(x - a) + \frac{f''(a)}{2} (x - a)^2 + \dots + \frac{f^{(n)}(a)}{n!} (x - a)^n . $$ {#eq:tay-polynomial}
:::

::: lean def:taylor-polynomial
:::

We write $T_n f$ or $T_{n, a} f$ when the function or the point is not clear from the context. By @lem:tay-coefficients, $T_n$ is the only polynomial $p$ of degree at most $n$ with $p^{(k)}(a) = f^{(k)}(a)$ for $k = 0, 1, \dots, n$. The polynomial $T_1$ is the tangent line, and $T_{n+1} = T_n + \frac{f^{(n+1)}(a)}{(n+1)!}(x - a)^{n+1}$: each degree adds one term. The degree of $T_n$ is less than $n$ when $f^{(n)}(a) = 0$.

::: definition def:taylor-remainder (Taylor remainder)
The **Taylor remainder** of order $n$ of $f$ at $a$ is the error $R_n(x) = f(x) - T_n(x)$.
:::

::: lean def:taylor-remainder
:::

The rest of the chapter is about the size of $R_n(x)$. First, some Taylor polynomials.

::: example ex:tay-polynomials (Polynomials and the geometric series)
1. Let $f$ be a polynomial of degree at most $n$. Then $f - T_n$ is a polynomial of degree at most $n$ whose first $n$ derivatives at $a$ are 0, so it is 0 by @lem:tay-coefficients. So $T_n = f$, and $R_n = 0$. For example, at $a = 1$ the polynomial $x^3$ is $1 + 3(x - 1) + 3(x - 1)^2 + (x - 1)^3$, since its derivatives at 1 are $1$, $3$, $6$ and $6$.
2. Let $f(x) = 1/(1 - x)$ on $(-\infty, 1)$ and $a = 0$. By induction, $f^{(k)}(x) = k!/(1 - x)^{k+1}$, so $f^{(k)}(0)/k! = 1$ and $T_n(x) = 1 + x + x^2 + \dots + x^n$. The geometric sum gives the remainder exactly: $R_n(x) = x^{n+1}/(1 - x)$. It tends to 0 as $n \to \infty$ for $|x| < 1$, and it is large for $x$ near 1.
3. Let $f(x) = \sqrt{1 + x}$ on $(-1, \infty)$ and $a = 0$. Then $f'(x) = \tfrac12 (1 + x)^{-1/2}$, $f''(x) = -\tfrac14 (1 + x)^{-3/2}$ and $f'''(x) = \tfrac38 (1 + x)^{-5/2}$. So
$$ T_3(x) = 1 + \frac x2 - \frac{x^2}{8} + \frac{x^3}{16} . $$
:::

The examples of this chapter also use the functions $\exp$, $\sin$ and $\cos$. Chapter 16 defines them and proves the facts we need: $\exp' = \exp$, $\exp(0) = 1$, $\exp(x) > 0$ for all $x$, and $\exp(1) = e$; $\sin' = \cos$, $\cos' = -\sin$, $\sin 0 = 0$, $\cos 0 = 1$, and $|\sin x| \le 1$, $|\cos x| \le 1$. No theorem of this chapter depends on these facts.

::: example ex:tay-exp-sin (The exponential, the sine and the cosine)
1. All derivatives of $\exp$ are $\exp$, with the value 1 at 0. So the Taylor polynomial of $\exp$ at 0 is
$$ T_n(x) = 1 + x + \frac{x^2}{2!} + \dots + \frac{x^n}{n!} , $$
as in @fig:tay-polys-exp.
2. The derivatives of $\sin$ are $\cos$, $-\sin$, $-\cos$, $\sin$, and then the cycle repeats. At 0 they take the values $1, 0, -1, 0$. So the even terms vanish, and
$$ T_{2m+1}(x) = T_{2m+2}(x) = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \dots + (-1)^m \frac{x^{2m+1}}{(2m+1)!} . $$
@fig:tay-polys-sin shows these polynomials.
3. In the same way, the Taylor polynomial of $\cos$ at 0 has only even terms: $T_{2m}(x) = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \dots + (-1)^m \frac{x^{2m}}{(2m)!}$.
:::

::: figure fig:tay-polys-sin {fig=n1-taylor-polys-sin width=0.8}
The graph of $\sin$ on $[-7, 7]$, in ink, and its Taylor polynomials of degree 1, 3, 5, 7 and 9 at 0, in colour. The polynomial of degree 9 follows the sine over more than one period, and then turns away.
:::

::: check chk:tay-polynomial
1. Find the Taylor polynomial of degree 3 of $x^3 - 2x$ at $a = 2$.
2. Find $T_2$ of $1/x$ at $a = 1$.
3. Find $T_4$ of $\cos$ at 0, and $T_4$ of $1/(1 - x)$ at 0.
:::
