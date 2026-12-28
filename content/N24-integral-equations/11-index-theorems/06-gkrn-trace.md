---
title: The index as a trace
---

The index is an integer, and the operators $I - BA$ and $I - AB$ measure how far $B$ is from an inverse of $A$. If these two errors have traces, the difference of the traces is the index. For a Toeplitz operator with a smooth symbol the traces are sums of Fourier coefficients. In this way we find the integral for the winding number a second time.

## A formula for all operators

Let $H$ be a Hilbert space. If $X$ and $Y$ are Hilbert-Schmidt operators on $H$, then the trace of $XY$ is defined, and $\operatorname{tr} XY = \operatorname{tr} YX$ (@prop:fdet-trace). The trace is linear: for a sum of such products we use one orthonormal basis and add the series.

::: theorem thm:gkrn-trace-formula (Trace formula for the index) {lean="none: the library has the trace only for operators of finite rank"}
Let $A, B \in B(H)$ be such that $I - BA$ and $I - AB$ are both products of two Hilbert-Schmidt operators. Then $A$ is a Fredholm operator, and
$$ \operatorname{ind} A = \operatorname{tr}(I - BA) - \operatorname{tr}(I - AB) . $$ {#eq:gkrn-trace-formula}
:::

::: proof
*Plan.* For one special inverse $G$ up to finite rank the two traces are the two dimensions in the index. Then we show that the difference of the traces is the same for $B$ and for $G$. This uses only $\operatorname{tr} XY = \operatorname{tr} YX$.

*Step 1. A special inverse.* Hilbert-Schmidt operators are compact, so $A$ is a Fredholm operator by @thm:gkrn-atkinson. Let $G$ be the operator of @eq:gkrn-generalized-inverse. Then $I - GA = P_1$ and $I - AG = P_2$ are projections of finite rank, with the ranks $\dim \ker A$ and $\operatorname{codim} \operatorname{ran} A$. We can choose the complement of $\ker A$ and the complement of $\operatorname{ran} A$ as orthogonal complements, and then $P_1$ and $P_2$ are orthogonal projections. In an orthonormal basis that contains a basis of its range, an orthogonal projection of finite rank has the trace equal to its rank. So
$$ \operatorname{tr}(I - GA) - \operatorname{tr}(I - AG) = \operatorname{ind} A . $$

*Step 2. The difference of the two inverses.* Let $D = B - G$. From $B = B(AG + P_2) = (BA) G + B P_2$ we get
$$ D = B P_2 - (I - BA) \, G . $$ {#eq:gkrn-difference}
By assumption $I - BA = X_1 Y_1$ with Hilbert-Schmidt operators. An operator of finite rank is a Hilbert-Schmidt operator, and so is the product of a Hilbert-Schmidt operator and a bounded operator. So $D = X_1 Y + X_2 Y_2$ with the four Hilbert-Schmidt operators $X_1$, $Y = -Y_1 G$, $X_2 = B P_2$ and $Y_2 = P_2$.

*Step 3. The difference of the traces.* We have $(I - BA) - (I - GA) = -DA$ and $(I - AB) - (I - AG) = -AD$. For one product $XY$ of Hilbert-Schmidt operators, two uses of the rule for the trace give
$$ \operatorname{tr}(XYA) = \operatorname{tr}\big( X \cdot YA \big) = \operatorname{tr}\big( YA \cdot X \big) = \operatorname{tr}\big( Y \cdot AX \big) = \operatorname{tr}\big( AX \cdot Y \big) = \operatorname{tr}(AXY) . $$ {#eq:gkrn-cycle}
So $\operatorname{tr} DA = \operatorname{tr} AD$, and the difference of the two traces is the same for $B$ and for $G$.
:::

This is the **trace formula for the index**. The left side of @eq:gkrn-trace-formula is an integer. The right side is the difference of two infinite sums, and it does not change if we choose another $B$. We can also read the formula as $\operatorname{ind} A = \operatorname{tr}(AB - BA)$, but the trace of the commutator need not be 0 here, because $AB$ and $BA$ have no traces of their own.

::: pitfall pit:gkrn-finite-trace (Matrices of finite size)
For $n \times n$ matrices $A$ and $B$ always $\operatorname{tr}(I - BA) = \operatorname{tr}(I - AB)$. So we cannot compute the index from the traces of the products of the corners $T_n(c) \, T_n(a)$ and $T_n(a) \, T_n(c)$. The two traces are equal for each $n$. Such a product differs from the identity near the first row *and* near the last row. In the limit $n \to \infty$ only the error near the first row belongs to the operators on $H^2$. We must compute the products of the infinite matrices first, and take the trace after that.
:::

## Smooth symbols

For $a \in C(\mathbb{T})$ without zeros let $c = \frac1a$. The operator $B = T(c)$ satisfies, by @prop:tplz-product,
$$ I - T(c) T(a) = H(c) H(\tilde a) , \qquad I - T(a) T(c) = H(a) H(\tilde c) . $$ {#eq:gkrn-two-errors}
The four Hankel operators are Hilbert-Schmidt operators if the coefficients of $a$ and $c$ decrease a little faster than for a general continuous function.

::: lemma lem:gkrn-half-derivative (The inverse of a symbol) {lean="none: the library does not have this space of functions on the circle"}
Let $a \in C(\mathbb{T})$ have no zero, and let $\sum_{k \in \mathbb{Z}} |k| \, |a_k|^2 < \infty$. Then $c = \frac1a$ satisfies $\sum_{k \in \mathbb{Z}} |k| \, |c_k|^2 < \infty$.
:::

::: proof
Let $f \in L^2(\mathbb{T})$. The function $z \mapsto f(e^{it} z) - f(z)$ has the coefficients $(e^{ikt} - 1) f_k$. For $k \ge 1$ we have $\frac{e^{ikt} - 1}{e^{it} - 1} = 1 + e^{it} + \dots + e^{i(k-1)t}$, and by Parseval's identity the mean of its square modulus over $t$ is $k$. For $k \le -1$ it is $|k|$ by conjugation. So
$$ \frac{1}{2\pi} \int_0^{2\pi} \frac{1}{|e^{it} - 1|^2} \int_{\mathbb{T}} |f(e^{it} z) - f(z)|^2 \, dm(z) \, dt = \sum_{k \in \mathbb{Z}} |k| \, |f_k|^2 , $$ {#eq:gkrn-half-derivative}
where both sides can be $\infty$. All terms are nonnegative, so we may exchange sum and integral.

Let $\delta = \min |a| > 0$. Then $|c(x) - c(y)| = \frac{|a(y) - a(x)|}{|a(x) a(y)|} \le \delta^{-2} |a(x) - a(y)|$. So the left side of @eq:gkrn-half-derivative for $f = c$ is at most $\delta^{-4}$ times the left side for $f = a$, and this is finite.
:::

::: corollary cor:gkrn-trace-symbol (Trace formula for a Toeplitz operator) {lean="none: rests on thm:gkrn-trace-formula"}
Let $a \in C(\mathbb{T})$ have no zero, let $\sum_{k \in \mathbb{Z}} |k| \, |a_k|^2 < \infty$, and let $c = \frac1a$. Then
$$ \operatorname{ind} T(a) = \sum_{k \ge 1} k \, c_k \, a_{-k} - \sum_{k \ge 1} k \, a_k \, c_{-k} = - \sum_{k \in \mathbb{Z}} k \, a_k \, c_{-k} . $$ {#eq:gkrn-trace-sum}
If $a$ is continuously differentiable on the circle, then this number is
$$ - \frac{1}{2\pi i} \int_{\mathbb{T}} \frac{a'(z)}{a(z)} \, dz . $$ {#eq:gkrn-trace-integral}
:::

::: proof
By @lem:gkrn-half-derivative and part 2 of @cor:tplz-product-error the operators in @eq:gkrn-two-errors are products of two Hilbert-Schmidt operators. Their traces are $\sum_{k \ge 1} k \, c_k a_{-k}$ and $\sum_{k \ge 1} k \, a_k c_{-k}$ by @eq:tplz-product-trace. Now @thm:gkrn-trace-formula with $A = T(a)$ and $B = T(c)$ gives the first equation. In the first sum replace $k$ by $-k$. This gives the second one.

Let $a$ be continuously differentiable, with $a'(z) = \frac{1}{iz} \frac{d}{d\theta} a(e^{i\theta})$ at $z = e^{i\theta}$. The function $z a'(z) = \frac1i \frac{d}{d\theta} a$ is continuous, and its coefficients are $k a_k$ (@prop:fser-derivative). So $\sum k^2 |a_k|^2 < \infty$, and the assumption on $a$ holds. With $dz = iz \, d\theta$ and Parseval's identity
$$ \frac{1}{2\pi i} \int_{\mathbb{T}} \frac{a'(z)}{a(z)} \, dz = \int_{\mathbb{T}} z a'(z) \, c(z) \, dm = \sum_{k \in \mathbb{Z}} k \, a_k \, c_{-k} . $$
:::

The integral in @eq:gkrn-trace-integral is $-\operatorname{wind} a$ by @eq:rhpr-index-integral. So for smooth symbols we have a second proof of the index theorem, without a homotopy. The first proof needs only that $a$ is continuous. The second one shows more: the integral on the right looks as if it could be any number, but it is an integer, because it is the difference of two dimensions.

::: example ex:gkrn-trace (The integral for 2z + 1)
Let $a(z) = 2z + 1$. The zero $-\frac12$ is in the disc, and on the circle
$$ c(z) = \frac{1}{2z + 1} = \frac{1}{2z} \cdot \frac{1}{1 + \frac{1}{2z}} = \sum_{k \ge 1} (-1)^{k-1} \, 2^{-k} \, z^{-k} . $$
So $c$ has only negative powers, and $T(c) T(a) = I$ exactly by @prop:tplz-product. The first trace is 0. For the second one only $k = 1$ matters: $\sum_{k \ge 1} k a_k c_{-k} = 1 \cdot 2 \cdot \frac12 = 1$. So $\operatorname{ind} T(a) = 0 - 1 = -1$. The integral agrees:
$$ - \frac{1}{2\pi i} \int_{\mathbb{T}} \frac{2}{2z + 1} \, dz = -1 $$
by the residue at $-\frac12$. The operator $I - T(a) T(c)$ is the projection onto the null space of $T(c)$ along the range of $T(a)$. This null space consists of the constants. So the projection has the rank 1 and the trace 1.
:::

For a symbol with both kinds of coefficients the two traces are not integers. Let
$$ a(z) = z \, \exp\Big( \frac{4}{5z} - \frac{9z}{10} \Big) . $$ {#eq:gkrn-trace-symbol-example}
It has the winding number 1. The program finds $\operatorname{tr}(I - T(c)T(a)) = 0.0944274$ and $\operatorname{tr}(I - T(a)T(c)) = 1.0944274$. The difference is $-1$ up to rounding errors. @fig:gkrn-trace shows the terms of the sums.

```go file=examples/N24/index/index.go region=traces
ak := toeplitz.Coefficients(a, points)
ck := toeplitz.Coefficients(func(z complex128) complex128 { return 1 / a(z) }, points)
for k := 1; k <= terms; k++ {
    left += complex(float64(k), 0) * ck(k) * ak(-k)
    right += complex(float64(k), 0) * ak(k) * ck(-k)
}
return left, right
```

::: figure fig:gkrn-trace {fig=n24-gkrn-trace width=0.8}
The terms $k \, a_k \, c_{-k}$ for the symbol @eq:gkrn-trace-symbol-example and $c = \frac1a$. No bar in the picture has an integer height, but the sum of all bars is 1, the winding number of $a$. The bars with $k \ge 1$ add up to $\operatorname{tr}(I - T(a)T(c))$, and the bars with $k \le -1$ to $-\operatorname{tr}(I - T(c)T(a))$.
:::

The same computation works for two continuously differentiable symbols $a$ and $b$. By @eq:tplz-product-trace
$$ \operatorname{tr}\big( T(a) T(b) - T(b) T(a) \big) = \sum_{k \in \mathbb{Z}} k \, b_k \, a_{-k} = \frac{1}{2\pi i} \int_{\mathbb{T}} a(z) \, b'(z) \, dz . $$ {#eq:gkrn-commutator-trace}
For $b = \frac1a$ the left side is the index of $T(a)$. William Helton and Roger Howe studied traces of commutators for more general operators [@heltonhowe1975].

::: check chk:gkrn-trace
1. Compute the two traces for $a(z) = z^3$ and $c(z) = z^{-3}$.
2. Where does the proof of @thm:gkrn-trace-formula use that the errors are products of *two* Hilbert-Schmidt operators?
3. For $a(z) = 1 - \frac z2$ find both traces without a computation.
:::
