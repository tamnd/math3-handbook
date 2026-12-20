---
title: The complex form and trigonometric polynomials
---

Let $C(K, \mathbb{C})$ be the space of the continuous functions from $K$ to $\mathbb{C}$, with the norm $\lVert f \rVert_\infty = \max_{x \in K} |f(x)|$. A complex subalgebra of $C(K, \mathbb{C})$ is a complex linear subspace that is closed under products. Separating points and vanishing at no point mean the same as in @def:sw-separates-points. For complex algebras these two conditions are not enough.

## A complex algebra that is not dense

Let $K = \{ z \in \mathbb{C} : |z| = 1 \}$ be the unit circle, and let $A$ be the algebra of the polynomials $p(z) = \sum_{k=0}^{n} c_k z^k$ with complex coefficients, as functions on $K$. It contains $1$, and $z$ separates points. On $K$ we have $\bar z = 1/z$. We claim that $\bar z$ is not a uniform limit of polynomials in $z$.

Write $z = e^{i\theta}$. For $k \ge 0$ the function $z^k \cdot z = e^{i(k + 1)\theta} = \cos (k + 1)\theta + i \sin (k + 1)\theta$ has real and imaginary parts with the integral $0$ over $[0, 2\pi]$. So the real part of $p(z) z$ has the integral $0$ for each polynomial $p$. But $\bar z z = 1$ has the integral $2\pi$. If $\lVert \bar z - p \rVert_\infty < \varepsilon$, then the real part of $(\bar z - p(z)) z$ is at most $\varepsilon$ at each point, and
$$ 2\pi = \int_0^{2\pi} \operatorname{Re}\big( (\bar z - p(z)) z \big) \, d\theta \le 2\pi \varepsilon . $$
So $\lVert \bar z - p \rVert_\infty \ge 1$ for each polynomial $p$. The real proof of @thm:sw-stone-weierstrass fails here because $|f|$ for a complex $f$ is $\sqrt{f \bar f}$, and $\bar f$ need not lie in $A$.

## The complex theorem

::: theorem thm:sw-complex (Complex Stone-Weierstrass theorem)
Let $K$ be a compact metric space, and let $A$ be a complex subalgebra of $C(K, \mathbb{C})$ that separates points and vanishes at no point. If $\bar f \in A$ for each $f \in A$, then $A$ is dense in $C(K, \mathbb{C})$.
:::

::: proof
Let $A_{\mathbb{R}}$ be the set of the real-valued functions in $A$. It is a real subalgebra of $C(K)$. For $f \in A$ the real and imaginary parts
$$ \operatorname{Re} f = \frac{f + \bar f}{2} , \qquad \operatorname{Im} f = \frac{f - \bar f}{2i} $$
lie in $A_{\mathbb{R}}$, since $A$ is closed under conjugation. If $f(x) \ne f(y)$, then $\operatorname{Re} f$ or $\operatorname{Im} f$ takes different values at $x$ and $y$, so $A_{\mathbb{R}}$ separates points. In the same way it vanishes at no point. By @thm:sw-stone-weierstrass, $A_{\mathbb{R}}$ is dense in $C(K)$.

Let $h = u + iv \in C(K, \mathbb{C})$ with $u$ and $v$ real, and let $\varepsilon > 0$. Choose $a, b \in A_{\mathbb{R}}$ with $\lVert u - a \rVert_\infty < \varepsilon/2$ and $\lVert v - b \rVert_\infty < \varepsilon/2$. Then $a + ib \in A$, and $\lVert h - (a + ib) \rVert_\infty \le \lVert u - a \rVert_\infty + \lVert v - b \rVert_\infty < \varepsilon$.
:::

::: lean thm:sw-complex
:::

## Trigonometric polynomials

