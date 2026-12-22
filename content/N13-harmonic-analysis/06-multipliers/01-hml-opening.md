---
title: "Which symbols?"
---

For a bounded measurable $m$ on $\mathbb{R}^n$ and $f \in L^2(\mathbb{R}^n)$ the function $T_m f \in L^2(\mathbb{R}^n)$ is given by $\widehat{T_m f} = m \hat f$ (@def:fpde-multiplier). On $L^2$ the norm of $T_m$ is $\lVert m \rVert_\infty$ (@exr:fpde-multiplier-norm). We ask for a bound $\lVert T_m f \rVert_p \le C \lVert f \rVert_p$ for the functions $f \in L^2 \cap L^p$.

For the symbol $-i \operatorname{sgn} \xi$ of the Hilbert transform such a bound holds for $1 < p < \infty$ (@thm:hht-riesz). The symbol $e^{i\xi^2}$ behaves in another way, and one family of functions shows it.

::: example ex:hml-chirp (A chirp and a Gaussian)
Let $m(\xi) = e^{i\xi^2}$ on $\mathbb{R}$, and $f(x) = e^{-\pi a x^2}$ with $a > 0$. Then $\hat f(\xi) = a^{-1/2} e^{-\pi \xi^2 / a}$ by @thm:ftr-gaussian. With $c = a / \pi$ we get
$$ m(\xi) \hat f(\xi) = a^{-1/2} e^{-\pi z \xi^2} , \qquad z = \frac1a - \frac i\pi = \frac{1 - ic}{a} . $$
The transform of a Gaussian holds for complex $z$ with positive real part too, since both sides are analytic in $z$. Hence
$$ T_m f(x) = (1 - ic)^{-1/2} e^{-\pi a x^2 / (1 - ic)} , \qquad |T_m f(x)| = (1 + c^2)^{-1/4} \, e^{-\pi a x^2 / (1 + c^2)} . $$ {#eq:hml-chirp-image}
So the image is lower by the factor $(1 + c^2)^{-1/4}$ and wider by the factor $(1 + c^2)^{1/2}$. Since $\int e^{-p \pi b x^2} dx = (pb)^{-1/2}$, the norms have the ratio
$$ \frac{\lVert T_m f \rVert_p}{\lVert f \rVert_p} = (1 + c^2)^{\frac12 \left( \frac1p - \frac12 \right)} \qquad (1 \le p \le \infty) . $$ {#eq:hml-chirp}
The number $c$ grows when $f$ becomes narrower. For $p < 2$ the exponent is positive, so the ratio has no bound. For $p = 4$ the ratios are $0.917$, $0.750$ and $0.562$ for $c = 1$, $3$ and $10$ (@fig:hml-chirp).
:::

::: figure fig:hml-chirp {fig=n13-hml-chirp width=0.95}
The Gaussian $f = e^{-\pi a x^2}$ and the modulus of its image under $e^{i\xi^2}$ (dashed), for $c = a / \pi = 1$, $3$ and $10$. The norms in $L^2$ are equal. The norm of the image in $L^4$ is $0.917$, $0.750$ and $0.562$ times that of $f$.
:::

For $p > 2$ the ratio is small, but this does not help. The image $g = T_m f$ goes back to $f$ under the symbol $\overline m$, and there the ratio is large. This gives the next statement.

::: proposition prop:hml-chirp (Chirps are not multipliers) {lean="none: new; Mathlib has no multipliers on Lp"}
Let $1 \le p \le \infty$ with $p \ne 2$, and let $q \ne 0$ be a real quadratic form on $\mathbb{R}^n$. For the symbol $m = e^{iq(\xi)}$ there is no constant $C$ with $\lVert T_m f \rVert_p \le C \lVert f \rVert_p$ for all $f \in \mathcal{S}(\mathbb{R}^n)$.
:::

@exr:hml-chirp gives the proof. The solution of Schrödinger's equation at a fixed time $t \ne 0$ has such a symbol (@thm:fpde-schrodinger). So data in $L^p$ do not give a solution in $L^p$ with a bound, except for $p = 2$.

What is wrong with $e^{i\xi^2}$? It has modulus $1$ and it is smooth, but its derivative grows. On the octave $2^j \le \xi < 2^{j+1}$ it turns around the circle about $4^j / 2$ times. The sign function has only one jump. The theorems of this chapter make this difference precise. The indicator function of a disc in the plane has at most two jumps on each line, and so no theorem about the line excludes it. Section 12.7 shows that it is not a multiplier for $p \ne 2$.

::: check chk:hml-opening
1. For which $p$ is $\lVert T_m f \rVert_p \le \lVert f \rVert_p$ for all Gaussians $f$ in @ex:hml-chirp?
2. Which operator has the symbol $e^{2\pi i a \xi}$? Compute its norm on $L^p$.
3. The symbols $e^{i\xi^2}$ and $e^{i\xi^2 + i\xi}$ have the same modulus. How are the two operators related?
:::
