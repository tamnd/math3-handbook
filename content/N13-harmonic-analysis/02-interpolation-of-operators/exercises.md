---
title: Exercises
---

::: exercise exr:hip-diagram {level=1}
Let $g \in L^1(\mathbb{R}^n) \cap L^2(\mathbb{R}^n)$ and $Tf = f * g$. Draw the region of the type diagram that @cor:hip-young gives.
:::

::: exercise exr:hip-identity {level=1}
Find the norm of the identity from $\ell^p$ to $\ell^q$ on $\mathbb{C}^n$ for all $1 \le p, q \le \infty$.
:::

::: exercise exr:hip-three-values {level=1}
Let $f = 2 \cdot 1_{[0, 3)} + 5 \cdot 1_{[3, 4)} + 1_{[4, 6)}$ on the line. Find $d_f$, $f^*$, $\lVert f \rVert_1$ and $\lVert f \rVert_{1,\infty}$.
:::

::: exercise exr:hip-hls-exponent {level=1}
Let $n = 3$, $a = 2$ and $p = \frac65$. Find $q$ in @thm:hip-hls. Show that $\iint \frac{|f(x)| |f(y)|}{|x - y|} \, dx \, dy \le C \lVert f \rVert_{6/5}^2$.
:::

::: exercise exr:hip-log-convex {level=2}
Prove @eq:hip-log-convex from Hölder's inequality. Prove it again for $p_0 < p_1 < \infty$ from @thm:hip-three-lines.
:::

::: exercise exr:hip-schur {level=2}
Prove @prop:hip-schur.
:::

::: exercise exr:hip-hardy {level=2}
Show with @prop:hip-schur that Hardy's operator has norm at most $p'$ on $L^p(0, \infty)$, $1 < p < \infty$. Show that no smaller constant works.
:::

::: exercise exr:hip-maximal {level=2}
Repeat the proof of @thm:hip-marcinkiewicz for the maximal function with the cut at $|f| > \lambda \alpha$, $0 < \lambda < 1$. Choose the best $\lambda$, and show that $\lVert Mf \rVert_p \le p' (3^n p)^{1/p} \lVert f \rVert_p$. Compare the behaviour for $p \to 1$ and $p \to \infty$ with @ex:hip-maximal.
:::

::: exercise exr:hip-finite {level=3}
Let $1 < p < 2$, and let $\hat f$ be the transform on $\mathbb{Z}/N\mathbb{Z}$ of @eq:uncp-dft. With $\ell^p$ norms for the counting measure show that $\lVert \hat f \rVert_{p'} \le N^{-1/p} \lVert f \rVert_p$. Show that equality holds for $f \ne 0$ exactly if $f = c \, e^{2\pi i jm/N} 1_{a + H}$ with a subgroup $H$.
:::

::: exercise exr:hip-hls-ends {level=3}
1. Let $f \ge 0$ be bounded with compact support and not $0$. Show that $T_a f$ is not in $L^{n/(n-a)}$.
2. Let $f(x) = |x|^{-a} (\log \frac{1}{|x|})^{-1}$ for $|x| < \frac12$ and $f = 0$ elsewhere. Show that $f \in L^{n/a}$ and that $T_a f$ is unbounded near $0$.
:::

::: exercise exr:hip-paley {level=3}
Prove Paley's inequality: for $1 < p \le 2$ there is a constant $C$ with
$$ \int_{\mathbb{R}^n} |\hat f(\xi)|^p \, |\xi|^{n(p-2)} \, d\xi \le C \int_{\mathbb{R}^n} |f|^p \, dx . $$
:::

::: exercise exr:hip-dual {level=3}
Let $\mu$ be $\sigma$-finite and $1 < p < \infty$. Show that $\int |fg| \, d\mu \le \lVert f \rVert_{p,1} \lVert g \rVert_{p',\infty}$. Show that each linear functional $\ell$ on $L^{p,1}$ with $|\ell(f)| \le K \lVert f \rVert_{p,1}$ has the form $\ell(f) = \int fg \, d\mu$ with $\lVert g \rVert_{p',\infty} \le p K$.
:::

::: exercise exr:hip-fourier-lorentz {level=3}
Let $1 < p < 2$. Show that $\lVert \hat f \rVert_{p',p} \le C \lVert f \rVert_p$ on $\mathbb{R}^n$. For each $t > 0$ cut $f$ at the height $f^*(\frac1t)$. Why is this better than the bound of $\lVert \hat f \rVert_{p'}$?
:::

::: exercise exr:hip-lorentz-holder {level=3}
Let $\frac1p = \frac{1}{p_1} + \frac{1}{p_2} \le 1$ and $\frac1q = \frac{1}{q_1} + \frac{1}{q_2} \le 1$ with $p_1, p_2 < \infty$. Show that $\lVert fg \rVert_{p,q} \le 2^{1/p} \lVert f \rVert_{p_1,q_1} \lVert g \rVert_{p_2,q_2}$.
:::

::: exercise exr:hip-beckner {level=4 source=beckner1975}
Let $A_p(n)$ be the norm of $\mathcal{F}$ from $L^p(\mathbb{R}^n)$ to $L^{p'}(\mathbb{R}^n)$, $1 < p < 2$. Show that $A_p(m + n) = A_p(m) A_p(n)$. Which value of $A_p(1)$ does Beckner's theorem give, and why does it give $A_p(n)$ for all $n$?
:::

::: exercise exr:hip-zygmund {level=4 source=zygmund1956}
Prove a bound at the end point $1$. Let $\mu$ be $\sigma$-finite and $\nu(Y) < \infty$, and let $T$ be sublinear on $L^1(\mu) + L^r(\mu)$, of weak type $(1, 1)$ with the constant $M_0$ and of weak type $(r, r)$ with the constant $M_1$, $1 < r < \infty$. Show that
$$ \int_Y |Tf| \, d\nu \le 2 \nu(Y) + 2 M_0 \int_X |f| \log^+ |f| \, d\mu + \frac{2 M_1^r}{r - 1} \int_X |f| \, d\mu . $$
:::

::: exercise exr:hip-hilbert-compute {level=3 compute=true}
1. Prove part 3 of @prop:hip-power.
2. Compute the norm of the matrix with the entries $\frac{1}{i + j - 1}$, $1 \le i, j \le N$, on $\ell^p$ for $p = 2, 3$ and $N = 10, 100, 300$ with `Power`.
3. Show that the norms increase to $\frac{\pi}{\sin(\pi/p)}$ as $N \to \infty$.
:::

::: exercise exr:hip-lean {level=2 lean=true}
State and prove in Lean that $a^{1-\theta} b^\theta \le (1 - \theta) a + \theta b$ for real $a, b \ge 0$ and $0 \le \theta \le 1$. Where does this chapter use it?
:::

::: lean exr:hip-lean
:::

## Talk about it

- Teach a classmate why the type diagram has the coordinates $\frac1p$ and $\frac1q$.
- Discuss: which of the two theorems do you use for a linear operator, and which one for a supremum?
- Project: compute the norms of some matrices of size $3$ from $\ell^p$ to $\ell^{p'}$ on a grid of $p$. Look for bends in the plot.
