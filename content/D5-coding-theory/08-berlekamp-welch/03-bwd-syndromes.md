---
title: Syndromes and the key equation
---

The syndrome of Section 2.5 depends only on the error, and it has only $n - k$ letters. The decoders of the next three sections start from it.

From here to Section 8.6 the code is the cyclic code $\operatorname{RS}_q[n, k]$ of @thm:rsb-cyclic-rs, with $n = q - 1$, $1 \le k < n$ and a generator $\alpha$ of $\mathbb{F}_q^\times$. The positions are numbered from 0 to $n - 1$, and the codewords are the words with $c(\alpha^j) = 0$ for $1 \le j \le n - k$. We assume $t \ge 1$.

## Power sums of the errors

Let $y = c + e$, where $e$ has the nonzero letters $Y_1, \dots, Y_w$ at the positions $i_1, \dots, i_w$. We call $X_l = \alpha^{i_l}$ the location and $Y_l$ the value of an error. The locations are distinct and not 0. The syndromes are
$$ S_j = y(\alpha^j) = e(\alpha^j) = \sum_{l=1}^{w} Y_l X_l^j \qquad (1 \le j \le 2t) . $$ {#eq:bwd-syndromes}
The receiver knows the left side and wants the $X_l$ and $Y_l$. The equations are not linear in the $X_l$, but again a polynomial with the right zeros helps.

::: definition def:bwd-error-locator (Error locator polynomial)
The **error locator polynomial** of $e$ is $\Lambda(x) = \prod_{l=1}^{w} (1 - X_l x) = 1 + \Lambda_1 x + \dots + \Lambda_w x^w$.
:::

::: lean def:bwd-error-locator
:::

Its zeros are the inverses $X_l^{-1}$, each of them simple. For $w = 0$ we have $\Lambda = 1$.

::: definition def:bwd-error-evaluator (Error evaluator polynomial)
The **error evaluator polynomial** of $e$ is $\Omega(x) = \sum_{l=1}^{w} Y_l X_l \prod_{m \ne l} (1 - X_m x)$.
:::

::: lean def:bwd-error-evaluator
:::

It has degree less than $w$, and $\Omega = 0$ for $w = 0$. The syndromes are the coefficients of $S(x) = S_1 + S_2 x + \dots + S_{2t} x^{2t - 1}$.

::: definition def:bwd-key-equation (Key equation)
The **key equation** for $S$ asks for polynomials $A \ne 0$ and $B$ over $\mathbb{F}_q$ with
$$ A(x) S(x) \equiv B(x) \pmod{x^{2t}} , \qquad \deg A \le t , \quad \deg B < t . $$ {#eq:bwd-key}
:::

::: lean def:bwd-key-equation
:::

::: theorem thm:bwd-key-equation (The key equation holds) {lean="none: needs the syndromes as power series and the coprimality of the locator and the evaluator; the proof is long"}
For every error $e$ we have $\Lambda S \equiv \Omega \pmod{x^{2t}}$ and $\gcd(\Lambda, \Omega) = 1$. If $w \le t$, then $(\Lambda, \Omega)$ is a solution of the key equation.
:::

::: proof
By @eq:bwd-syndromes, $S(x) = \sum_{l=1}^{w} Y_l X_l \sum_{j=0}^{2t-1} (X_l x)^j$. The geometric sum satisfies $(1 - X_l x) \sum_{j=0}^{2t-1} (X_l x)^j = 1 - (X_l x)^{2t} \equiv 1 \pmod{x^{2t}}$. So the product of $\Lambda$ with the term number $l$ is congruent to $Y_l X_l \prod_{m \ne l} (1 - X_m x)$. The sum of these is $\Omega$.

A common factor of $\Lambda$ and $\Omega$ of positive degree would have some $X_l^{-1}$ as a zero, since $\Lambda$ is a product of linear factors. But
$$ \Omega(X_l^{-1}) = Y_l X_l \prod_{m \ne l} (1 - X_m X_l^{-1}) \ne 0 , $$ {#eq:bwd-omega-value}
since $Y_l \ne 0$ and the locations are distinct. For $w = 0$ the gcd of 1 and 0 is 1. The degrees are $\deg \Lambda = w \le t$ and $\deg \Omega < w$ or $\Omega = 0$.
:::

For $w \le t$ compare the coefficients of $x^{j-1}$ in the congruence for $w < j \le 2t$. On the right they are 0, so
$$ S_j + \Lambda_1 S_{j-1} + \dots + \Lambda_w S_{j-w} = 0 \qquad (w < j \le 2t) . $$ {#eq:bwd-recurrence}
So the syndromes satisfy a linear recurrence with the coefficients of $\Lambda$.

::: example ex:bwd-key (The word of Section 8.2 again)
Let $q = 7$, $\alpha = 3$ and $k = 2$, so $t = 2$. In @ex:bwd-welch the errors are $Y_1 = 6 - 5 = 1$ at the position 1 and $Y_2 = 2 - 6 = 3$ at the position 4. The locations are $X_1 = 3$ and $X_2 = 3^4 = 4$. The received word gives $S_1, \dots, S_4 = 1, 1, 2, 2$. The two polynomials are $\Lambda = (1 - 3x)(1 - 4x) = 1 + 5x^2$ and $\Omega = 3(1 - 4x) + 12(1 - 3x) = 1 + x$. The product $S\Lambda$ is $(1 + x + 2x^2 + 2x^3)(1 + 5x^2) \equiv 1 + x + 7x^2 + 7x^3 = 1 + x \pmod{x^4}$.
:::

## Newton's identities and other multipliers

Suppose that all error values are 1, as for every binary code (Section 8.7). Then $S_j$ is the power sum $p_j(X_1, \dots, X_w)$, and $\Lambda_m = (-1)^m e_m(X_1, \dots, X_w)$ with the elementary symmetric polynomials $e_m$. [[newton-identities|Newton's identities]] (@prop:splf-newton-identities) say $S_m + \Lambda_1 S_{m-1} + \dots + \Lambda_{m-1} S_1 = -m \Lambda_m$ for $1 \le m \le 2t$, with $\Lambda_m = 0$ for $m > w$. The left side is the coefficient of $x^{m-1}$ in $\Lambda S$, and the right side is that of $-\Lambda'$. So in this case the key equation is a list of Newton's identities, and $\Omega = -\Lambda'$.

A GRS code has the parity check matrix with the entries $u_i \alpha_i^j$ (@thm:rsb-grs-dual). Its syndromes are $\sum_i u_i e_i \alpha_i^j$ for $0 \le j < n - k$. They have the same form as @eq:bwd-syndromes, with $u_i e_i$ in place of $Y_l X_l$ and $\alpha_i$ in place of $X_l$. If no point is 0, everything in this section stays true.

::: check chk:bwd-syndromes
1. All $2t$ syndromes are 0, and $w \le t$. What do you know about $e$?
2. Compute $\Lambda$, $\Omega$ and $S$ for one error with $X_1 = 2$ and $Y_1 = 4$ over $\mathbb{F}_7$, with $t = 2$.
3. Is $(x\Lambda, x\Omega)$ a solution of the key equation if $w < t$?
:::
