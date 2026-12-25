---
title: Sudan's algorithm
---

The Berlekamp-Welch algorithm finds $E$ and $N$ with $N(\alpha_i) = y_i E(\alpha_i)$ for all $i$ (@eq:bwd-welch). Put $Q(x, y) = N(x) - yE(x)$. This is a polynomial in two variables that is 0 at all received points $(\alpha_i, y_i)$. The message is a factor: $N = fE$ gives $Q = -E \cdot (y - f)$. But $Q$ has degree 1 in $y$, so it can hold only one message. To find several messages, we allow more powers of $y$.

We need the degree of $Q(x, f(x))$. If $\deg f < k$, the monomial $x^i y^j$ becomes a polynomial of degree at most $i + (k - 1)j$. In @fig:ldec-monomials this number is at most 12.

::: definition def:ldec-weighted-degree (Weighted degree)
Let $k \ge 2$. The $(1, k - 1)$-**weighted degree** of the monomial $x^i y^j$ is $i + (k - 1)j$. The $(1, k - 1)$-weighted degree of a polynomial $Q(x, y) \ne 0$ is the largest weighted degree of a monomial in $Q$. We write $N_k(D)$ for the number of monomials of weighted degree at most $D$.
:::

::: lean def:ldec-weighted-degree
:::

::: figure fig:ldec-monomials {fig=d5-ldec-monomials width=0.72}
The monomials $x^i y^j$ with $i + 3j \le 12$, for $k = 4$. There are $N_4(12) = 35$ of them. This is more than 32, so a polynomial $Q$ with these monomials exists for $\operatorname{RS}_{32}[32, 4]$.
:::

::: proposition prop:ldec-interpolation (Interpolation in two variables)
Let $k \ge 2$ and $D \ge 0$, and put $\ell = \lfloor D/(k - 1) \rfloor$.

