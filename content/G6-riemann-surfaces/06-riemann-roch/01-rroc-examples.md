---
title: Counting functions with given poles
---

Fix a point $\infty$ on a compact Riemann surface and allow poles only there, of order at most $n$. The number of independent functions grows with $n$. In three examples we know it for every $n$.

In this chapter $X$ is a compact Riemann surface of genus $g$, and $K$ is a canonical divisor on $X$.

## Three tables

On $\mathbb{P}^1$ the space $L(n \infty)$ consists of the polynomials of degree at most $n$ (@prop:divl-sphere-spaces). On a torus $\mathbb{C}/\Lambda$ the functions $1, \wp, \wp', \dots$ span $L(n [0])$ (@prop:divl-torus-spaces). On $y^2 = x^5 - 1$, a surface of genus $2$, the monomials $x^i y^j$ with $j \leq 1$ and $2i + 5j \leq n$ form a basis of $L(n \infty)$ (@prop:divl-hyperelliptic-basis). The dimensions are these.

| $n$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $l(n \infty)$ on $\mathbb{P}^1$, $g = 0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ |
| $l(n [0])$ on $\mathbb{C}/\Lambda$, $g = 1$ | $1$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| $l(n \infty)$ on $y^2 = x^5 - 1$, $g = 2$ | $1$ | $1$ | $2$ | $2$ | $3$ | $4$ | $5$ |

In the first row $l(D) - \deg D$ is always $1$. In the second row it is $1$ for $n = 0$ and $0$ for $n \geq 1$. In the third row it is $1, 0, 0, -1, -1, -1, -1$. In each row it settles at $1 - g$. So the genus, a number from topology, can be read off from functions. The dimension $l(D)$ is never smaller than $\deg D + 1 - g$ in the tables, and the excess
$$ l(D) - (\deg D + 1 - g) $$ {#eq:rroc-excess}
is $2, 1, 1, 0, 0, 0, 0$ in the third row. It is large for small $n$ and $0$ for large $n$.

## The degree is not enough

On $\mathbb{P}^1$ the number $l(D)$ depends only on $\deg D$. On a torus this holds for $\deg D \neq 0$. In genus $2$ it fails for more degrees.

::: example ex:rroc-degree-two (Degree 2 in genus 2)
On $y^2 = x^5 - 1$ let $Q_0 = (1, 0)$. The function $x$ lies in $L(2 \infty)$, so $l(2 \infty) = 2$. We compute $l(Q_0 + \infty)$. The function $x - 1$ has a zero of order $2$ at $Q_0$ and a pole of order $2$ at $\infty$. For $f \in L(Q_0 + \infty)$ the product $f \cdot (x - 1)$ has no pole outside $\infty$, a pole of order at most $3$ at $\infty$, and a zero at $Q_0$. By the table it is $a + b x$ with $a, b \in \mathbb{C}$, and $a + b = 0$. So $f \cdot (x - 1) = b (x - 1)$, and $f = b$ is constant. Hence $l(Q_0 + \infty) = 1$, although $2 \infty$ and $Q_0 + \infty$ have the same degree.
:::

So a formula for $l(D)$ needs a second term that sees more of $D$ than its degree. In the table this term is $0$ for large degree.

## Riemann's count

In 1857 Riemann counted the constants in a function with given poles. Let $p_1, \dots, p_m$ be different points of $X$, and allow a simple pole at each. Let $\sigma_i$ be a differential with a double pole at $p_i$, residue $0$, and no other pole (@thm:hodg-singularities), and let $\omega_1, \dots, \omega_g$ be a basis of $\Omega(X)$. If $f$ has at most the allowed poles, then
$$ df = c_1 \sigma_1 + \dots + c_m \sigma_m + b_1 \omega_1 + \dots + b_g \omega_g $$ {#eq:rroc-riemann-count}
with numbers $c_i$ and $b_j$, because the right side can be chosen with the poles of $df$, and the difference is holomorphic. Conversely the right side is $df$ for a function $f$ exactly when its $2g$ periods are $0$. The constants $c_i$, $b_j$ and the constant of integration are $m + g + 1$ numbers, and the periods give $2g$ linear equations. So at least
$$ m + g + 1 - 2g = m + 1 - g $$
constants remain free. The count is exact when the equations are independent. They need not be, and then more constants are free. The number of dependent equations is the second term.

Section 6.2 carries out this count for every effective divisor. Sections 6.3 and 6.4 identify the second term. It is $l(K - D)$. The answer is the Riemann-Roch theorem
$$ l(D) - l(K - D) = \deg D + 1 - g , $$
valid for every divisor $D$ on $X$. On $y^2 = x^5 - 1$ we may take $K = 2 \infty$ (@eq:divl-dx). Then $l(K - n \infty) = l((2 - n) \infty)$ is $2, 1, 1, 0, 0, \dots$ for $n = 0, 1, 2, 3, 4, \dots$, which is the list of the excesses.

::: check chk:rroc-examples
1. On a torus, find the excess @eq:rroc-excess for $D = n [0]$ with $n \geq 0$, and compare it with $l(-n [0])$.
2. On $y^2 = x^5 - 1$ show that $l(Q_0 + Q_1) = 1$ for two different points $Q_0, Q_1$ with $y = 0$. Multiply by $(x - x(Q_0))(x - x(Q_1))$.
3. In Riemann's count take $m = 1$ and $g = 1$. How many of the $2$ period equations are independent on a torus?
:::
