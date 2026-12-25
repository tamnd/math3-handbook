---
title: Solutions
---

## Check yourself

::: answer chk:fagr-examples
1. The plain sums are $\sqrt4 \, X_k$, that is $10, -2 + 2i, -2, -2 - 2i$. The means are $\frac52, \frac{-1 + i}{2}, -\frac12, \frac{-1 - i}{2}$.
2. They have modulus $1$, and they turn a sum into a product.
3. $1024^2 = 1048576$.
:::

::: answer chk:fagr-characters
1. $\chi(x)\chi(-x) = \chi(0) = 1$, so $\chi(-x) = \chi(x)^{-1}$. For a complex number of modulus $1$ the inverse is the conjugate.
2. Nine, by @prop:fagr-product. Each value is a product of two cube roots of unity, so it is a cube root of unity.
3. $\overline{\chi_2}\chi_5 = \chi_3$ is not trivial, so the mean is $0$.
:::

::: answer chk:fagr-fourier
1. They are the extensions of the trivial character of $H$, so there are $\frac{24}{4} = 6$.
2. $\hat\chi(\psi) = \langle \psi, \chi \rangle$ is $1$ for $\psi = \chi$ and $0$ for all other $\psi$.
3. We need $\hat f \hat g = \hat f$ for all $f$, so $\hat g = 1$ everywhere, and $g = |G| \, \delta_0$.
:::

::: answer chk:fagr-dirichlet
1. $\varphi(12) = 4$.
2. For $n \equiv 4 \pmod 5$.
3. Then $\chi(a) = 0$ for every $\chi$, so the left side is $0$, although $n \equiv a$.
:::

::: answer chk:fagr-uses
1. Here $c(1) = 1$ and $c(0) = c(2) = 0$, so $\lambda_k = e^{-2\pi i k/3}$: the numbers $1$, $e^{-2\pi i/3}$ and $e^{2\pi i/3}$.
2. $2^n \delta_0$, by the sum rule @eq:fagr-sum-rule.
3. $k = 1$ and $k = N - 1$, where $\cos^2 \frac{\pi k}{N}$ is closest to $1$.
:::

::: answer chk:fagr-fft
1. $\frac{16}{2} \cdot 4 = 32$.
2. $3$ is $011$ in binary, and $110$ is $6$. So $a_3$ stands at the place $6$.
3. Otherwise $q$ has no inverse modulo $p$. Then different pairs $(u, v)$ give the same $j = qu + pv$, and some $j$ do not occur.
:::

::: answer chk:fagr-multiplication
1. The product has $201$ coefficients, so $N = 256$.
2. The coefficient $-1$ of $x^2$ is added to the constant term, so the result is $(0, 0)$.
3. The computed coefficients have small errors, and the digits and carries are defined for integers only.
:::

## Solutions

::: solution exr:fagr-z4
$\chi_k(j) = i^{jk}$, so for $j = 0, 1, 2, 3$ the rows are $\chi_0 = (1, 1, 1, 1)$, $\chi_1 = (1, i, -1, -i)$, $\chi_2 = (1, -1, 1, -1)$ and $\chi_3 = (1, -i, -1, i)$. Then $4 \langle \chi_1, \chi_3 \rangle = 1 \cdot 1 + (-i)(-i) + (-1)(-1) + i \cdot i = 1 - 1 + 1 - 1 = 0$.
:::

::: solution exr:fagr-indicator
Only $j = 0$ contributes, so $\hat f(k) = \frac1N$ for every $k$. The mean of $|f|^2$ is $\frac1N$, and $\sum_k |\hat f(k)|^2 = N \cdot \frac{1}{N^2} = \frac1N$.
:::

::: solution exr:fagr-count-64
$\frac{64}{2} \log_2 64 = 32 \cdot 6 = 192$. The direct sum takes $64^2 = 4096$, about $21$ times as many.
:::

::: solution exr:fagr-bits
By @eq:fagr-walsh-character they are the eight functions $(-1)^{a_1 x_1 + a_2 x_2 + a_3 x_3}$ with $a \in (\mathbb{Z}/2\mathbb{Z})^3$. The value at $(1, 1, 0)$ is $1$ when $a_1 = a_2$, and at $(0, 1, 1)$ when $a_2 = a_3$. So there are two, for $a = (0, 0, 0)$ and $a = (1, 1, 1)$. This agrees with @thm:fagr-dual-size: the two elements generate a subgroup with $4$ elements, and $\frac84 = 2$.
:::

::: solution exr:fagr-mod-eight
The units are $1, 3, 5, 7$, and $9$, $25$ and $49$ are $1$ modulo $8$. So $\chi(n)^2 = 1$ and all values are $1$ or $-1$. Since $7 \equiv 3 \cdot 5$, a character is determined by $\chi(3)$ and $\chi(5)$. There are $\varphi(8) = 4$ characters, so all four choices occur. The values at $1, 3, 5, 7$ are
$$ \chi_0 = (1, 1, 1, 1) , \quad \chi_1 = (1, 1, -1, -1) , \quad \chi_2 = (1, -1, 1, -1) , \quad \chi_3 = (1, -1, -1, 1) , $$
and all are $0$ at even $n$. By @eq:fagr-progression with $a = 3$ the indicator of the class $3$ is $\frac14 (\chi_0 + \chi_1 - \chi_2 - \chi_3)$.
:::

