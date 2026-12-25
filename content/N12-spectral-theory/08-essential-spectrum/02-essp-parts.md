---
title: Discrete and essential spectrum
---

In this section $A$ is self-adjoint in $\mathcal{H}$ with the projection-valued measure $E$, and $\lambda$ is real.

::: definition def:essp-discrete (Discrete spectrum)
The **discrete spectrum** $\sigma_d(A)$ is the set of the isolated points of $\sigma(A)$ that are eigenvalues of finite multiplicity.
:::

::: definition def:essp-essential (Essential spectrum)
The **essential spectrum** of $A$ is $\sigma_{ess}(A) = \sigma(A) \setminus \sigma_d(A)$.
:::

So $\lambda \in \sigma_{ess}(A)$ if $\lambda$ is a limit of other points of the spectrum, or an isolated eigenvalue of infinite multiplicity. The spectral projections decide which case holds.

::: proposition prop:essp-characterization (Essential spectrum and spectral projections)
1. $\lambda \in \sigma_d(A)$ if and only if $\lambda \in \sigma(A)$ and $E((\lambda - \varepsilon, \lambda + \varepsilon))$ has finite rank for some $\varepsilon > 0$.
2. $\lambda \in \sigma_{ess}(A)$ if and only if $E((\lambda - \varepsilon, \lambda + \varepsilon))$ has infinite rank for every $\varepsilon > 0$.
3. $\sigma_{ess}(A)$ is closed, and every limit point of $\sigma_d(A)$ lies in $\sigma_{ess}(A)$.
:::

The proof is @exr:essp-characterization. It uses part 1 of @prop:spub-spectrum-support, which says that $\lambda \notin \sigma(A)$ if and only if $E((\lambda - \varepsilon, \lambda + \varepsilon)) = 0$ for some $\varepsilon > 0$, and part 2, which says that $E(\{\lambda\})$ is the projection onto $\ker(A - \lambda)$. Part 2 of the proposition shows that $\sigma_{ess}(A) = \emptyset$ when $\dim \mathcal{H} < \infty$, and that unitarily equivalent operators have the same essential spectrum.

::: example ex:essp-parts (Three spectra)
*Diagonal operators.* Let $A e_n = \lambda_n e_n$ for an orthonormal basis $(e_n)$ of $\ell^2$ and a bounded real sequence $(\lambda_n)$. Then $E(\Omega)$ is the projection onto the span of the $e_n$ with $\lambda_n \in \Omega$ (@ex:spub-diagonal). For $\lambda_n = 1/n$ every interval around $0$ contains infinitely many $\lambda_n$, and the interval $(\frac1n - \varepsilon, \frac1n + \varepsilon)$ with $\varepsilon < \frac1n - \frac{1}{n + 1}$ contains only $\lambda_n$. So $\sigma_d(A) = \{ 1/n : n \ge 1 \}$ and $\sigma_{ess}(A) = \{0\}$, although $0$ is not an eigenvalue.

*The Laplacian.* $\sigma(H_0) = [0, \infty)$ has no isolated points, so $\sigma_{ess}(H_0) = [0, \infty)$ and $\sigma_d(H_0) = \emptyset$.

*The oscillator.* $-\frac{d^2}{dx^2} + x^2$ has the simple eigenvalues $2n + 1$ and no other spectrum (@ex:sadj-oscillator). They are isolated, so $\sigma_d$ is the whole spectrum and $\sigma_{ess} = \emptyset$.
:::

@fig:essp-parts shows a spectrum with all the cases. An eigenvalue inside an interval of the spectrum is in $\sigma_{ess}$, even if it is simple.

::: figure fig:essp-parts {fig=n12-essp-parts width=0.95}
The spectrum of $A = A_1 \oplus A_2 \oplus A_3$ on the real axis. $A_1$ is diagonal with the eigenvalues $-3$, $-2$ and $-\frac1n$ for $n \ge 2$; $A_2 = M_x$ on $L^2(1, 2)$; $A_3$ is the multiple $3 I$ of the identity on $\ell^2$. Dots mark $\sigma_d(A)$, the points $-3$, $-2$ and $-\frac1n$. The thick marks show $\sigma_{ess}(A) = \{0\} \cup [1, 2] \cup \{3\}$: a limit point, an interval and an eigenvalue of infinite multiplicity.
:::

::: check chk:essp-parts
1. Find $\sigma_d$ and $\sigma_{ess}$ of $A_1$ when the eigenvalue $-2$ has multiplicity $5$.
2. Let $A$ have compact resolvent and $\dim \mathcal{H} = \infty$. Use @thm:spub-compact-resolvent to show that $\sigma_{ess}(A) = \emptyset$.
:::
