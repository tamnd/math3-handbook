---
title: Exercises
---

::: exercise exr:gkrn-cubic {level=1}
Let $a(z) = z^3 - 8z$. Show that $T(a)$ is a Fredholm operator on $H^2$, and find its index from the zeros of $a$.
:::

::: exercise exr:gkrn-null-vector {level=1}
Let $a(z) = \frac1z - \frac12$.

1. Write $T(a) f = 0$ as an equation for the coefficients $f_0, f_1, \dots$, and find all null vectors in $H^2$.
2. Is $T(a)$ onto?
:::

::: exercise exr:gkrn-shift-spectrum {level=1}
1. Find the spectrum of the right shift $T(z)$. Which points of it are eigenvalues of $T(z)$, and which numbers are eigenvalues of the adjoint operator?
2. For which $\lambda$ is $T(z) - \lambda$ a Fredholm operator, and what is its index?
:::

::: exercise exr:gkrn-real-symbol {level=1}
Let $a \in C(\mathbb{T})$ be real. Show that $T(a)$ is a Fredholm operator exactly when it is invertible, and that this happens exactly when $a$ has no zero.
:::

::: exercise exr:gkrn-two-inverses {level=2}
Let $A$, $B_1$ and $B_2$ be bounded operators on a Banach space such that $I - B_1 A$ and $I - A B_2$ are compact.

1. Show that $B_1 - B_2$ is compact.
2. Show that $I - A B_1$ and $I - B_2 A$ are compact too.
3. Let $B_1 A = I$ and $A B_2 = I$. What do you get from the proof of part 1?
:::

::: exercise exr:gkrn-polynomial {level=2}
Let $p \ne 0$ be a polynomial without a zero on $\mathbb{T}$. Let $w_1, \dots, w_m$ be its zeros in the open unit disc, each one written as often as its multiplicity says.

1. Show that the index of $T(p)$ is $-m$ without the theorem of Gohberg and Krein. Factor $p$ and use the index of a product.
2. Which $g \in H^2$ are in the range of $T(p)$?
:::

::: exercise exr:gkrn-winding {level=2}
Let $a(z) = z + 2z^{-1}$.

1. Find the winding number of the curve $a(e^{it}) = e^{it} + 2e^{-it}$ around 0 without a drawing.
2. Find the index of $T(a)$ and all null vectors.
3. How does the answer change for $a(z) = 2z + z^{-1}$?
:::

::: exercise exr:gkrn-compact-change {level=2}
Let $a \in C(\mathbb{T})$.

1. Find a compact operator $K$ such that $T(1) + K$ has the index 0 but is not invertible.
2. Let $T(a)$ be invertible. Find an operator $K$ of rank 1 such that $T(a) + K$ is not invertible.
3. So Coburn's lemma is false for $T(a) + K$. Which step of its proof fails?
:::

::: exercise exr:gkrn-essential {level=2}
Let $a \in C(\mathbb{T})$, and let $K$ be a compact operator on $H^2$.

1. Find the essential spectrum of $T(a) + K$.
2. Which points of the spectrum of $T(a)$ can we remove from the spectrum by adding a compact operator? Compare the case of a point with $\operatorname{wind}(a - \lambda) = 1$.
:::

::: exercise exr:gkrn-direct-sum {level=2}
Let $A_1 \in B(H_1)$ and $A_2 \in B(H_2)$, and let $A(x_1, x_2) = (A_1 x_1, A_2 x_2)$ on $H_1 \oplus H_2$. Show that $A$ is a Fredholm operator exactly when $A_1$ and $A_2$ are, and that the indices add.
:::

::: exercise exr:gkrn-trace-shift {level=2}
Let $A = T(z)$ and $B = T(z^{-1})$, and let $E_{jk}$ be the operator with the only matrix entry 1 in row $j$ and column $k$.

1. Compute the two traces in @eq:gkrn-trace-formula and their difference.
2. Compute the same numbers for $B + E_{01}$ in place of $B$.
3. Let $F$ have finite rank. How do the two traces change if $B + F$ takes the place of $B$?
:::

::: exercise exr:gkrn-rational {level=2}
Let $\sigma$ be a rational function without zeros and poles on $\mathbb{R}$, and let $\sigma(\infty)$ be finite and different from 0.

1. Show that the index of $W_\sigma$ on $L^2(0, \infty)$ is the number of poles of $\sigma$ in the upper half-plane minus the number of zeros there, with multiplicities.
2. Find the index for $\sigma(\omega) = \frac{(\omega - 2i)(\omega - 3i)}{(\omega + i)^2}$ and for $\sigma(\omega) = \frac{\omega^2 + 4}{\omega^2 + 1}$.
:::

::: exercise exr:gkrn-scalar-plus-compact {level=3}
1. Let $a \in L^\infty(\mathbb{T})$, and let $T(a) = \lambda I + K$ with $\lambda \in \mathbb{C}$ and a compact operator $K$. Show that $a = \lambda$ almost everywhere and $K = 0$.
2. Let $a \in C(\mathbb{T})$ not be constant. Show that the spectrum of $T(a) + K$ is an uncountable set for each compact operator $K$. Compare with the spectrum of a compact operator.
:::

::: exercise exr:gkrn-only-b {level=3}
Let $\Gamma = \mathbb{T}$, $a = 0$ and $b(t) = t$, so that $(A\varphi)(t) = t \, (S\varphi)(t)$ on $L^2(\mathbb{T})$.