::: solution exr:fagr-circulant-row
The matrix is symmetric, so the first row is also the first column, and $c = (2, -1, 0, -1)$. By @eq:fagr-eigenvalue $\lambda_k = 2 - e^{-2\pi i k/4} - e^{2\pi i k/4} = 2 - 2\cos \frac{\pi k}{2}$. For $k = 0, 1, 2, 3$ this is $0, 2, 4, 2$. The vectors $\frac12 (\chi_k(0), \chi_k(1), \chi_k(2), \chi_k(3))$ are an orthonormal basis of $\mathbb{C}^4$.
:::

::: solution exr:fagr-walsh-square
For $n = 0$ both claims hold for the matrix $(1)$. Let them hold for $V = W_{n-1}$. The transpose of a block matrix exchanges the two blocks off the diagonal and transposes each block. Here these two blocks are equal and all blocks are symmetric, so $W_n$ is symmetric. The product of the blocks is
$$ W_n^2 = \begin{pmatrix} V^2 + V^2 & V^2 - V^2 \\ V^2 - V^2 & V^2 + V^2 \end{pmatrix} = \begin{pmatrix} 2V^2 & 0 \\ 0 & 2V^2 \end{pmatrix} = 2 \cdot 2^{n-1} I = 2^n I . $$
:::

::: solution exr:fagr-six
Here $j = 3u + 2v$. For $u = 0$ the inner sums are the transform of $(a_0, a_2, a_4) = (1, 3, 5)$, which is $(9, -3 + \sqrt3 \, i, -3 - \sqrt3 \, i)$. For $u = 1$ they are the transform of $(a_3, a_5, a_1) = (4, 6, 2)$, which is $(12, -2\sqrt3 \, i, 2\sqrt3 \, i)$. Now $A_k$ is the entry $k \bmod 3$ of the first list plus $(-1)^k$ times that entry of the second. So
$$ A = \big( 21, \; -3 + 3\sqrt3 \, i, \; -3 + \sqrt3 \, i, \; -3, \; -3 - \sqrt3 \, i, \; -3 - 3\sqrt3 \, i \big) . $$
The method counts $6 \cdot (2 + 3) = 30$ multiplications, and the direct sum $36$.
:::

::: solution exr:fagr-cube-walk
1. One step has $\mu(0) = \frac12$ and $\mu(e) = \frac{1}{2n}$ for each of the $n$ lists $e$ with a single one. By @eq:fagr-eigenvalue $\lambda_a = \frac12 + \frac{1}{2n} \sum_{i=1}^n (-1)^{a_i}$. The sum has $|a|$ terms $-1$ and $n - |a|$ terms $1$, so $\lambda_a = \frac12 + \frac{n - 2|a|}{2n} = 1 - \frac{|a|}{n}$.
2. For $n = 3$ there are $1, 3, 3, 1$ lists with $|a| = 0, 1, 2, 3$. Since $\hat p_0 = \frac18$ everywhere, inversion at $x = 0$ gives, for $t \ge 1$,
$$ p_t(0) = \frac18 \Big( 1 + 3 \Big( \frac23 \Big)^t + 3 \Big( \frac13 \Big)^t \Big) . $$
For $t = 2$ this is $\frac18 \big( 1 + \frac43 + \frac13 \big) = \frac13$. The paths are: stay twice, with probability $\frac14$, or change a bit and change the same bit back, with probability $\frac12 \cdot \frac16 = \frac{1}{12}$. The sum is $\frac13$.
:::

::: hint exr:fagr-poisson
Insert @eq:fagr-inversion on the left. The restriction of $\chi$ to $H$ is a character of $H$, so its mean over $H$ is $1$ or $0$. In $\mathbb{Z}/N\mathbb{Z}$ let $H$ be the $n$ multiples of $m$. Then $\chi_k(mj) = e^{2\pi i jk/n}$, and this is $1$ for all $j$ exactly when $n$ divides $k$. For $H = \{0\}$ the formula is inversion at $0$. For $H = G$ it is the definition of $\hat f(\chi_0)$.
:::

::: hint exr:fagr-orthogonality-again
The values form a finite set that is closed under products. If it has $m$ elements, multiplication by a value permutes them, so $z^m = 1$ for each value $z$, and the $m$ values are all the $m$-th roots of unity. If $\chi(a) = z$, then $x \mapsto x + a$ maps the solutions of $\chi(x) = 1$ onto the solutions of $\chi(x) = z$.
:::

::: hint exr:fagr-inversion-again
Multiplication by $\psi$ permutes $\hat G$, so $S = \sum_\chi \chi(x)$ satisfies $\psi(x) S = S$. The right side of @eq:fagr-inversion is $\sum_y f(y) \, \frac{1}{|G|} \sum_\chi \chi(x - y)$, and only $y = x$ remains. Here you need $|\hat G| = |G|$.
:::

