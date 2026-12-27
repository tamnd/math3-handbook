---
title: Symbols with zeros and jumps
---

The strong limit theorem needs a logarithm $b = \log a$ with $\sum_k |k| \, |b_k|^2 < \infty$. If $a$ has a zero or a jump on the circle, this fails. For such a symbol $a \ge 0$ the first limit theorem still holds, but $D_n / G^n$ has no finite limit different from 0. In simple cases it grows or decreases like a power of $n$.

## A zero

::: proposition prop:tplz-singular-example (A double zero) {lean="none: the library has no Toeplitz determinants of a symbol; the determinant of the matrix is an exercise of the chapter in Lean"}
For $a = |1 - z|^2 = 2 - z - \frac1z$ we have $G(a) = 1$ and $D_n(a) = n + 1$ for each $n \ge 0$.
:::

::: proof
By @ex:tplz-one-minus-z the mean of $\log a = 2 \log |1 - z|$ is 0, so $G(a) = 1$. The matrix $T_n(a)$ has the number 2 on the diagonal and $-1$ on the two neighboring diagonals. As in @eq:tplz-recursion the expansion along the first row gives $D_n = 2 D_{n-1} - D_{n-2}$ for $n \ge 2$. So the differences $D_n - D_{n-1}$ are all equal to $D_1 - D_0 = 2 - 1 = 1$, and $D_n = n + 1$.
:::

The least values of @ex:tplz-first-opening are a second proof. We can also see why a power of $n$ appears. For this symbol $b = 2 \operatorname{Re} \log(1 - z)$ has the coefficients $b_k = - \frac{1}{|k|}$ for $k \ne 0$. So the sum in the strong limit theorem is $\sum_{k \ge 1} \frac1k = \infty$. A matrix of size $n$ contains only the coefficients with $|k| < n$. If we stop the sum at $n$, we get $e^{1 + 1/2 + \dots + 1/n}$, and this is $n$ times a factor that converges. This is no proof, but it gives the correct power.

## A zero and a jump at one point