1. Find the index of $A$ from Noether's theorem. Find the inverse of $A$.
2. Let $A' \varphi = S(t\varphi)$. Compute $A - A'$ on the powers $t^k$, $k \in \mathbb{Z}$. What is the rank of $A - A'$?
:::

::: exercise exr:gkrn-touching {level=3}
Let $\Gamma = \mathbb{T}$, let $a, b \in C(\mathbb{T})$, and let $a(\tau)^2 = b(\tau)^2$ at one point $\tau \in \mathbb{T}$. This exercise shows without shifted test functions that $A = aI + bS$ is not a Fredholm operator on $L^2(\mathbb{T})$.

1. Let $g_n(z) = \big( \frac{1 + \overline{\tau} z}{2} \big)^n$ and $f_n = g_n / \lVert g_n \rVert_2$. Show that $\int_{|z - \tau| \ge \delta} |f_n|^2 \, dm \to 0$ for each $\delta > 0$, and that $f_n$ tends weakly to 0.
2. Let $a(\tau) + b(\tau) = 0$. Show that $\lVert A f_n \rVert_2 \to 0$, and that $A$ is not a Fredholm operator.
3. Treat the case $a(\tau) - b(\tau) = 0$ with $h_n = z^{-1} \, \overline{f_n}$.
:::

::: exercise exr:gkrn-triangular {level=3}
Let $a$ be a matrix symbol of size $N$ that is upper triangular, and let the diagonal entries $a_{11}, \dots, a_{NN}$ have no zeros on $\mathbb{T}$. Show without @thm:gkrn-matrix that $T(a)$ is a Fredholm operator on $H^2_N$ with
$$ \operatorname{ind} T(a) = -\sum_{j=1}^N \operatorname{wind} a_{jj} . $$
:::

::: exercise exr:gkrn-finite-section {level=4}
Let $a \in C(\mathbb{T})$ have no zero on $\mathbb{T}$, and let $\operatorname{wind} a = 0$. Let $P_n$ be the projection of $H^2$ onto the span of $1, z, \dots, z^{n-1}$, and let $Q_n = I - P_n$. The matrix $T_n(a)$ is the operator $P_n T(a) P_n$ on the range of $P_n$. This exercise shows that there are numbers $n_0$ and $M$ such that $T_n(a)$ is invertible with $\lVert T_n(a)^{-1} \rVert \le M$ for all $n \ge n_0$.

1. Let $c = \frac1a$ and $R = T(c)$. Show that $R$ is invertible, and that $T(a) = B + K$ with $B = R^{-1}$ and a compact operator $K$.
2. Show that $Q_n R Q_n = T(z)^n \, R \, T(z^{-1})^n$. Conclude that this operator is invertible on the range of $Q_n$, with an inverse of norm at most $\lVert B \rVert$.
3. Let $y$ be in the range of $P_n$. Find $w$ in the range of $Q_n$ such that $x = R(y + w)$ is in the range of $P_n$. Conclude that $P_n B P_n$ is invertible on the range of $P_n$ for *each* $n$, and that its inverse $D_n$ satisfies $\lVert D_n \rVert \le \lVert R \rVert + \lVert R \rVert^2 \lVert B \rVert$.
4. Show that $D_n P_n f \to R f$ for each $f \in H^2$, and that $\lVert (D_n P_n - R) K \rVert \to 0$.
5. Prove the claim about $T_n(a)$.
6. Show that $T_n(a)^{-1} P_n g \to T(a)^{-1} g$ for each $g \in H^2$.
:::

::: exercise exr:gkrn-counts {level=2 compute=true}
Choose a Laurent polynomial $a$ whose curve has a region with a positive winding number and a region with a negative one. One example is $a(z) = z^2 + \frac{3}{2z}$.

1. Draw the curve, or print it with the function `Picture` of `examples/N24/index`. Choose one $\lambda$ in each region that you see. For each $\lambda$ compute the winding number of $a - \lambda$ and the numbers of null vectors of $T(a) - \lambda$ and of the adjoint operator, as in @ex:gkrn-opening.
2. Check the numbers with the zeros of $a - \lambda$ in the unit disc and the power of $z$ in the denominator.
3. Does your answer change if you take twice as many columns? Explain a change with the zeros of $a - \lambda$.
4. Take a $\lambda$ on the curve. How does the number that `Nullity` returns depend on the number $n$ of columns and on the tolerance $\varepsilon$?
:::

::: exercise exr:gkrn-lean-shift {level=2 lean=true}
On the space $\ell^2(\mathbb{N})$ let $V$ be the right shift and $W$ the left shift. Prove in Lean that $W V = I$ and that $I - V W$ has rank 1. Conclude that $V$ is a Fredholm operator with the index $-1$. Use `ContinuousLinearMap.isFredholm_iff_exists_isQuasiInverse`.
:::

## Talk about it

1. The index of $T(a)$ does not change if we change $a$ a little or add a compact operator. The dimension of the null space can change. Which of the two numbers would you want to know about an equation from an application, and which one can you compute with rounded numbers?
2. Three proofs in this chapter find an index: by a path to a simple operator, by a trace, and by counting null vectors with a program. What does each of them need to know about the symbol, and what does each one give besides the index?
3. A colleague computes the eigenvalues of the matrices $T_n(a)$ for $n = 100, 200, 400$. They lie on a segment, and the segment does not change any more. The colleague says: "So the spectrum of the operator is this segment." What do you answer, and which second computation do you suggest?
