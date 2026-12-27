---
title: Where the eigenvalues lie
---

Let $a \in L^\infty(\mathbb{T})$ be real. Then $a_{-k} = \overline{a_k}$, so the matrix $T_n(a)$ is self-adjoint and has $n$ real eigenvalues, repeated by their multiplicity. We write them in rising order,
$$ \lambda_1^{(n)} \le \lambda_2^{(n)} \le \dots \le \lambda_n^{(n)} . $$
The infinite operator $T(a)$ has a full interval as its spectrum (@cor:tplz-real-symbol). For the matrices we can say more. For large $n$ their eigenvalues are distributed like the values of $a$ on the circle (@fig:tplz-histogram).

::: figure fig:tplz-histogram {fig=n24-tplz-histogram width=0.85}
The 60 eigenvalues of $T_{60}(a)$ for $a(e^{i\theta}) = 2\cos\theta + \cos 2\theta$, plotted over $\frac{j - 1/2}{60}$. The curve is the graph of $a$ in rising order: its value at $t$ is the number $c$ such that $a \le c$ on a set of measure $t$.
:::

## Corners of a product

By @pit:tplz-sections the corners do not follow the rule $T_n(ab) = T_n(a) T_n(b)$. The next lemma shows that the error is small compared with the size of the matrix. We measure a matrix by its Hilbert-Schmidt norm, the root of the sum of the squares of the moduli of its entries. The unit matrix of size $n$ has the norm $\sqrt n$.

