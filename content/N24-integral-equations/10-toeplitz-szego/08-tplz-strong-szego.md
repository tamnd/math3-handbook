---
title: The strong limit theorem
---

The first limit theorem gives the limit of $D_{n+1}/D_n$. The determinants themselves are finer. For the opening symbol $D_n / 2^n$ has the limit $\frac43$, and for $|1 - z|^2$ the same quotient $D_n / G^n = n + 1$ has no limit. This section finds the limit of $D_n / G^n$ when the symbol has a logarithm whose Fourier coefficients are small enough.

## Symbols with a logarithm

Let $b$ be a function on $\mathbb{T}$ with
$$ \sum_{k \in \mathbb{Z}} |b_k| < \infty \qquad \text{and} \qquad \sum_{k \in \mathbb{Z}} |k| \, |b_k|^2 < \infty . $$ {#eq:tplz-smooth}
By the first condition $b$ is continuous (@thm:fser-absolute-convergence). A function with a continuous second derivative satisfies both, since then $|b_k| \le \frac{C}{k^2}$. Let $\mathcal{W}$ be the set of all such functions, with the norm
$$ \lVert b \rVert_{\mathcal{W}} = \sum_k |b_k| + \Big( \sum_k |k| \, |b_k|^2 \Big)^{1/2} . $$

::: lemma lem:tplz-algebra (An algebra of symbols) {lean="none: the library does not have this algebra of functions on the circle"}
If $b, c \in \mathcal{W}$, then $bc \in \mathcal{W}$ and $\lVert bc \rVert_{\mathcal{W}} \le \lVert b \rVert_{\mathcal{W}} \lVert c \rVert_{\mathcal{W}}$. Moreover $e^b \in \mathcal{W}$.
:::

::: proof
The coefficients of the product are $(bc)_k = \sum_l b_l c_{k-l}$. So $\sum_k |(bc)_k| \le \sum_l |b_l| \cdot \sum_l |c_l|$. Since $\sqrt{|k|} \le \sqrt{|l|} + \sqrt{|k - l|}$, we have
$$ \sqrt{|k|} \, |(bc)_k| \le \sum_l \sqrt{|l|} \, |b_l| \, |c_{k-l}| + \sum_l |b_l| \, \sqrt{|k-l|} \, |c_{k-l}| . $$
Each sum on the right is the convolution of a sequence in $\ell^1$ and a sequence in $\ell^2$. By the triangle inequality in $\ell^2$, its norm in $\ell^2$ is at most the product of the two norms. With $\beta_1 = \sum_k |b_k|$ and $\beta_2 = \big( \sum_k |k| |b_k|^2 \big)^{1/2}$, and $\gamma_1$, $\gamma_2$ for $c$, we get
$$ \lVert bc \rVert_{\mathcal{W}} \le \beta_1 \gamma_1 + \beta_2 \gamma_1 + \beta_1 \gamma_2 \le (\beta_1 + \beta_2)(\gamma_1 + \gamma_2) . $$
So $\lVert b^n \rVert_{\mathcal{W}} \le \lVert b \rVert_{\mathcal{W}}^n$. The space $\mathcal{W}$ is complete, since it is a space of sequences with weights. Hence the series $\sum_n \frac{b^n}{n!}$ converges in $\mathcal{W}$. It also converges uniformly to $e^b$, so $e^b \in \mathcal{W}$.
:::

Now let $a = e^b$ with $b \in \mathcal{W}$. We split $b$ into its mean and two halves, and take exponentials:
$$ b_+ = \sum_{k \ge 1} b_k z^k , \quad b_- = \sum_{k \ge 1} b_{-k} z^{-k} , \qquad a_+ = e^{b_+} , \quad a_- = e^{b_-} , \quad G = e^{b_0} , \qquad a = G \, a_- \, a_+ . $$ {#eq:tplz-factors}
The functions $b_+$ and $a_+^{\pm 1} = e^{\pm b_+}$ are in $H^\infty$, because the products of functions in $H^\infty$ are in $H^\infty$ and the exponential series converges uniformly. In the same way $\overline{b_-}$ and $\overline{a_-^{\pm 1}}$ are in $H^\infty$. All these functions have the mean value 1 or 0: $(a_\pm^{\pm 1})_0 = 1$ and $(b_\pm)_0 = 0$.

::: pitfall pit:tplz-no-log (A symbol without zeros need not be an exponential)
The function $z$ is continuous without zeros on the circle, but it is not $e^b$ with a continuous $b$. Such a $b$ would be $i\theta$ plus a constant, and this jumps by $2\pi i$ after one turn. The strong limit theorem fails for symbols of this kind. For $a = z \big( \frac52 - z - \frac1z \big)$ the determinants are $D_n(a) = (-1)^n$ (@exr:tplz-winding-one). The factor $z$ has the modulus 1, but it destroys the growth like $2^n$.
:::

## The theorem

::: theorem thm:tplz-strong-szego (Strong limit theorem of Szegő) {lean="none: the library has no Toeplitz determinants of a symbol and no determinants of operators"}
Let $a = e^b$, where $\sum_k |b_k| < \infty$ and $\sum_k |k| \, |b_k|^2 < \infty$. Then
$$ \lim_{n \to \infty} \frac{D_n(a)}{G^n} = \exp \Big( \sum_{k=1}^{\infty} k \, b_k \, b_{-k} \Big) , \qquad G = e^{b_0} . $$ {#eq:tplz-strong-szego}
:::

::: proof
The idea: the two factors $a_+$ and $a_-$ give triangular matrices with the number 1 on the diagonal. If we multiply the matrix of $T(a)$ by their inverses from the correct sides, the corner of the product is the product of the corners, and the determinant does not change. The new operator is the identity plus a trace class operator, and it is a product of four exponentials.

*Step 1: the factors.* Let $X = T(b_+)$ and $Y = T(b_-)$. For functions in $H^\infty$ the Toeplitz operator is the multiplication, so $T(b_+^n) = X^n$. The exponential series converges uniformly, so $T(a_+^{\pm 1}) = e^{\pm X}$. By the second case of @prop:tplz-product also $T(b_-^n) = Y^n$ and $T(a_-^{\pm 1}) = e^{\pm Y}$. With @eq:tplz-three-factors for the symbols $a_-$, $1$ and $a_+$ we get
$$ T(a) = G \, T(a_-) \, T(a_+) = G \, e^{Y} e^{X} . $$ {#eq:tplz-ul}
Let
$$ A = \frac1G \, T(a_+^{-1}) \, T(a) \, T(a_-^{-1}) = e^{-X} e^{Y} e^{X} e^{-Y} . $$ {#eq:tplz-four}

*Step 2: the corners.* Let $\Pi_n$ be the projection of $H^2$ onto the polynomials of degree less than $n$. The matrix of $L = T(a_+^{-1})$ is lower triangular with 1 on the diagonal. In its first $n$ rows only the first $n$ columns are not zero, so $\Pi_n L = \Pi_n L \Pi_n$. The matrix of $U = T(a_-^{-1})$ is upper triangular with 1 on the diagonal, and $U \Pi_n = \Pi_n U \Pi_n$. Hence
$$ \Pi_n A \Pi_n = \frac1G \, (\Pi_n L \Pi_n) (\Pi_n T(a) \Pi_n) (\Pi_n U \Pi_n) . $$
The first and the third matrix have the determinant 1. So
$$ \det (\Pi_n A \Pi_n) = \frac{D_n(a)}{G^n} , $$ {#eq:tplz-corner-det}
where the determinant is the one of a matrix of size $n$.

*Step 3: the commutator.* Since $\overline{b_-} \in H^\infty$ and $b_+ \in H^\infty$, @prop:tplz-product gives
$$ T(b_-) T(b_+) = T(b_- b_+) , \qquad T(b_+) T(b_-) = T(b_+ b_-) - H(b_+) H(\tilde b_-) . $$
So $YX - XY = H(b_+) H(\tilde b_-)$. By @prop:tplz-hankel-compact and @eq:tplz-smooth both factors are Hilbert-Schmidt operators. The trace is $\sum_{k \ge 1} k \, b_k b_{-k}$, by @eq:tplz-product-trace.

*Step 4: the limit.* By @thm:tplz-exponentials, $A - I$ is a trace class operator, and $\det A = \exp \sum_{k \ge 1} k \, b_k b_{-k}$. By part 1 of @thm:fdet-trace-class-determinant, $\det(\Pi_n A \Pi_n) \to \det A$. With @eq:tplz-corner-det this is the claim.
:::

This is the **strong limit theorem of Szegő**. Two continuous logarithms of $a$ differ by a constant $2\pi i m$ with an integer $m$. So $G$ and the limit do not depend on the choice of $b$. Harold Widom was the first to prove it with operators [@widom1976]. The proof above follows a simpler version by Estelle Basor and William Helton, which the survey [@deiftitskrasovsky2013] describes. @fig:tplz-triangular shows why the corner of size $n$ of a product of three factors is a product of corners in step 2.

::: figure fig:tplz-triangular {fig=n24-tplz-triangular width=0.95}
The three factors in step 2: the lower triangular matrix of $T(a_+^{-1})$, the matrix of $T(a)$, and the upper triangular matrix of $T(a_-^{-1})$. The thick squares are the corners of size $n$. The first $n$ rows on the left and the first $n$ columns on the right meet only the corner of the matrix in the middle.
:::

The order in @eq:tplz-ul is essential. The upper triangular operator $T(a_-)$ stands on the left. In the product $T(a_+) T(a_-)$, with the lower triangular factor on the left, the corner is the product of the corners, and its determinant is exactly 1 for each $n$. This is the usual factorization of a matrix by elimination. But $G \, T(a_+) T(a_-)$ is not $T(a)$. The exponent in the theorem measures how much the order matters. It is the trace of the commutator $YX - XY$ of the logarithms $X = T(b_+)$ and $Y = T(b_-)$ of the two factors.

::: algorithm alg:tplz-constants (The constants of the strong limit theorem)
Input: a function `b` that returns the Fourier coefficient $b_k$ of $b = \log a$, and the number of terms. Output: $G = e^{b_0}$ and the limit in @eq:tplz-strong-szego. It is the function `Constants` of the package `examples/N24/toeplitz`.

```go file=examples/N24/toeplitz/toeplitz.go region=constants
sum := complex(0, 0)
for k := 1; k <= terms; k++ {
    sum += complex(float64(k), 0) * b(k) * b(-k)
}
return cmplx.Exp(b(0)), cmplx.Exp(sum)
```
:::

## Three symbols

For the opening symbol $\frac52 - z - \frac1z$ we found $b_0 = \log 2$ and $b_k = - \frac{2^{-|k|}}{|k|}$ in @sec:tplz-opening. Both conditions hold, and the limit of $D_n / 2^n$ is $\exp \sum_{k \ge 1} \frac{4^{-k}}{k} = \frac43$. So both questions of the opening have an answer.

::: example ex:tplz-exponential-symbol (The number e as a limit of determinants)
Let $a(z) = e^{z + 1/z}$. Here $b_1 = b_{-1} = 1$, and all other $b_k$ are 0. So $G = 1$, and the limit of $D_n(a)$ is $e^1 = 2.718281828\dots$. The product of the two exponential series gives the entries $a_k = \sum_{m \ge 0} \frac{1}{m! \, (m + |k|)!}$. The operator $A$ is the one of @ex:tplz-four-shifts.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| $D_n(a)$ | 2.27959 | 2.66638 | 2.71486 | 2.71814 | 2.718278 | 2.7182817 |
| $e - D_n(a)$ | $4.4 \cdot 10^{-1}$ | $5.2 \cdot 10^{-2}$ | $3.4 \cdot 10^{-3}$ | $1.4 \cdot 10^{-4}$ | $4.1 \cdot 10^{-6}$ | $8.6 \cdot 10^{-8}$ |

The determinants converge faster than every power $q^n$ with $0 < q < 1$.
:::

::: example ex:tplz-constant-determinants (Determinants that do not change)
Let $a = \frac{1}{|1 - z/2|^2}$. From the geometric series $a_k = \frac43 \, 2^{-|k|}$, for example $a_0 = \sum_{k \ge 0} 4^{-k} = \frac43$. Now $b_k = \frac{2^{-|k|}}{|k|}$ for $k \ne 0$ and $b_0 = 0$. So $G = 1$, and the strong limit theorem gives the limit $\frac43$. Here the determinants are $D_n(a) = \frac43$ for each $n \ge 1$. Indeed, for $n \ge 1$ the polynomial $q = 1 - \frac z2$ is allowed in @lem:tplz-least, and $\int |q|^2 a \, dm = 1$. The quotient $D_{n+1}/D_n$ is at least $G(a) = 1$, so it is 1. And $D_1 = a_0 = \frac43$.
:::

For a real function $b$ we have $b_{-k} = \overline{b_k}$. Then $a > 0$, and the limit is $\exp \sum_{k \ge 1} k |b_k|^2 \ge 1$. The quotients $D_{n+1}/D_n$ are at least $G$ by @lem:tplz-least and @thm:tplz-first-szego. So the numbers $D_n / G^n$ never decrease, and they tend to the limit, as in @fig:tplz-ratios.

## An exact formula

Alexei Borodin and Andrei Okounkov found an identity in which the limit theorem is visible for finite $n$ [@borodinokounkov2000]. Jeffrey Geronimo and Kenneth Case had a formula of this kind before them [@geronimocase1979].

::: theorem thm:tplz-borodin-okounkov (Borodin and Okounkov) {lean="none: the library has no Toeplitz determinants of a symbol, and the book states the theorem without a proof"}
Let $a = e^b$ be as in @thm:tplz-strong-szego, with $E = \exp \sum_{k \ge 1} k \, b_k b_{-k}$. Let $c = \frac{a_-}{a_+}$ and $d = \frac{a_+}{a_-}$, and let $Q_n = I - \Pi_n$. Then for each $n \ge 1$
$$ D_n(a) = G^n \, E \, \det \big( I - Q_n H(c) H(\tilde d) Q_n \big) . $$ {#eq:tplz-borodin-okounkov}
:::

We do not prove it, but we can see where it comes from. The inverse of $A$ is $e^{Y} e^{-X} \cdot e^{-Y} e^{X} = T(c) \, T(d)$. By @prop:tplz-product and $cd = 1$ this is $I - H(c) H(\tilde d)$. For an invertible matrix $A$ the corner of $A$ and the opposite corner of $A^{-1}$ are connected by the identity $\det \Pi_n A \Pi_n = \det A \cdot \det Q_n A^{-1} Q_n$. If we apply it to our operator $A$, the left side is $D_n / G^n$, and $\det A = E$.

The formula also gives the size of the error. The operator $Q_n H(c) H(\tilde d) Q_n$ contains only the coefficients $c_k$ and $d_{-k}$ with $k > n$. For the symbol $e^{z + 1/z}$ they decrease like $\frac{1}{k!}$. This explains the last row of the table in @ex:tplz-exponential-symbol. The largest term of the trace of $H(c) H(\tilde d)$ on this part is $c_{n+1} d_{-(n+1)}$, so $e - D_n$ is about $\frac{e}{((n+1)!)^2}$. For $n = 5$ this is $5.2 \cdot 10^{-6}$, and the table has $4.1 \cdot 10^{-6}$.

::: check chk:tplz-strong-szego
1. What does the theorem say for $a = e^{xz + y/z}$ with $x, y \in \mathbb{C}$? For which $x, y$ is the limit 1?
2. Which of the matrices of $T(a_+)$ and $T(a_-)$ is lower triangular? Compute the product of the two corners of size 2 in both orders for $a_+ = 1 - \frac z2$ and $a_- = 1 - \frac{1}{2z}$. Is one of the products equal to $\frac12 T_2(a)$ for the opening symbol?
3. Does the theorem apply to $a = |1 - z|^2$?
:::