Two kinds of singular points are important. A zero or a pole has the form $|1 - z|^{2\alpha}$. A jump has the form $e^{i\beta(\theta - \pi)}$ with $0 < \theta < 2\pi$, which takes the value $e^{-i\pi\beta}$ on one side of $z = 1$ and $e^{i\pi\beta}$ on the other side. Together they are
$$ \omega_{\alpha, \beta}(e^{i\theta}) = |1 - e^{i\theta}|^{2\alpha} \, e^{i\beta(\theta - \pi)} , \qquad 0 < \theta < 2\pi , $$ {#eq:tplz-pure}
with complex numbers $\alpha$ and $\beta$. For $\operatorname{Re} \alpha > - \frac12$ this function is integrable.

We repeat the calculation with the sum. The logarithm of the first factor has the coefficients $- \frac{\alpha}{|k|}$. By @ex:tplz-hilbert the function $i(\pi - \theta)$ has the coefficients $\frac1k$, so the logarithm of the second factor has the coefficients $- \frac{\beta}{k}$. Hence
$$ k \, b_k \, b_{-k} = k \Big( - \frac{\alpha}{k} - \frac{\beta}{k} \Big) \Big( - \frac{\alpha}{k} + \frac{\beta}{k} \Big) = \frac{\alpha^2 - \beta^2}{k} \qquad (k \ge 1) . $$ {#eq:tplz-exponent}
The sum up to $n$ is close to $(\alpha^2 - \beta^2) \log n$. So we expect that $D_n / G^n$ behaves like $n^{\alpha^2 - \beta^2}$. A zero makes the determinants grow, and a jump with a real $\beta$ makes them decrease. The two effects can cancel. The function $1 - z$ is $\omega_{1/2, 1/2}$, so the exponent is 0, and indeed $D_n(1 - z) = 1$ for all $n$.

::: example ex:tplz-jump (A jump)
Let $\alpha = 0$ and $\beta = \frac12$. The symbol $e^{i(\theta - \pi)/2}$ runs through one half of the unit circle and jumps back at $z = 1$ from $i$ to $-i$. Its coefficients are $a_k = \frac{1}{\pi (1/2 - k)}$, and $G = e^{b_0} = 1$. The program gives the determinants, and the last row compares them with the expected power $n^{-1/4}$.

| $n$ | 4 | 8 | 16 | 32 | 64 | 128 |
| --- | --- | --- | --- | --- | --- | --- |
| $D_n$ | 0.45565 | 0.38343 | 0.32248 | 0.27119 | 0.22804 | 0.19176 |
| $n^{1/4} D_n$ | 0.64438 | 0.64485 | 0.64496 | 0.64499 | 0.64500 | 0.64500 |

So $D_n$ is close to $0.645 \, n^{-1/4}$. @exr:tplz-jump-power proves the power $n^{-\beta^2}$ for each $\beta$ that is not an integer.
:::

::: algorithm alg:tplz-power (The power of n)
Input: a function `a` that returns the Fourier coefficients of a symbol with $G = 1$, and a size $n$. Output: the slope of $\log |D_n|$ as a function of $\log n$, computed from the sizes $n$ and $2n$. It is the function `Power` of the package `examples/N24/toeplitz`.

```go file=examples/N24/toeplitz/toeplitz.go region=power
d, e := cmplx.Abs(Det(a, n)), cmplx.Abs(Det(a, 2*n))
return math.Log(e/d) / math.Ln2
```
:::

For the jump the slopes are $-0.24896$, $-0.24993$ and $-0.25000$ for $n = 4$, $16$ and $64$. For the double zero they are $0.848$, $0.957$ and $0.989$. They tend to 1 more slowly, because $D_n = n + 1$ is not exactly a multiple of $n$. @fig:tplz-growth shows the three kinds of growth.

::: figure fig:tplz-growth {fig=n24-tplz-growth width=0.8}
The numbers $D_n / G^n$ with logarithmic scales on both axes. From above to below: a symbol with a double zero, $|1 - z|^2$; a symbol with neither zero nor jump, $\frac52 - z - \frac1z$; a symbol with a jump, $e^{i(\theta - \pi)/2}$. The slopes for large $n$ are 1, 0 and $-\frac14$.
:::

## The general statement

Michael Fisher and Robert Hartwig studied such symbols for questions of physics and said in 1968 which power to expect [@fisherhartwig1969]. A symbol may have several singular points $z_1, \dots, z_R$ on the circle.

::: definition def:tplz-fisher-hartwig (Fisher-Hartwig symbol)
A **Fisher-Hartwig symbol** is a function of the form
$$ a(z) = e^{V(z)} \prod_{j=1}^{R} \omega_{\alpha_j, \beta_j} \Big( \frac{z}{z_j} \Big) , $$ {#eq:tplz-fisher-hartwig}
where $V$ is a function on $\mathbb{T}$ with derivatives of all orders, $z_1, \dots, z_R$ are different points of the circle, and $\alpha_j, \beta_j \in \mathbb{C}$ with $\operatorname{Re} \alpha_j > - \frac12$.
:::

The following theorem is by Torsten Ehrhardt. Percy Deift, Alexander Its and Igor Krasovsky gave a second proof. We state it in the form of [@deiftitskrasovsky2011, Theorem 1.1].

::: theorem thm:tplz-fisher-hartwig (Determinants of Fisher-Hartwig symbols) {lean="none: the library has no Toeplitz determinants of a symbol, and the book states the theorem without a proof"}
Let $a$ be the symbol @eq:tplz-fisher-hartwig. Suppose that $|\operatorname{Re} \beta_j - \operatorname{Re} \beta_k| < 1$ for all $j, k$, and that no number $\alpha_j + \beta_j$ or $\alpha_j - \beta_j$ is a negative integer. Then there is a number $E \ne 0$ with
$$ \lim_{n \to \infty} \frac{D_n(a)}{G^n \, n^{\delta}} = E , \qquad G = e^{V_0} , \qquad \delta = \sum_{j=1}^{R} (\alpha_j^2 - \beta_j^2) . $$ {#eq:tplz-power-law}
:::

The source also gives $E$ by a formula. For $V = 0$ and one point with $\alpha = 1$ and $\beta = 0$ we have $E = 1$ by @prop:tplz-singular-example. If all $\alpha_j$ and $\beta_j$ are 0, the statement is the strong limit theorem for smooth symbols.

The condition on the numbers $\beta_j$ has a reason. One symbol can have different forms @eq:tplz-fisher-hartwig. We may add 1 to one $\beta_j$ and subtract 1 from another one, and this changes the function only by a constant factor. In general the exponent $\delta$ changes, so not every form can give the correct power. If the real parts of the $\beta_j$ differ by less than 1, the form gives the largest real part of $\delta$ among all of them. In the other case we first go to a form with the largest $\operatorname{Re} \delta$. If the real parts of its $\beta_j$ differ by less than 1, we can use the theorem for this form. If two of them differ by exactly 1, several forms have the same largest value. Estelle Basor and Craig Tracy said what to expect then, and [@deiftitskrasovsky2011] proves it. The exponent there is the largest one, and the constant is a sum with one term for each form that attains it, with factors that depend on $n$.

These theorems do not cover all symbols of this kind. In the form in which [@deiftitskrasovsky2011] states them (read in December 2026), they leave out infinitely many singular points, and points at which $\alpha_j + \beta_j$ or $\alpha_j - \beta_j$ is a negative integer.

::: pitfall pit:tplz-sign (Signs and zeros)
Read the sign conventions before you use a formula from another book. Some authors write $\alpha$ for our $2\alpha$, or $-\beta$ for our $\beta$. The exponent $\alpha^2 - \beta^2$ does not notice the sign of $\beta$, but the constant $E$ can depend on it when there are several points. A zero of $a$ on the circle does not make $D_n$ small. For $|1 - z|^2$ the determinants grow, although the geometric mean is 1.
:::

::: check chk:tplz-singular
1. Which power of $n$ belongs to $|1 - z|^4$, and which one to $|1 - z|^{-1/2}$?
2. Let $a = |1 - z^2|^2 = 2 - z^2 - z^{-2}$. Find the singular points, $\alpha_j$, $\beta_j$ and $\delta$. Compare with $D_n = \big( \frac n2 + 1 \big)^2$ for even $n$.
3. For $a(z) = z$ the determinants are 0. Write $z$ in the form @eq:tplz-pure with a constant factor. Which hypothesis of @thm:tplz-fisher-hartwig fails?
:::