::: lemma lem:tplz-corner-error (The error for corners) {lean="none: the library has no Toeplitz matrices of a symbol"}
Let $a, b \in L^\infty(\mathbb{T})$. Then
$$ \lVert T_n(ab) - T_n(a) T_n(b) \rVert_{\mathrm{HS}}^2 \le \lVert a \rVert_\infty^2 \sum_{l \in \mathbb{Z}} \min(|l|, n) \, |b_l|^2 , $$ {#eq:tplz-corner-error}
and the right side divided by $n$ tends to 0 for $n \to \infty$.
:::

::: proof
Let $\Pi_n$ be the orthogonal projection of $L^2(\mathbb{T})$ onto the span of $1, z, \dots, z^{n-1}$. Then $T_n(a)$ is the matrix of $f \mapsto \Pi_n (af)$ on this span. As in the proof of @prop:tplz-product we split $bf = \Pi_n(bf) + (I - \Pi_n)(bf)$ and get
$$ T_n(ab) f - T_n(a) T_n(b) f = \Pi_n \, a \, (I - \Pi_n) (bf) . $$
The multiplication by $a$ has the norm $\lVert a \rVert_\infty$, and $\lVert \Pi_n \rVert = 1$. So the square of the Hilbert-Schmidt norm is at most $\lVert a \rVert_\infty^2$ times
$$ \sum_{k=0}^{n-1} \lVert (I - \Pi_n)(b z^k) \rVert_2^2 = \sum_{k=0}^{n-1} \ \sum_{j < 0 \text{ or } j \ge n} |b_{j-k}|^2 . $$
For $l = j - k$ we count the numbers $k \in \{0, \dots, n-1\}$ for which $k + l$ is outside $\{0, \dots, n-1\}$. There are $\min(|l|, n)$ of them. This gives @eq:tplz-corner-error.

After the division by $n$ the sum has the terms $\min(\frac{|l|}{n}, 1) |b_l|^2$. Each term tends to 0 and is at most $|b_l|^2$, and $\sum_l |b_l|^2 < \infty$. So the sum tends to 0 by dominated convergence.
:::

::: lemma lem:tplz-traces (Traces of powers) {lean="none: the library has no Toeplitz matrices of a symbol"}
Let $a \in L^\infty(\mathbb{T})$, not necessarily real, and let $k \ge 1$. Then
$$ \frac1n \operatorname{tr} T_n(a)^k \longrightarrow \int a^k \, dm \qquad (n \to \infty) . $$
:::

::: proof
The matrix $T_n(a^k)$ has the diagonal entries $(a^k)_0 = \int a^k \, dm$, so $\frac1n \operatorname{tr} T_n(a^k) = \int a^k \, dm$ for each $n$. We compare $T_n(a)^k$ with $T_n(a^k)$ in steps. Let $E_i = T_n(a^{i+1}) - T_n(a^i) T_n(a)$ for $1 \le i < k$. The sum
$$ \sum_{i=1}^{k-1} E_i \, T_n(a)^{k-1-i} = \sum_{i=1}^{k-1} \Big( T_n(a^{i+1}) \, T_n(a)^{k-(i+1)} - T_n(a^i) \, T_n(a)^{k-i} \Big) $$
is equal to $T_n(a^k) - T_n(a)^k$, because the other terms cancel. By @lem:tplz-corner-error, $\lVert E_i \rVert_{\mathrm{HS}} / \sqrt n \to 0$. The norm of $T_n(a)$ is at most $\lVert a \rVert_\infty$. So $X_n = T_n(a^k) - T_n(a)^k$ satisfies $\lVert X_n \rVert_{\mathrm{HS}} / \sqrt n \to 0$. By the inequality of Cauchy and Schwarz the trace of a matrix $X$ of size $n$ satisfies $|\operatorname{tr} X| \le \sqrt n \, \lVert X \rVert_{\mathrm{HS}}$. So $\frac1n \operatorname{tr} X_n \to 0$.
:::

## The theorem

::: theorem thm:tplz-distribution (Distribution of the eigenvalues) {lean="none: the library has no Toeplitz matrices of a symbol"}
Let $a \in L^\infty(\mathbb{T})$ be real, and let $\alpha$ and $\beta$ be the least and the greatest number in its essential range. Then all eigenvalues $\lambda_j^{(n)}$ of $T_n(a)$ are in $[\alpha, \beta]$, and for each continuous function $F$ on $[\alpha, \beta]$
$$ \lim_{n \to \infty} \frac1n \sum_{j=1}^{n} F \big( \lambda_j^{(n)} \big) = \int F(a) \, dm . $$ {#eq:tplz-distribution}
:::

::: proof
Let $p$ be a polynomial of degree less than $n$ with $\int |p|^2 \, dm = 1$, whose coefficients are an eigenvector for the eigenvalue $\lambda$. By @eq:tplz-quadratic-form, $\lambda = \int |p|^2 a \, dm$. This is a mean of the values of $a$ with the weight $|p|^2$, so $\alpha \le \lambda \le \beta$.

For $F(x) = x^k$ with $k \ge 1$ the sum $\sum_j F(\lambda_j^{(n)})$ is $\operatorname{tr} T_n(a)^k$ (@thm:trace-det-eigenvalues), and @eq:tplz-distribution is @lem:tplz-traces. For $F = 1$ both sides are 1. So the statement holds for each polynomial $F$.

Let $F$ be continuous and $\varepsilon > 0$. By the theorem of Weierstrass (@thm:sw-weierstrass) there is a polynomial $Q$ with $|F - Q| \le \varepsilon$ on $[\alpha, \beta]$. Both the mean over the eigenvalues and the integral change by at most $\varepsilon$, if we replace $F$ by $Q$. So for large $n$ the two sides of @eq:tplz-distribution differ by at most $3\varepsilon$.
:::

The theorem counts eigenvalues.

::: corollary cor:tplz-count (Counting eigenvalues) {lean="none: the library has no Toeplitz matrices of a symbol"}
Let $a$ be as in the theorem, and let $c$ be a real number with $m\{a = c\} = 0$. Then the number of the eigenvalues of $T_n(a)$ that are at most $c$, divided by $n$, tends to $m\{a \le c\}$.
:::

::: proof
For $\delta > 0$ let $F$ be the continuous function that is 1 on $(-\infty, c]$, is 0 on $[c + \delta, \infty)$ and is linear between them. The quotient in question is at most $\frac1n \sum_j F(\lambda_j^{(n)})$. This tends to $\int F(a) \, dm \le m\{a < c + \delta\}$. With the function that is 1 on $(-\infty, c - \delta]$ and 0 on $[c, \infty)$ we get the lower bound $m\{a \le c - \delta\}$. For $\delta \to 0$ the two bounds tend to $m\{a \le c\}$ and $m\{a < c\}$, and these are equal.
:::

If $a \ge \delta > 0$ is bounded, we may take $F = \log$. The product of the eigenvalues is $D_n(a)$, so $\frac1n \log D_n(a) \to \int \log a \, dm$. This is the limit of $D_n(a)^{1/n}$ in the first limit theorem, proved in a second way. The new proof does not give the limit of the quotients, and it needs a lower bound for $a$.

::: example ex:tplz-second-difference (The second difference)
Let $a = 2 - z - \frac1z$, so $a(e^{i\theta}) = 2 - 2\cos\theta$. For $1 \le j \le n$ let $\varphi = \frac{j\pi}{n+1}$, and let $x$ be the vector with the entries $x_k = \sin(k\varphi)$ for $k = 1, \dots, n$. We put $x_0 = 0$ and $x_{n+1} = \sin(j\pi) = 0$. Then for $1 \le k \le n$
$$ - x_{k-1} + 2x_k - x_{k+1} = 2x_k - 2 \sin(k\varphi) \cos\varphi = (2 - 2\cos\varphi) \, x_k . $$
So $x$ is an eigenvector of $T_n(a)$, and the $n$ eigenvalues are
$$ \lambda_j^{(n)} = 2 - 2\cos\frac{j\pi}{n+1} = 4 \sin^2 \frac{j\pi}{2(n+1)} , \qquad j = 1, \dots, n . $$ {#eq:tplz-second-difference}
They are the values of $a$ at equally spaced points of the upper half of the circle. For this symbol @eq:tplz-distribution says that a Riemann sum tends to $\frac1\pi \int_0^\pi F(2 - 2\cos\theta) \, d\theta$. By symmetry this is the mean of $F(a)$ over the whole circle.

The largest eigenvalue is $4 - 4\sin^2 \frac{\pi}{2(n+1)}$. Its distance to the maximum 4 of the symbol is about $\frac{\pi^2}{n^2}$. For other symbols with a smooth maximum the distance has the same order (@exr:tplz-largest-eigenvalue).
:::

::: pitfall pit:tplz-complex (Complex symbols)
The theorem is false for complex symbols. All eigenvalues of $T_n(z)$ are 0, because the matrix is triangular with zeros on the diagonal. For $F(w) = |w|^2$ the left side of @eq:tplz-distribution is 0, but the mean of $|z|^2$ is 1. @lem:tplz-traces is still true: the traces of the powers are 0, and so is the mean of $z^k$ for $k \ge 1$. The proof stops at the theorem of Weierstrass, because polynomials in $w$ do not approximate a function such as $|w|^2$ on a disc.
:::

::: check chk:tplz-eigenvalues
1. Let $a = 1$ on an arc of measure $\frac14$ and $a = 0$ elsewhere. About how many eigenvalues of $T_{1000}(a)$ are larger than $\frac12$?
2. For $a(e^{i\theta}) = 2\cos\theta$, which number does the mean of the squares of the eigenvalues of $T_n(a)$ tend to? Compare with the exact value of $\operatorname{tr} T_n(a)^2$.
3. In the proof of the distribution theorem, where is it used that $a$ is real?
:::
