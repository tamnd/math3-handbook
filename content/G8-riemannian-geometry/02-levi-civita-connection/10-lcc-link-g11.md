---
title: Closed forms from curvature
---

This section looks ahead to characteristic classes. No later section of the book uses it.

## Polynomials in the curvature {#sec:lcc-g11-link link=G11}

By @prop:lcc-bianchi the form $\frac{i}{2\pi} \operatorname{tr} \Omega$ is closed for each complex bundle $E$, and its class does not depend on the connection. On the tautological bundle over $\mathbb{C}P^1$ its integral is $-1$, by @eq:lcc-tautological-integral. For each complex bundle over a closed oriented surface the integral is an integer, which G11 proves. The class is the first Chern class of $E$.

The trace is one example of a polynomial $f$ on matrices with $f(a^{-1} B a) = f(B)$. Others are $\operatorname{tr}(B^k)$ and the coefficients of $\det(1 + tB)$. Since $2$-forms commute, $f(\Omega)$ makes sense. By the identity of Bianchi it is closed:
$$ d \operatorname{tr}(\Omega^k) = k \operatorname{tr}(d\Omega \wedge \Omega^{k - 1}) = k \operatorname{tr}\big( (\Omega \wedge \omega - \omega \wedge \Omega) \wedge \Omega^{k - 1} \big) = 0 . $$
Chern and Weil found the map that takes $f$ to the class of $f(\Omega)$. G11 builds the characteristic classes of vector bundles from it. For the skew-symmetric curvature of an oriented real bundle of even rank there is one more polynomial, a square root of the determinant. It leads to the theorem of Gauss, Bonnet and Chern in even dimensions.