1. We have
$$ N_k(D) = (\ell + 1)(D + 1) - \frac{(k - 1)\ell(\ell + 1)}{2} > \frac{(D + 1)^2}{2(k - 1)} . $$ {#eq:ldec-count}
2. If $N_k(D) > n$, then for every $y \in \mathbb{F}_q^n$ there is a polynomial $Q \ne 0$ of weighted degree at most $D$ with $Q(\alpha_i, y_i) = 0$ for $1 \le i \le n$.
:::

::: proof
For part 1, let $a = k - 1$. For each $j$ with $0 \le j \le \ell$ there are $D + 1 - aj$ values of $i$, and the sum over $j$ is the formula. Write $D + 1 = a\ell + s$ with $1 \le s \le a$. Then $2a N_k(D) - (D + 1)^2 = a^2 \ell + 2as - s^2$, by expansion. This is positive because $s^2 \le as$.

For part 2, the unknowns are the $N_k(D)$ coefficients of $Q$. Each condition $Q(\alpha_i, y_i) = 0$ is one linear equation without a constant term. The linear map from the coefficients to the $n$ values has rank at most $n$. By @thm:rank-nullity-maps its kernel has dimension at least $N_k(D) - n > 0$.
:::

::: lean prop:ldec-interpolation
:::

::: proposition prop:ldec-divides (Many agreements give a factor)
Let $k \ge 2$, and let $Q \ne 0$ have weighted degree at most $D$ and $Q(\alpha_i, y_i) = 0$ for all $i$. If $\deg f < k$ and $f(\alpha_i) = y_i$ for more than $D$ indices $i$, then $y - f(x)$ divides $Q(x, y)$.
:::

::: proof
The polynomial $g(x) = Q(x, f(x))$ has degree at most $D$, or it is 0. For each index with $f(\alpha_i) = y_i$ we have $g(\alpha_i) = Q(\alpha_i, y_i) = 0$. So $g$ has more than $D$ distinct roots. By @thm:pring-roots, $g = 0$.

View $Q$ as a polynomial in $y$ with coefficients in the ring $\mathbb{F}_q[x]$. The polynomial $y - f$ is monic in $y$, so @thm:pring-division gives $Q = (y - f)P + g_0$ with $g_0 \in \mathbb{F}_q[x]$. Put $y = f(x)$. Then $g_0 = Q(x, f(x)) = 0$.
:::

::: lean prop:ldec-divides
:::

::: definition def:ldec-sudan (Sudan's algorithm)
Let $2 \le k \le n$, and let $D$ be the least number with $N_k(D) > n$. **Sudan's algorithm** for $\operatorname{RS}_q[n, k]$ is @alg:ldec-sudan.
:::

::: lean def:ldec-sudan
:::

::: algorithm alg:ldec-sudan (Sudan)
1. input: distinct points $\alpha_1, \dots, \alpha_n$, a dimension $k \ge 2$ and a word $y$
2. $D \leftarrow$ the least number with $N_k(D) > n$
3. find $Q \ne 0$ of weighted degree at most $D$ with $Q(\alpha_i, y_i) = 0$ for all $i$, by Gaussian elimination
4. find all $f$ with $\deg f < k$ such that $y - f(x)$ divides $Q$ (Section 13.7)
5. output: those $f$ with $f(\alpha_i) = y_i$ for at least $D + 1$ indices $i$
:::

::: theorem thm:ldec-sudan (Sudan)
Let $2 \le k \le n$, and let $D$ be as in @def:ldec-sudan. For every $y$, Sudan's algorithm returns exactly the polynomials $f$ of degree less than $k$ with $f(\alpha_i) \ne y_i$ for at most $n - D - 1$ indices $i$. There are at most $D/(k - 1)$ of them. The radius satisfies
$$ n - D - 1 \ge n - \bigl\lceil \sqrt{2n(k - 1)} \, \bigr\rceil . $$ {#eq:ldec-sudan-radius}
:::

::: proof
By @prop:ldec-interpolation a polynomial $Q$ exists. Let $f$ disagree with $y$ in at most $n - D - 1$ places. Then it agrees in at least $D + 1$ places, and @prop:ldec-divides says that step 4 finds it. Step 5 keeps it and removes all others.

If $y - f_1, \dots, y - f_m$ divide $Q$ for distinct $f_i$, then the $f_i$ are $m$ roots of $Q$, seen as a polynomial in $y$ over the domain $\mathbb{F}_q[x]$. By @thm:pring-roots, $m \le \deg_y Q \le D/(k - 1)$.

For the radius, let $D \ge 1$. By the choice of $D$ we have $N_k(D - 1) \le n$, and @eq:ldec-count gives $D^2 < 2(k - 1)n$. So $D < \sqrt{2n(k - 1)}$, and $D + 1 \le \lceil \sqrt{2n(k - 1)} \, \rceil$, since $D$ is an integer. For $D = 0$ the last inequality is true as well.
:::

::: lean thm:ldec-sudan
:::

::: example ex:ldec-sudan-hand (Two codewords for one word)
Take $\operatorname{RS}_5[5, 2]$ with the points $0, 1, 2, 3, 4$. The code has $d = 4$ and corrects one error. We receive $y = (0, 1, 2, 2, 1)$. For $D = 2$ there are 6 monomials $1, x, y, x^2, xy, y^2$, and $6 > 5$. A polynomial that vanishes at the five points $(0, 0), (1, 1), (2, 2), (3, 2), (4, 1)$ is
$$ Q = y^2 - x^2 = (y - x)(y + x) . $$
The factors give $f_1 = x$ and $f_2 = -x$. Each agrees with $y$ in $D + 1 = 3$ places. So with two errors the message is $x$ or $-x$, and $y$ does not say which.
:::

@fig:ldec-sudan shows another word with two answers.

::: figure fig:ldec-sudan {fig=d5-ldec-sudan width=0.75}
A word of $\operatorname{RS}_{13}[13, 2]$ and the zeros of $Q = 3(y - 2x - 1)(y + x - 1)(y - 4x^2 - 12x - 11)$. The lines $y = 2x + 1$ and $y = 1 - x$ pass through five received points each. The last factor passes through the four others.
:::

Here $D = 4$, and the radius is $13 - 5 = 8$, against 5 for unique decoding. The third factor of $Q$ is no answer, because $\deg f = 2$ and $k = 2$.

## When it corrects more

Sudan's algorithm is never worse than the algorithm of Chapter 8. Let $D' = \lfloor (n + k - 1)/2 \rfloor$. The monomials with $j \le 1$ are enough for $N_k(D') \ge 2(D' + 1) - (k - 1) > n$. So $D \le D'$, and the radius is at least $n - D' - 1 = \lfloor (n - k)/2 \rfloor$.

For $n \to \infty$ and $k/n \to R > 0$, use only the monomials with $j \le \ell$ for a fixed $\ell \ge 1$. Their number is at least $(\ell + 1)(D + 1) - (k - 1)\ell(\ell + 1)/2$. It is larger than $n$ for $D/n$ near $1/(\ell + 1) + \ell R/2$. So the fraction of errors tends to
$$ \max_{\ell \ge 1} \Bigl( \frac{\ell}{\ell + 1} - \frac{\ell R}{2} \Bigr) , $$ {#eq:ldec-sudan-rate}
where $\ell = 1$ gives $(1 - R)/2$. For $\ell \ge 2$ the term for $\ell$ exceeds $(1 - R)/2$ exactly when $R < 1/(\ell + 1)$. So Sudan's algorithm corrects more than half the distance, for long codes, if and only if $R < 1/3$. The estimate @eq:ldec-sudan-radius gives the fraction $1 - \sqrt{2R}$. It shows an improvement only for $R < 3 - 2\sqrt{2} \approx 0.17$.

::: check chk:ldec-sudan
1. Compute $N_3(4)$. Which code length $n$ is the largest for which $D = 4$ is enough when $k = 3$?
2. In @ex:ldec-sudan-hand, let $y = (0, 1, 2, 3, 4)$. Show that $Q = (y - x) \cdot x$ is a possible result of step 3. Which $f$ does the algorithm return?
3. The proof of @prop:ldec-divides uses that the points $\alpha_i$ are distinct. Where?
:::