::: hint exr:fagr-radix-three
Take $p = 3$ in @eq:fagr-general-step, and let $E_k, O_k, Q_k$ be the inner sums for $s = 0, 1, 2$. At $k + lm$ the inner sums are the same and $\omega_N^{-s(k + lm)} = \omega_N^{-sk} \omega_3^{-sl}$. The count satisfies $M(3m) = 3M(m) + 2m$ with $M(1) = 0$.
:::

::: hint exr:fagr-double-dual-again
The map $k \mapsto \chi_k$ carries the characters of $\hat G$ to those of $\mathbb{Z}/N\mathbb{Z}$, which are $k \mapsto e^{2\pi i jk/N} = \chi_k(j)$. For the product, a character of the dual of $G \times H$ is a function of the pair $(\chi, \psi)$ by @prop:fagr-product. Use the same proposition again for $\hat G \times \hat H$.
:::

::: hint exr:fagr-cooley-tukey
1. The inner sums are $r_1$ transforms of length $r_2$, with $r_1 r_2^2 = N r_2$ operations. The outer sum has $r_1$ terms for each of the $N$ values of $k$.
2. Use the first part with $r_2 \cdots r_n$ in place of $r_2$, and induction on $n$.
3. $\frac{r}{\log_2 r}$ is $2$, $1.893$ and $2$ for $r = 2, 3, 4$. The function $\frac{x}{\log x}$ decreases up to $x = e$ and increases after it. The gain is between $5$ and $6$ percent.
:::

::: hint exr:fagr-dirichlet-four
1. The series is $1 - 3^{-s} + 5^{-s} - \cdots$, with terms whose absolute values decrease to $0$. For $s = 1$ integrate $\frac{1}{1 + x^2} = 1 - x^2 + \dots \pm x^{2n} + r_n(x)$ over $[0, 1]$, with $|r_n(x)| \le x^{2n+2}$.
2. Expand the finite product over $p \le P$ in geometric series, and use the unique factorization of $n$. The logarithm of the product differs from $\sum_p \chi(p) p^{-s}$ by at most $\sum_p p^{-2s}$, since $|\log(1 - u) + u| \le u^2$ for $|u| \le \frac12$.
3. Use @eq:fagr-prime-sum for $a = 1$ and $a = 3$. The term with $\chi_0$ tends to infinity.
:::

::: solution exr:fagr-compute
The programs are `DFT` and `InPlace` in `examples/N8/fft/fft.go`. The table shows one run in Go 1.26 on a shared virtual server with a 2.0 GHz processor. The times are in milliseconds, and they change from run to run and from machine to machine.

| $N$ | $N^2$ | $\frac N2 \log_2 N$ | direct | fast | largest difference |
| --- | --- | --- | --- | --- | --- |
| $2^4$ | $256$ | $32$ | $0.0036$ | $0.0004$ | $1.1 \cdot 10^{-15}$ |
| $2^6$ | $4096$ | $192$ | $0.021$ | $0.0018$ | $4 \cdot 10^{-15}$ |
| $2^8$ | $65536$ | $1024$ | $0.34$ | $0.0083$ | $2.2 \cdot 10^{-14}$ |
| $2^{10}$ | $1048576$ | $5120$ | $8.6$ | $0.046$ | $8 \cdot 10^{-14}$ |
| $2^{12}$ | $16777216$ | $24576$ | $485$ | $0.215$ | $3.6 \cdot 10^{-13}$ |
| $2^{14}$ | $268435456$ | $114688$ | $9800$ | $0.98$ | $1.9 \cdot 10^{-12}$ |
| $2^{16}$ | $4294967296$ | $524288$ | $220000$ | $5.8$ | $8.2 \cdot 10^{-12}$ |

When $N$ becomes four times as large, the direct count grows by the factor $16$. In this run the direct time grows by $16$ to $56$ from $2^6$ on, more than the count at large $N$. The likely reason is that the powers $w_r$ are then read from distant places in memory. The fast count grows by $4 \cdot \frac{n + 2}{n}$ from $N = 2^n$ to $2^{n+2}$, and the fast time by $4$ to $6$. A transform and its inverse by the fast method at $N = 2^{16}$ return the input with an error of $1.2 \cdot 10^{-15}$. This suggests that the differences in the table come mostly from the direct sum, which adds $N$ rounded terms.
:::

::: solution exr:fagr-lean
Mathlib has the statement as the lemma `ZMod.dft_dft`.

```lean
import Mathlib

example (N : ℕ) [NeZero N] (Φ : ZMod N → ℂ) :
    ZMod.dft (ZMod.dft Φ) = fun j ↦ (N : ℂ) • Φ (-j) :=
  ZMod.dft_dft Φ
```

The code was checked with Lean 4.36.0 and Mathlib.

The plain sum is $N$ times our transform on $\mathbb{Z}/N\mathbb{Z}$. Two transforms give the factor $N^2$, and $N^2 \cdot \frac1N = N$.
:::
