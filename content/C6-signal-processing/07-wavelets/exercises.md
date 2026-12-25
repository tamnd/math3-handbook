---
title: Exercises
---

::: exercise exr:wvlt-haar-four {level=1}
Compute the Haar transform of $(2, 6, 5, 1)$ in two steps of @eq:wvlt-haar-step, and check the energy.
:::

::: exercise exr:wvlt-rebuild {level=1}
A record of length $4$ has the last average $6$, the last difference $-2$, and the differences $(\sqrt2, 0)$ of the first step, all with the factors of @eq:wvlt-haar-step. Find the record.
:::

::: exercise exr:wvlt-count {level=1}
Let $f$ be constant on the line except for one jump, and let $\psi$ be the wavelet of a filter with $L$ taps as in @thm:wvlt-cohen. How many coefficients $\langle \psi_{j, k}, f \rangle$ with $0 \le j < 10$ can be nonzero, for $L = 2$, $4$ and $8$?
:::

::: exercise exr:wvlt-haar-step {level=2}
Prove @prop:wvlt-haar-step.
:::

::: exercise exr:wvlt-haar-error {level=2}
Let $|f(x) - f(y)| \le K|x - y|$ on $[0, 1]$, and let $P_j f$ have the mean values of $f$ on the intervals of length $2^{-j}$. Show that $\lVert f - P_j f \rVert \le \frac{K}{\sqrt{12}} \, 2^{-j}$ in $L^2([0, 1])$, with equality for $f(x) = Kx$. What is the error for the function of @ex:wvlt-jump-third?
:::

::: exercise exr:wvlt-spline {level=2}
The quadratic B-spline is $\varphi = \mathbf{1}_{[0, 1)} * \mathbf{1}_{[0, 1)} * \mathbf{1}_{[0, 1)}$. Find its refinement equation, the filter $h$ and the order of the zero of $m_0$ at $\pi$. Are the translates orthonormal?
:::

::: exercise exr:wvlt-orthogonal-hat {level=2}
Let $\varphi$ be the hat of @ex:wvlt-hat and $\hat\varphi_{\perp} = \hat\varphi/\sqrt F$. Show that $\varphi_\perp$ satisfies a refinement equation, find its function $m_0$, and check @eq:wvlt-cmf.
:::

::: exercise exr:wvlt-check-four {level=2}
Check by hand that the filter @eq:wvlt-four has the sum $\sqrt2$, that it satisfies @eq:wvlt-cmf-taps, and that $\sum_n g[n] = \sum_n n \, g[n] = 0$. Why does this give details $0$ on a ramp?
:::

::: exercise exr:wvlt-lifting {level=2}
Prove @prop:wvlt-lifting.
:::

::: exercise exr:wvlt-lifting-filters {level=2}
Write @eq:wvlt-lifting-five-three as $s[k] = \sum_n u[n] \, x[2k + n]$ and $d[k] = \sum_n v[n] \, x[2k + n]$. Show that $x[n] = \alpha n + \beta$ gives $d = 0$ and $s[k] = x[2k]$.
:::

::: exercise exr:wvlt-symmetric {level=3}
Prove @prop:wvlt-symmetric in three steps.

1. Use @eq:wvlt-cmf-taps with the first and the last nonzero tap to show that $M$ is odd.
2. Let $e[k] = h[2k]$ and $o[k] = h[2k + 1]$. Show that $|\hat e| = |\hat o|$ and deduce $|\hat e|^2 = \frac12$ at every frequency.
3. Show that $e$ has only one nonzero tap.
:::

::: exercise exr:wvlt-six-taps {level=3}
Find the filter with $6$ taps for $p = 3$ in closed form. Write $r(\omega) = \alpha + \beta e^{-i\omega} + \gamma e^{-2i\omega}$ and begin with an equation for $\alpha + \gamma$.
:::

