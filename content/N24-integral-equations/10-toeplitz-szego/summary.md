---
title: Summary
---

- The Toeplitz matrix $T_n(a)$ has the entry $a_{j-k}$ in row $j$ and column $k$, where $a_k$ are the Fourier coefficients of the symbol $a$. Its determinant is $D_n(a)$ (@def:tplz-determinant). Positive powers of $z$ give entries below the diagonal.
- The Hardy space $H^2$ consists of the functions in $L^2(\mathbb{T})$ without negative Fourier coefficients. If $f \in H^2$ is not 0, then $\log |f|$ is integrable, and $\log |f(0)| \le \int \log |f| \, dm$ (@thm:tplz-log-integrable). For outer functions equality holds. There is an outer function with the modulus $e^u$ for each real $u \in L^1$ with $e^u \in L^2$ (@prop:tplz-outer).
- A bounded operator $A$ on $H^2$ is a Toeplitz operator exactly when $S^* A S = A$, and $\lVert T(a) \rVert = \lVert a \rVert_\infty$ (@thm:tplz-brown-halmos).
- $T(ab) = T(a) T(b) + H(a) H(\tilde b)$. The second term is 0 if $b$ has no negative coefficients or $a$ has no positive ones (@prop:tplz-product).
- The spectrum of $T(a)$ contains the essential range of $a$ and is contained in its closed convex hull (@thm:tplz-hartman-wintner). For a real symbol it is the whole interval between the essential bounds (@cor:tplz-real-symbol).
- A Hankel operator with a continuous symbol is compact. It is a Hilbert-Schmidt operator exactly when $\sum_{k \ge 1} k |a_k|^2 < \infty$ (@prop:tplz-hankel-compact). The Hilbert matrix has a symbol with a jump, and it is not compact (@ex:tplz-hilbert).
- For $a \ge 0$ the quotient $D_{n+1}/D_n$ is the least mean of $|p|^2 a$ over the polynomials $p$ of degree $n$ with leading coefficient 1 (@lem:tplz-least). It decreases to the geometric mean $G(a) = \exp \int \log a \, dm$ (@thm:tplz-first-szego).
- For a real bounded symbol the eigenvalues of $T_n(a)$ are distributed like the values of $a$ (@thm:tplz-distribution). For complex symbols this is false (@pit:tplz-complex).
- If $YX - XY$ is a trace class operator, then $\det(e^{-X} e^Y e^X e^{-Y}) = e^{\operatorname{tr}(YX - XY)}$ (@thm:tplz-exponentials).
- If $a = e^b$ with $\sum |b_k| < \infty$ and $\sum |k| |b_k|^2 < \infty$, then $D_n(a) / e^{n b_0} \to \exp \sum_{k \ge 1} k \, b_k b_{-k}$ (@thm:tplz-strong-szego). The proof writes $D_n / G^n$ as the determinant of a corner of $e^{-X} e^Y e^X e^{-Y}$, where $X$ and $Y$ are the Toeplitz operators of the two halves of $b$.
- For $|1 - z|^2$ the determinant is $n + 1$ (@prop:tplz-singular-example). For symbols with zeros and jumps $D_n / G^n$ behaves in general like $n^\delta$ with $\delta = \sum_j (\alpha_j^2 - \beta_j^2)$ (@thm:tplz-fisher-hartwig).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{T}$, $dm$ | the unit circle and its measure $\frac{d\theta}{2\pi}$ | @sec:tplz-opening |
| $a_k$ | the Fourier coefficient $\int a(z) z^{-k} \, dm$ | @sec:tplz-opening |
| $T_n(a)$, $D_n(a)$ | the matrix $(a_{j-k})$ of size $n$ and its determinant, $D_0(a) = 1$ | @sec:tplz-opening |
| $G(a)$ | the geometric mean $\exp \int \log a \, dm$ | @sec:tplz-opening |
| $H^2$, $H^\infty$ | the Hardy space of the circle and its bounded functions | @sec:tplz-hardy |
| $P$ | the orthogonal projection of $L^2(\mathbb{T})$ onto $H^2$ | @sec:tplz-hardy |
| $f_r$ | the function $f(rz)$ on the circle | @sec:tplz-hardy |
| $T(a)$ | the Toeplitz operator $f \mapsto P(af)$ on $H^2$ | @sec:tplz-toeplitz |
| $S$ | the shift $T(z)$ | @sec:tplz-toeplitz |
| $J$ | the reflection $(Jf)(z) = z^{-1} f(z^{-1})$ | @sec:tplz-toeplitz |
| $H(a)$, $\tilde a$ | the Hankel operator with the matrix $(a_{j+k+1})$, and the function $\tilde a(z) = a(z^{-1})$ | @sec:tplz-toeplitz |
| $\lambda_j^{(n)}$ | the eigenvalues of $T_n(a)$ in rising order | @sec:tplz-eigenvalues |
| $\Pi_n$, $Q_n$ | the projection onto the polynomials of degree less than $n$, and $Q_n = I - \Pi_n$ | @sec:tplz-eigenvalues, @sec:tplz-strong-szego |
| $\mathcal{W}$ | the functions with $\sum_k \lvert b_k \rvert < \infty$ and $\sum_k \lvert k \rvert \lvert b_k \rvert^2 < \infty$ | @sec:tplz-strong-szego |
| $b_\pm$, $a_\pm$, $G$ | the two halves of $b = \log a$, their exponentials, and $G = e^{b_0}$ | @sec:tplz-strong-szego |
| $\omega_{\alpha, \beta}$ | the symbol $\lvert 1 - z \rvert^{2\alpha} e^{i\beta(\theta - \pi)}$ | @sec:tplz-singular |