::: definition def:sw-trigonometric-polynomial (Trigonometric polynomial)
A **trigonometric polynomial** of degree at most $n$ is a function
$$ P(\theta) = \sum_{k=-n}^{n} c_k e^{ik\theta} \qquad (\theta \in \mathbb{R}) $$
with complex coefficients $c_k$. With $e^{ik\theta} = \cos k\theta + i \sin k\theta$, it is also $a_0 + \sum_{k=1}^{n} (a_k \cos k\theta + b_k \sin k\theta)$, and $P$ is real exactly when the $a_k$ and $b_k$ are real.
:::

::: lean def:sw-trigonometric-polynomial
:::

Each trigonometric polynomial has the period $2\pi$. A function $f \colon \mathbb{R} \to \mathbb{C}$ with the period $2\pi$ defines a function $F$ on the circle by $F(e^{i\theta}) = f(\theta)$. If $f$ is continuous, so is $F$. To see this, let $C$ be a closed set of $\mathbb{C}$. The set $F^{-1}(C)$ is the image of the compact set $\{ \theta \in [0, 2\pi] : f(\theta) \in C \}$ under the continuous map $\theta \mapsto e^{i\theta}$. So it is compact by @thm:mcont-compact-image, hence closed, and $F$ is continuous.

::: corollary cor:sw-trigonometric (Trigonometric polynomials are dense)
Let $f \colon \mathbb{R} \to \mathbb{C}$ be continuous with the period $2\pi$. For each $\varepsilon > 0$ there is a trigonometric polynomial $P$ with $|f(\theta) - P(\theta)| < \varepsilon$ for all $\theta \in \mathbb{R}$. If $f$ is real, $P$ can be chosen real.
:::

::: proof
On the unit circle $K$, let $A$ be the set of the functions $\sum_{k=-n}^{n} c_k z^k$. It is a complex algebra, since $z^j z^k = z^{j + k}$. It contains $1$, the function $z$ separates points, and $\overline{z^k} = z^{-k}$ on $K$, so $A$ is closed under conjugation. By @thm:sw-complex, some $Q \in A$ has $\lVert F - Q \rVert_\infty < \varepsilon$. Then $P(\theta) = Q(e^{i\theta})$ is a trigonometric polynomial with $|f(\theta) - P(\theta)| < \varepsilon$. If $f$ is real, then $\operatorname{Re} P$ is a real trigonometric polynomial, and $|f - \operatorname{Re} P| = |\operatorname{Re}(f - P)| < \varepsilon$.
:::

@fig:sw-trigonometric shows trigonometric polynomials close to the triangle wave, the function with the period $2\pi$ that equals $|\theta|$ on $[-\pi, \pi]$.

::: figure fig:sw-trigonometric {fig=n3-sw-trigonometric width=0.85}
The triangle wave, equal to $|\theta|$ on $[-\pi, \pi]$ (grey), with the trigonometric polynomials $S_1(\theta) = \frac\pi2 - \frac4\pi \cos \theta$ and $S_5(\theta) = \frac\pi2 - \frac4\pi \big( \cos \theta + \frac19 \cos 3\theta + \frac1{25} \cos 5\theta \big)$. The largest errors are $0.2976$ and $0.1052$, at the corners $\theta = 0$ and $\theta = \pm\pi$.
:::

The polynomials of @fig:sw-trigonometric come from the Fourier series of the triangle wave, which converges uniformly. For a general continuous $f$ the Fourier series may diverge at some points (@cor:baire-fourier-divergence), so its partial sums are not the polynomials of @cor:sw-trigonometric. Averages of the partial sums do converge uniformly, by a theorem of Lipót Fejér that N8 proves.

::: check chk:sw-complex
1. Write $\cos^3 \theta$ as a trigonometric polynomial of degree $3$.
2. Is the set of the trigonometric polynomials $\sum_{k=0}^{n} a_k \cos k\theta$ with real $a_k$ an algebra? On which interval does it separate points?
3. Show that a uniform limit of trigonometric polynomials has the period $2\pi$.
:::
