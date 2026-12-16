---
title: The Stone-Weierstrass theorem
---

Which continuous functions can polynomials approximate, and on which spaces? Weierstrass proved in 1885 that polynomials approximate each continuous function on $[a, b]$ uniformly. N1 gave a proof with the Bernstein polynomials. Henri Lebesgue noticed in 1898 that one function carries the whole difficulty: the absolute value $|x|$ on $[-1, 1]$. A continuous function on $[a, b]$ is close to a broken line, and a broken line is a sum of a linear function and multiples of $|x - c|$. @fig:sw-opening shows polynomials in $x^2$ that approach $|x|$. They come from the iteration for $\sqrt t$ in N1.

::: figure fig:sw-opening {fig=n3-sw-opening width=0.85}
The function $|x|$ on $[-1, 1]$ (grey) and the polynomials $p_n(x^2)$ for $n = 1$, $2$ and $3$, of degrees $2$, $4$ and $8$. Here $p_n$ are the polynomials of N1 that tend to $\sqrt t$ on $[0, 1]$. The largest errors are $0.5$, $0.2590$ and $0.1761$, at $x = \pm 1$, $x = \pm 0.539$ and $x = \pm 0.376$.
:::

Marshall Stone turned this idea into a theorem about any compact metric space $K$ in 1937. A set of continuous functions on $K$ that is closed under sums, products and scalar multiples is dense in $C(K)$ as soon as it separates points and vanishes at no point. The proof uses $|x|$ to make maxima and minima of functions, and compactness to make finitely many of them enough. The theorem covers polynomials in several variables, trigonometric polynomials on the circle and many other algebras of functions.

The last part of the chapter asks a sharper question. For a fixed degree $n$, which polynomial is closest to $f$? Chebyshev answered in 1854: the error of the best polynomial takes its largest absolute value $n + 2$ times, with alternating signs. This leads to the Chebyshev polynomials and to the exchange algorithm of Remez, which computes the best approximation. The chapter ends with a look back at the book.

## Goals

After this chapter you can:

- prove Weierstrass's theorem with the Landau kernels, and compare this proof with the Bernstein proof of N1;
- decide whether an algebra of functions separates points and vanishes at no point;
- prove that the closure of an algebra of functions is a lattice, with the polynomials that tend to $\sqrt t$;
- prove the Stone-Weierstrass theorem, in its real form and in its complex form, and apply it to polynomials in several variables and to trigonometric polynomials;
- prove that $C(K)$ is separable for a compact metric space $K$;
- characterize the best uniform approximation of a given degree by equioscillation, and compute it with the Remez algorithm.

## Prerequisites

From N1 you need the Bernstein polynomials and Weierstrass's theorem (@def:bernstein-polynomial, @thm:weierstrass-approximation), the iteration for $\sqrt t$ with its error bound (@eq:fs-sqrt-iteration, @exr:fs-sqrt-bound), Bernoulli's inequality (@ex:mvt-bernoulli) and the intermediate value theorem (@thm:intermediate-value). From this book you need compact metric spaces and their consequences (@thm:mcont-extreme-value, @thm:mcont-heine-cantor, @prop:cpt-separable, @prop:cpt-product-two). You also need the Banach space $C(K)$ (@thm:nsp-ck-banach), Dini's theorem (@prop:fs-dini, @prop:nsp-dini) and the compactness of closed bounded sets in finite dimensions (@cor:nsp-finite-dim). @sec:sw-complex uses complex numbers and the formula $e^{i\theta} = \cos\theta + i \sin\theta$.
