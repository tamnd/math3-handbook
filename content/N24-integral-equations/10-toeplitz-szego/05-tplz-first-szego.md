---
title: The first limit theorem
---

In this section the symbol $a$ is a function in $L^1(\mathbb{T})$ with $a \ge 0$, and $a > 0$ on a set of positive measure. It need not be bounded, because we only use the matrices $T_n(a)$. The quotient of two consecutive determinants is the least value of an integral over polynomials. The Hardy space then gives its limit.

Since $\log a \le a$, the integral $\int \log a \, dm$ exists, and it is a real number or $-\infty$. We put
$$ G(a) = \exp \Big( \int \log a \, dm \Big) , \qquad G(a) = 0 \ \text{ if } \int \log a \, dm = - \infty . $$

## The quotient as a least value

For a polynomial $p(z) = \sum_{k=0}^{n-1} p_k z^k$ we have
$$ \int |p|^2 a \, dm = \sum_{j, k = 0}^{n-1} \overline{p_j} \, p_k \int z^{k-j} a \, dm = \sum_{j, k = 0}^{n-1} \overline{p_j} \, a_{j-k} \, p_k . $$ {#eq:tplz-quadratic-form}
So $T_n(a)$ is the Gram matrix of $1, z, \dots, z^{n-1}$ for the inner product $\int \overline{f} g \, a \, dm$. If the integral is 0, then $p = 0$ on the set $\{a > 0\}$, which is infinite, and so $p = 0$. Hence $T_n(a)$ is positive definite, and $D_n(a) > 0$ for each $n$.

::: lemma lem:tplz-least (The quotient of two determinants) {lean="none: the library has no Toeplitz matrices of a symbol, and the book does the elimination by hand"}
For each $n \ge 0$
$$ \frac{D_{n+1}(a)}{D_n(a)} = \min_p \int |p|^2 a \, dm = \min_q \int |q|^2 a \, dm , $$ {#eq:tplz-least}
where $p$ runs over the polynomials of degree $n$ with leading coefficient 1, and $q$ runs over the polynomials of degree at most $n$ with $q(0) = 1$.
:::

::: proof
For $n = 0$ all three numbers are $a_0$. Let $n \ge 1$, and write $p = z^n + \sum_{k < n} c_k z^k$. Let $v$ be the column with the entries $v_j = a_{j-n}$ for $0 \le j < n$. Since $a$ is real, $a_{n-k} = \overline{v_k}$. So
$$ T_{n+1}(a) = \begin{pmatrix} T_n(a) & v \\ v^* & a_0 \end{pmatrix} , \qquad \int |p|^2 a \, dm = c^* T_n(a) c + c^* v + v^* c + a_0 . $$
Write $T = T_n(a)$ and $w = c + T^{-1} v$. Then the last expression is $w^* T w + a_0 - v^* T^{-1} v$. The matrix $T$ is positive definite, so the least value is $s = a_0 - v^* T^{-1} v$, at $w = 0$. If we subtract $v^* T^{-1}$ times the first $n$ rows of $T_{n+1}(a)$ from the last row, the last row becomes $(0, \dots, 0, s)$. This does not change the determinant. So $D_{n+1}(a) = s \, D_n(a)$.

For the second form let $q(z) = z^n \overline{p(z)}$ on the circle. This is the polynomial with the coefficients $q_k = \overline{p_{n-k}}$. So $q(0) = \overline{p_n} = 1$ and $|q| = |p|$ on the circle. Each $q$ with $q(0) = 1$ comes from exactly one $p$.
:::

With $n$ the set of the polynomials $q$ grows. So the quotients decrease,
$$ a_0 = \frac{D_1(a)}{D_0(a)} \ge \frac{D_2(a)}{D_1(a)} \ge \frac{D_3(a)}{D_2(a)} \ge \cdots > 0 , $$
and they have a limit. This limit is the infimum of $\int |q|^2 a \, dm$ over all polynomials $q$ with $q(0) = 1$. @fig:tplz-minimum shows two of the best polynomials.

::: figure fig:tplz-minimum {fig=n24-tplz-minimum width=0.85}
The symbol $a(e^{i\theta}) = \frac52 - 2\cos\theta$ and the functions $|p|^2$ for the best polynomials of degree 1 and 4. The best polynomial is large where $a$ is small. The dashed curve is $\frac{2}{a}$.
:::

## The theorem

::: theorem thm:tplz-first-szego (First limit theorem of Szegő) {lean="none: the library has no Toeplitz determinants and no Hardy space"}
Let $a \ge 0$ be in $L^1(\mathbb{T})$, with $a > 0$ on a set of positive measure. Then
$$ \lim_{n \to \infty} \frac{D_{n+1}(a)}{D_n(a)} = \lim_{n \to \infty} D_n(a)^{1/n} = G(a) = \exp \Big( \int \log a \, dm \Big) . $$ {#eq:tplz-first-szego}
:::

::: proof
The second limit follows from the first one, since $D_n(a)$ is the product of the first $n$ quotients. The means of a sequence with a limit in $[-\infty, \infty)$ have the same limit, and we use this for the logarithms of the quotients.

Let $L$ be the limit of the quotients. By @lem:tplz-least it is an infimum over polynomials $q$ with $q(0) = 1$. The lower bound $L \ge G(a)$ holds for each such $q$ by the inequality of Jensen. For the upper bound we need good polynomials. We would like to take $|q|^2 = \frac{G(a)}{a}$. An outer function has this property, up to a small change of $a$, and its Fejér means are polynomials.

*Lower bound.* We may assume $G(a) > 0$, so $\log a \in L^1(\mathbb{T})$. Let $q$ be a polynomial with $q(0) = 1$. By @thm:tplz-log-integrable, $\log |q|$ is integrable with $\int \log |q| \, dm \ge \log |q(0)| = 0$. So the function $h = \log (|q|^2 a)$ is integrable. By Jensen's inequality (@prop:lsp-jensen) for the exponential function
$$ \int |q|^2 a \, dm = \int e^h \, dm \ge e^{\int h \, dm} = \exp \Big( 2 \int \log |q| \, dm + \int \log a \, dm \Big) \ge G(a) . $$

*Upper bound.* Let $\varepsilon > 0$ and $a_\varepsilon = a + \varepsilon$. The function $u = - \frac12 \log a_\varepsilon$ is integrable, and $u \le \frac12 \log \frac1\varepsilon$. By @prop:tplz-outer there is a function $F \in H^\infty$ with
$$ |F|^2 = \frac{1}{a_\varepsilon} , \qquad F(0) > 0 , \qquad F(0)^2 = \exp \Big( - \int \log a_\varepsilon \, dm \Big) = \frac{1}{G(a_\varepsilon)} . $$
The Fejér mean $\sigma_N F$ is a polynomial of degree at most $N$ with the value $F(0)$ at 0. So $q_N = \frac{\sigma_N F}{F(0)}$ is a polynomial with $q_N(0) = 1$, and
$$ L \le \int |q_N|^2 a \, dm = G(a_\varepsilon) \int |\sigma_N F|^2 a \, dm . $$ {#eq:tplz-upper}
Since $\sigma_N F = F_N * F$ with a kernel $F_N \ge 0$ of mean 1, we have $|\sigma_N F| \le \varepsilon^{-1/2}$. So the functions under the integral are at most $\frac a\varepsilon$, which is integrable. By @thm:fejr-fejer, $\sigma_N F \to F$ in $L^2(\mathbb{T})$, and a subsequence converges almost everywhere. Dominated convergence (@thm:mct-dominated) along this subsequence gives
$$ L \le G(a_\varepsilon) \int |F|^2 a \, dm = G(a_\varepsilon) \int \frac{a}{a + \varepsilon} \, dm \le G(a_\varepsilon) . $$

*The limit $\varepsilon \to 0$.* The functions $\log(a + 1) - \log(a + \varepsilon)$ for $0 < \varepsilon \le 1$ are not negative, and they increase to $\log(a+1) - \log a$ when $\varepsilon$ decreases to 0. By monotone convergence (@thm:mct-monotone) their integrals converge. Since $\log(a + 1) \le a$ is integrable, $\int \log(a + \varepsilon) \, dm \to \int \log a \, dm$, where the limit may be $-\infty$. So $G(a_\varepsilon) \to G(a)$, and $L \le G(a)$.
:::

This is the **first limit theorem of Szegő**. The word "Jensen" stands for two results in the proof. The inequality of Jensen compares the mean of an exponential function with the exponential of a mean. The formula of Jensen for zeros of holomorphic functions is behind @thm:tplz-log-integrable.

::: example ex:tplz-first-opening (The two symbols with three diagonals)
For $a = \frac52 - z - \frac1z = 2 \, |1 - \frac z2|^2$ we use @ex:tplz-one-minus-z. The mean of $\log |1 - \frac z2|$ is 0, so $G(a) = 2$. This explains the limit 2 of the opening. The upper bound shows the best polynomials for large $n$. Here $F = \frac{1}{\sqrt2 \, (1 - z/2)}$, so $q$ is close to $\frac{1}{1 - z/2} = 1 + \frac z2 + \frac{z^2}{4} + \cdots$. For $n = 1$ the best polynomial is $q = 1 + \frac25 z$, with the least value $\frac{21}{10}$.

For $a = |1 - z|^2 = 2 - z - \frac1z$ the function $\frac1a$ is not integrable. The mean of $\log |1 - z|$ is still 0, so $G(a) = 1$. We can find the least value for each $n$. Let $p$ have the degree $n$ and the leading coefficient 1, and let $r = (1 - z)p = \sum_{k=0}^{n+1} r_k z^k$. Then $r_{n+1} = -1$ and $r(1) = 0$, so $r_0 + \dots + r_n = 1$. By the inequality of Cauchy and Schwarz
$$ \int |p|^2 a \, dm = \sum_{k=0}^{n+1} |r_k|^2 \ge 1 + \frac{1}{n+1} . $$
Equality holds for $r_0 = \dots = r_n = \frac{1}{n+1}$, that is, for $p = \frac{1 + 2z + 3z^2 + \dots + (n+1) z^n}{n+1}$. So $\frac{D_{n+1}}{D_n} = \frac{n+2}{n+1}$, and the product of these quotients is $D_n = n + 1$. The quotients tend to 1, as the theorem says, but $D_n / G^n = n + 1$ has no finite limit.
:::

The second symbol is a warning. The theorem finds the exponential growth of $D_n$ and nothing finer.

## Prediction

The theorem has a meaning for random sequences. Let $X_0, X_1, X_2, \dots$ be complex random variables with the mean 0, and let the expected value of $\overline{X_j} X_k$ be $a_{j-k}$. So the correlation of two terms depends only on the difference of their indices. By @eq:tplz-quadratic-form the number $\int |p|^2 a \, dm$ for $p = z^n + \sum_{k<n} c_k z^k$ is the expected value of $|X_n + c_{n-1} X_{n-1} + \dots + c_0 X_0|^2$. So $D_{n+1}/D_n$ is the least mean square error, if we forecast $X_n$ by a linear combination of the $n$ earlier values. The limit $G(a)$ is the least error of a forecast from the whole past. If $G(a) = 0$, the past determines the next value. This happens if $a = 0$ on an arc, and also for a positive function such as $e^{-1/|\theta|}$, whose logarithm is not integrable.

Two remarks connect the section with other subjects. The best polynomials $p$ are orthogonal to $1, z, \dots, z^{n-1}$ for the inner product $\int \overline{f} g \, a \, dm$. They are the orthogonal polynomials on the unit circle, the subject of [@simon2005b]. If $a \ge 0$ is a trigonometric polynomial, the outer function $f$ with $|f|^2 = a$ is itself a polynomial. This is the theorem of Fejér and Riesz, which C6 proves.

::: check chk:tplz-first-szego
1. Compute $D_1$, $D_2$, their quotient and $G(a)$ for $a(e^{i\theta}) = 5 + 4\cos\theta = |2 + z|^2$.
2. Let $a = 2$ on one half of the circle and $a = \frac12$ on the other half. What is the limit of $D_{n+1}/D_n$? Does it depend on the position of the two halves?
3. Why is $D_{n+1}(a)/D_n(a) \le a_0$, and why is $G(a) \le a_0$?
:::
