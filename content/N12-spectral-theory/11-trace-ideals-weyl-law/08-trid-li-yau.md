---
title: The inequality of Berezin, Li and Yau
---

Weyl's law describes $\lambda_k$ for large $k$. A bound for every $k$ comes from the Fourier transforms of the eigenfunctions. Let $U \subset \mathbb{R}^n$ be open with $|U| < \infty$, and let $\varphi_1, \varphi_2, \ldots$ be an orthonormal basis of real eigenfunctions of $-\Delta_U$ with $-\Delta_U \varphi_k = \lambda_k \varphi_k$. Extended by $0$, $\varphi_k \in H^1(\mathbb{R}^n)$ with $\lVert \nabla \varphi_k \rVert^2 = \lambda_k$. For $N \ge 1$ let $F(\xi) = \sum_{k \le N} |\hat\varphi_k(\xi)|^2$. Since $\hat\varphi_k(\xi) = \langle e_\xi, \varphi_k \rangle$ with $e_\xi(x) = e^{2\pi i x \cdot \xi}$ on $U$, Bessel's inequality (@prop:hilb-bessel) gives $0 \le F(\xi) \le \lVert e_\xi \rVert_{L^2(U)}^2 = |U|$. By Plancherel's theorem,
$$ \int F \, d\xi = N , \qquad \int 4\pi^2 |\xi|^2 F(\xi) \, d\xi = \sum_{k \le N} \lambda_k . $$ {#eq:trid-ly-moments}
How small can $\int |\xi|^2 F$ be when $0 \le F \le |U|$ and $\int F = N$? The answer puts the mass where $|\xi|^2$ is smallest, as water fills a bathtub.

::: lemma lem:trid-bathtub (The bathtub lemma)
Let $m > 0$ and $0 \le F \le m$ on $\mathbb{R}^n$ with $\int F = N$, and let $R$ be given by $m \omega_n R^n = N$. Then $\int |\xi|^2 F(\xi) \, d\xi \ge m \int_{|\xi| \le R} |\xi|^2 \, d\xi = \frac{n \omega_n m R^{n+2}}{n + 2}$.
:::

::: proof
Let $G = m \mathbf{1}_{|\xi| \le R}$, so $\int G = N$. For $|\xi| < R$, $F - G \le 0$ and $|\xi|^2 - R^2 < 0$; for $|\xi| > R$ both are at least $0$. So $(|\xi|^2 - R^2)(F - G) \ge 0$ everywhere, and integrating gives $\int |\xi|^2 (F - G) \ge R^2 \int (F - G) = 0$. The value of the integral follows from polar coordinates, with the area $n\omega_n$ of the unit sphere.
:::

::: theorem thm:trid-li-yau (The inequality of Berezin, Li and Yau)
For every open $U \subset \mathbb{R}^n$ with $|U| < \infty$ and every $N \ge 1$,
$$ \sum_{k \le N} \lambda_k \ge \frac{n}{n + 2} \, 4\pi^2 \, \omega_n^{-2/n} \, |U|^{-2/n} \, N^{1 + 2/n} . $$ {#eq:trid-li-yau}
:::

::: proof
Apply @lem:trid-bathtub to $F$ with $m = |U|$, so $\omega_n |U| R^n = N$. By @eq:trid-ly-moments, $\sum_{k \le N} \lambda_k \ge 4\pi^2 \frac{n}{n + 2} N R^2$, which is @eq:trid-li-yau.
:::

This is the **Berezin-Li-Yau inequality** [@liyau1983]; Berezin had proved an equivalent dual form in 1972 [@berezin1972] (@exr:trid-liyau1983). The constant is sharp: by Weyl's law, $\lambda_k \sim 4\pi^2 (k / (\omega_n |U|))^{2/n}$, and summing gives @eq:trid-li-yau with $\sim$ in place of $\ge$ (@fig:trid-li-yau).

::: figure fig:trid-li-yau {fig=n12-trid-li-yau width=0.95}
$\sum_{k \le N} \lambda_k$ (solid) against @eq:trid-li-yau (dashed): (a) $2N^2/\pi$ for the square of side $\pi$, (b) $2N^2$ for the unit disk.
:::

Since $\lambda_N$ is at least the mean of $\lambda_1, \ldots, \lambda_N$, @eq:trid-li-yau bounds $\lambda_N$ from below by $\frac{n}{n + 2}$ times its asymptotic value from Weyl's law. Pólya conjectured that the factor can be dropped:
$$ \lambda_k \ge 4\pi^2 \Big( \frac{k}{\omega_n |U|} \Big)^{2/n} \qquad \text{for all } k \ge 1 . $$ {#eq:trid-polya}
He proved it for domains that tile the plane [@polya1961]. It was proved for balls in 2023 [@filonovlevitinpolterovichsher2023]. In general no refereed proof is known as of December 2026. A preprint of Q. Tang and Z. Wang, dated October 9, 2026, claims it for all bounded simply connected domains in the plane [@tangwang2026]. It is not refereed at the time of writing, and this chapter does not use it. For the unit disk it reads $\lambda_k \ge 4k$ (@fig:trid-polya).

::: figure fig:trid-polya {fig=n12-trid-polya width=0.95}
(a) The eigenvalues $\lambda_k$ of the unit disk (dots) against Pólya's bound $4k$ (solid) and the bound $2k$ from @eq:trid-li-yau (dashed). (b) The ratio $\lambda_k / (4k)$ stays above $1$.
:::

::: check chk:trid-li-yau
1. Where does the proof of @thm:trid-li-yau use that $U$ has finite measure?
2. For the square of side $\pi$, compare $\lambda_1 = 2$ with the bound @eq:trid-li-yau for $N = 1$.
:::
