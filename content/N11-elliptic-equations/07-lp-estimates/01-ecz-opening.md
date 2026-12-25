---
title: All second derivatives from one
---

## The mean square is exact

For $u \in C_c^\infty(\mathbb{R}^n)$ two integrations by parts change $\int \partial_{ij} u \, \partial_{ij} u \, dx$ into $\int \partial_{ii} u \, \partial_{jj} u \, dx$. The sum over $i$ and $j$ gives, as in @lem:ewk-hessian,
$$ \int |D^2 u|^2 \, dx = \int (\Delta u)^2 \, dx . $$ {#eq:ecz-l2}
We ask for a constant $C$ that depends only on $n$ and $p$ with
$$ \lVert D^2 u \rVert_p \le C \, \lVert \Delta u \rVert_p \qquad \text{for all } u \in C_c^\infty(\mathbb{R}^n) . $$ {#eq:ecz-question}
Scaling does not forbid it. For $v(x) = u(\lambda x)$ both sides get the factor $\lambda^{2 - n/p}$ (@exr:ecz-scaling). So the question is not about small or large functions. It is about the shape of $u$.

## Both ends fail

@fig:ecz-opening shows the function that decides the case $p = \infty$. By @eq:esc-product-laplacian with $g = \log r$
$$ \Delta (xy \log r) = \frac{4xy}{r^2} , \qquad \partial_{12} (xy \log r) = \log r + 1 - \frac{2x^2y^2}{r^4} . $$ {#eq:ecz-log}
The first is at most $2$ in absolute value. The second goes to $-\infty$. For $p = 1$ the fundamental solution $\Phi$ does the same with integrals. Its Laplacian is a point mass, which counts as $1$, and its second derivatives have the size $|x|^{-n}$, which is not integrable at $0$.

::: proposition prop:ecz-endpoint (No inequality at the end points)
For $p = 1$ and for $p = \infty$ there is no constant $C$ with @eq:ecz-question. More exactly, both quotients $\lVert \partial_{12} u \rVert_\infty / \lVert \Delta u \rVert_\infty$ and $\lVert \partial_{12} u \rVert_1 / \lVert \Delta u \rVert_1$ are unbounded on $C_c^\infty(\mathbb{R}^n)$.
:::

::: proof
First let $n = 2$. Let $\zeta \in C_c^\infty(B_1)$ with $\zeta = 1$ on $B_{1/2}$, and let $\rho_\varepsilon$ be a mollifier that depends only on $|x|$ and is $0$ outside $B_\varepsilon$, $\varepsilon < \frac14$.

*$p = \infty$.* Let $v = \zeta \, xy \log r$. It is of class $C^1$ and smooth outside $0$, and its second derivatives are integrable. As in the proof of @prop:esc-counterexample, they are also the weak second derivatives. By @eq:ecz-log $|\Delta v| \le M$ almost everywhere. The functions $v_\varepsilon = v * \rho_\varepsilon$ are in $C_c^\infty(\mathbb{R}^2)$ with $|\Delta v_\varepsilon| = |(\Delta v) * \rho_\varepsilon| \le M$. But $\partial_{12} v_\varepsilon(0)$ is a mean of $\partial_{12} v$ over $B_\varepsilon$ with the weight $\rho_\varepsilon$, so it is at most $1 + \log \varepsilon$.

*$p = 1$.* Let $\Phi_\varepsilon = \Phi * \rho_\varepsilon$. Then $-\Delta \Phi_\varepsilon = \rho_\varepsilon$, and by the mean value property $\Phi_\varepsilon = \Phi$ outside $B_\varepsilon$. Let $v_\varepsilon = \zeta \Phi_\varepsilon$. Its Laplacian is $-\rho_\varepsilon$ on $B_{1/2}$, and outside $B_{1/2}$ it does not depend on $\varepsilon$. So $\lVert \Delta v_\varepsilon \rVert_1 \le 1 + C$. Since $\Phi = -\frac{1}{2\pi} \log r$, we have $\partial_{12} \Phi = \frac{xy}{\pi r^4}$, and
$$ \int_{B_{1/2} \setminus B_\varepsilon} |\partial_{12} \Phi| \, dx = \frac1\pi \int_0^{2\pi} |\cos\theta \sin\theta| \, d\theta \int_\varepsilon^{1/2} \frac{dr}{r} = \frac2\pi \log \frac{1}{2\varepsilon} . $$ {#eq:ecz-log-integral}
This goes to infinity as $\varepsilon \to 0$.

For $n \ge 3$ fix $\eta \in C_c^\infty(\mathbb{R}^{n-2})$, $\eta \ne 0$, and multiply $v_\varepsilon$ by $\eta(x_3, \dots, x_n)$. The Laplacian gets the additional term $v_\varepsilon \, \Delta \eta$, which is bounded in the norm of the case.
:::

The two failures are one. If $T$ is the map $\Delta u \mapsto \partial_{12} u$, then $\int (Tf) g \, dx = \int f \, (Tg) \, dx$, and a bound for $T$ in $L^1$ would be a bound in $L^\infty$. In both cases the logarithm counts scales: each ring $2^{-k-1} < r < 2^{-k}$ gives the same amount, and there are infinitely many rings.

For $1 < p < \infty$ the rings cannot conspire. But no direct estimate shows it: the function $|x|^{-n}$ is not integrable near $0$ or at infinity, so absolute values inside $\int \partial_{ij} \Phi(x - y) \, f(y) \, dy$ lose everything. The proof must use the signs of $\partial_{ij} \Phi$. Its plan has three steps.

1. *A weak bound for $p = 1$.* The set where $|D^2 u| > t$ has at most the measure $C \lVert \Delta u \rVert_1 / t$. This is what @prop:ecz-endpoint leaves possible.
2. *Interpolation.* A weak bound for $p = 1$ and the bound for $p = 2$ give all $p$ between them.
3. *Duality.* The bound for $p$ gives the bound for $p'$.

::: check chk:ecz-opening
1. Compute $\partial_{11} (xy \log r)$ and $\partial_{22} (xy \log r)$. Are they bounded?
2. Verify the first formula in @eq:ecz-log, and find the points where $|\Delta (xy \log r)| = 2$.
3. For $u \in C_c^\infty(\mathbb{R}^2)$ show $\lVert \partial_{12} u \rVert_2 \le \frac12 \lVert \Delta u \rVert_2$ from @eq:ecz-l2.
4. Does the weak bound of step 1 contradict @eq:ecz-log-integral? Look at the set where $|\partial_{12} \Phi| > t$.
:::
