---
title: The spectrum
---

The index theorem finds all $\lambda$ for which $T(a) - \lambda$ is a Fredholm operator. To find the spectrum we must also know when $T(a) - \lambda$ is invertible. For a general operator of index 0 there can be a null vector. A lemma of Lewis Coburn excludes this for Toeplitz operators.

## One of the two null spaces is zero

::: lemma lem:gkrn-coburn (Coburn's lemma) {lean="none: rests on thm:tplz-log-integrable"}
Let $a \in L^\infty(\mathbb{T})$ and $a \ne 0$. Then $\ker T(a) = \{0\}$ or $\ker T(a)^* = \{0\}$.
:::

::: proof
Let $f \in \ker T(a)$ and $g \in \ker T(a)^* = \ker T(\overline{a})$, and suppose that $f \ne 0$ and $g \ne 0$. We show $a = 0$. The function $\varphi = a f \overline{g}$ is in $L^1(\mathbb{T})$.

From $P(af) = 0$ we know that $af$ has only coefficients with negative indices. So $\overline{af} = z u$ with $u \in H^2$, and $\overline{\varphi} = (zu) \, g$ is a product of two functions in $H^2$. By @lem:tplz-products it has the coefficient $(zu)(0) \, g(0) = 0$ with the index 0, and the coefficients with negative indices are 0. So $\varphi$ has $\varphi_n = 0$ for all $n \ge 0$.

From $P(\overline{a} g) = 0$ we get in the same way $\overline{\overline{a} g} = a \overline{g} = z v$ with $v \in H^2$. So $\varphi = f \cdot zv$ has $\varphi_n = 0$ for all $n \le 0$.

Thus all Fourier coefficients of $\varphi$ are 0, and $\varphi = 0$ almost everywhere (@thm:fser-uniqueness). By @thm:tplz-log-integrable $f$ and $g$ are different from 0 almost everywhere. So $a = 0$ almost everywhere.
:::

The result is **Coburn's lemma**. The symbol need not be continuous. The proof uses the two null vectors for two halves of the coefficients of $a f \overline g$. Because of $f$ one half is 0, and because of $g$ the other half is 0.

So a Toeplitz operator that is a Fredholm operator has only one of the two obstacles. It is injective, or its range is the whole space. Its index then gives both dimensions:
$$ \dim \ker T(a) = \max(\operatorname{ind} T(a), 0) , \qquad \operatorname{codim} \operatorname{ran} T(a) = \max(-\operatorname{ind} T(a), 0) . $$ {#eq:gkrn-both-dimensions}

## The spectrum of a continuous symbol

::: theorem thm:gkrn-spectrum (Spectrum of a Toeplitz operator) {lean="none: rests on thm:gkrn-gohberg-krein"}
Let $a \in C(\mathbb{T})$.

1. $T(a)$ is invertible if and only if $a$ has no zero on $\mathbb{T}$ and $\operatorname{wind} a = 0$.
2. The spectrum of $T(a)$ is
$$ \sigma(T(a)) = a(\mathbb{T}) \, \cup \, \{ \lambda \in \mathbb{C} \setminus a(\mathbb{T}) : \operatorname{wind}(a - \lambda) \ne 0 \} . $$ {#eq:gkrn-spectrum}
3. Let $\lambda \notin a(\mathbb{T})$ and $\kappa = \operatorname{wind}(a - \lambda)$. If $\kappa < 0$, then $\lambda$ is an eigenvalue of $T(a)$ with $|\kappa|$ independent eigenvectors, and $T(a) - \lambda$ is onto. If $\kappa > 0$, then $T(a) - \lambda$ is injective, and its range is closed with the codimension $\kappa$.
:::

::: proof
1. If $T(a)$ is invertible, then it is a Fredholm operator with the index 0. By @thm:gkrn-gohberg-krein $a$ has no zero, and $\operatorname{wind} a = 0$. Conversely, let $a$ have these properties. Then $T(a)$ is a Fredholm operator with the index 0, and by @eq:gkrn-both-dimensions it is injective and onto. A bijective bounded operator has a bounded inverse (@thm:omap-bounded-inverse).

2. This is part 1 for the symbol $a - \lambda$, because $T(a) - \lambda = T(a - \lambda)$.

3. The index of $T(a - \lambda)$ is $-\kappa$. Use @eq:gkrn-both-dimensions, and @lem:fred-closed-range for the range.
:::

The spectrum is the curve with its holes filled, except the holes with the number 0. This sharpens @thm:tplz-hartman-wintner for continuous symbols: the spectrum contains the curve and lies in its convex hull, and now we know which points between them belong to it. For a real symbol the curve is an interval that is run back and forth. No point has a winding number other than 0, and we get @cor:tplz-real-symbol for continuous symbols again. For a symbol in $H^\infty$ the numbers are never negative, and the points of the filled holes are the values $a(z)$ with $|z| < 1$ that do not lie on the curve.

::: example ex:gkrn-ellipse (An ellipse with its inside)
Let $a(z) = z + \frac{1}{4z}$. At $z = e^{i\theta}$
$$ a(e^{i\theta}) = \tfrac54 \cos\theta + \tfrac34 \, i \sin\theta . $$ {#eq:gkrn-ellipse}
The curve is an ellipse with the half-axes $\frac54$ and $\frac34$ and the foci $\pm 1$. It goes once around each inner point in the positive direction. So $\sigma(T(a))$ is the ellipse with its inside. For $\lambda$ inside, $T(a) - \lambda$ is injective with one condition. The adjoint operator has the symbol $\frac1z + \frac z4$, and $\overline{\lambda}$ is an eigenvalue of it.

The finite matrices $T_n(a)$ have 1 below the diagonal and $\frac14$ above it. With $\Delta = \operatorname{diag}(1, 2, 4, \dots, 2^{n-1})$ the matrix $\Delta^{-1} \, T_n(a) \, \Delta$ has $\frac12$ at both places. So $T_n(a)$ has the eigenvalues of the symmetric matrix with $\frac12$ next to the diagonal. These are
$$ \lambda_j = \cos \frac{j\pi}{n+1} , \qquad j = 1, \dots, n , $$ {#eq:gkrn-ellipse-eigenvalues}
and the symmetric matrix has the eigenvectors $\big( \sin \frac{jl\pi}{n+1} \big)_{l = 1}^n$. All eigenvalues of all finite matrices are on the segment from $-1$ to $1$ between the foci. The spectrum of $T(a)$ is a region with an area (@fig:gkrn-spectrum, left).
:::

::: figure fig:gkrn-spectrum {fig=n24-gkrn-spectrum width=0.95}
The spectrum of $T(a)$ is the curve with the shaded regions. The dots are the 40 eigenvalues of $T_{40}(a)$. Left: $a(z) = z + \frac{1}{4z}$. Right: $a(z) = z^2 + \frac{1}{2z}$. The numbers are the winding numbers of $a - \lambda$.
:::

## Where are the other points?

The matrices $T_n(a)$ are the corners of $T(a)$, and $T_n(a) P_n f \to T(a) f$ for each $f$, where $P_n$ keeps the first $n$ coefficients of $f$ and replaces the others by 0. In spite of this, their eigenvalues do not come near most points of the spectrum. In @ex:gkrn-ellipse the number $\lambda = \frac i2$ is in the spectrum of $T(a)$, and the matrices $T_n(a) - \lambda$ are all invertible. Something must go wrong as $n$ grows, and it is the size of the inverse matrices.

| $\lVert (T_n(a) - \lambda)^{-1} \rVert$ | $n = 10$ | $n = 20$ | $n = 40$ |
| --- | --- | --- | --- |
| $\lambda = \frac i2$, inside the ellipse | 21.37 | 183.8 | 12749 |
| $\lambda = i$, outside | 2.703 | 3.366 | 3.764 |
| $\lambda = \frac32 i$, outside | 1.206 | 1.289 | 1.320 |

The table was made with the function `InverseNorm` of `examples/N24/index`. Inside the ellipse the norm grows by the factor 69.4 from $n = 20$ to $n = 40$. The reason is a null vector. The zeros of $a - \frac i2$ are $\frac{1 \pm \sqrt5}{4} i$, with the absolute values 0.809 and 0.309. The adjoint operator has a null vector in $H^2$ whose coefficients decrease like $0.809^j$. Its first $n$ coefficients form a vector $x$ with $\lVert (T_n(a) - \lambda)^* x \rVert$ of the order $0.809^n$. So the norm of the inverse matrix grows at least like $1.236^n$, and $1.236^{20} = 69.3$.

::: pitfall pit:gkrn-finite-spectrum (Eigenvalues of corners)
To compute the spectrum of an operator, it is not enough to compute the eigenvalues of large corners of its matrix. For self-adjoint Toeplitz operators this works (@sec:tplz-eigenvalues), but for the symbol $z + \frac{1}{4z}$ it finds a segment in place of a region. The numbers $\lambda$ with a large $\lVert (T_n(a) - \lambda)^{-1} \rVert$ show the region. They form the *pseudospectrum* of the matrix.
:::

For symbols with index 0 the situation is good. If $a$ is continuous and $T(a)$ is invertible, then the matrices $T_n(a)$ are invertible for large $n$, and the norms of the inverses stay bounded (@exr:gkrn-finite-section). This is the finite section method of @sec:whop-finite-section for Toeplitz operators.

::: check chk:gkrn-spectrum
1. Find the spectrum of $T(z + z^{-1})$ and of $T(2z)$.
2. The curve of a symbol is a figure eight. One loop is run in the positive direction and the other one in the negative direction. What is the spectrum of $T(a)$, and where are its eigenvalues?
3. Let $a \in C(\mathbb{T})$, and let $T(a)$ have two independent null vectors. What can you say about the range of $T(a)$, if $a$ has no zero on $\mathbb{T}$?
:::