::: exercise exr:wvlt-partition {level=3}
Let $h$ be a finite filter with $m_0(0) = 1$ and $m_0(\pi) = 0$, and let $\varphi \in L^2(\mathbb{R})$ with bounded support satisfy @eq:wvlt-refinement and $\int \varphi = 1$. Let $S(x) = \sum_k \varphi(x - k)$. Show that $S(x) = S(2x)$ for almost every $x$, and deduce from the Fourier coefficients of $S$ that $S = 1$ almost everywhere. This is @prop:wvlt-strang-fix for $p = 1$ without infinite products.
:::

::: exercise exr:wvlt-two-dimensions {level=3}
Prove @prop:wvlt-two-dimensions.
:::

::: exercise exr:wvlt-cohen {level=4 source=cohen1990}
Prove Cohen's condition, as stated after @ex:wvlt-stretched, for a finite conjugate mirror filter with the sum $\sqrt2$.

1. Let there be such a set $K$. Change the proof of @thm:wvlt-cohen: cut the finite products at $2^n K$ in place of an interval, and show that the translates of $\varphi$ are orthonormal.
2. Let the translates be orthonormal. Use that $\sum_k |\hat\varphi(\xi + k)|^2 = 1$ and that $\hat\varphi$ is continuous to find a set $K$ on which the transform has no zeros.
3. Show that no set $K$ exists for the filter of @ex:wvlt-stretched.
:::

::: exercise exr:wvlt-symmetric-pairs {level=4 source=cohendaubechiesfeauveau1992}
Let $1 \le q < p$, $y = \sin^2 \frac\omega2$, $m_0 = (1 - y)^q$ and $\tilde m_0 = (1 - y)^{p - q} B_p(y)$ with $B_p$ from @eq:wvlt-smallest.

1. Show that @eq:wvlt-two-filters holds. How many taps do the two symmetric filters have? How many vanishing moments do $\psi$ and $\tilde\psi$ have, if they exist?
2. Show that the product @eq:wvlt-product for $m_0$ is $(\operatorname{sinc} \xi)^{2q}$.
3. Let $p = 2$ and $q = 1$. Show that $B_2(y) \, B_2(4y(1 - y)) < 6.5$ on $[0, 1]$. Deduce that the product for $\tilde m_0$ is at most $C |\xi|^{-0.64}$ for $|\xi| \ge 1$, so that $\tilde\varphi \in L^2(\mathbb{R})$.
4. For this pair show that $\langle \tilde\varphi, \varphi(\cdot - k) \rangle$ is $1$ for $k = 0$ and $0$ for $k \ne 0$.
:::

::: exercise exr:wvlt-compute {level=2 compute=true}
Compute the filters of @thm:wvlt-daubechies for $p = 2, \dots, 10$ from the zeros of $B_p$. Print the largest error in the equations @eq:wvlt-cmf-taps and in $\sum_n n^m g[n] = 0$ for $m < p$. Why does the second error grow with $p$?
:::

::: exercise exr:wvlt-lean {level=1 lean=true}
State and prove in Lean 4 with Mathlib that $\big( \frac{a + b}{\sqrt2} \big)^2 + \big( \frac{a - b}{\sqrt2} \big)^2 = a^2 + b^2$ for real $a$, $b$. The lemmas `div_pow` and `Real.sq_sqrt` and the tactic `ring` are enough.
:::

::: lean exr:wvlt-lean
:::

## Talk about it

- Explain to a friend how the numbers $7$, $-2$, $-1$, $3$, $-1$, $-2$, $1$, $1$ describe the block signal, and which of them you would drop first.
- Discuss with your group: a wavelet with many vanishing moments, or a short one? Think of speech, of a photograph and of the line of a heartbeat.
- Teach the proof of @thm:wvlt-daubechies as a story about one polynomial in $y$.
- Project: transform a photograph with the pair of 5 and 3 taps, set the small details to $0$, and find the first errors that your eye can see.
