---
title: Derivatives and convergence
---

Integration by parts moves a derivative onto the test function, with a sign. For a distribution this is the definition.

::: definition def:lcvx-derivative (Derivative of a distribution)
Let $u \in \mathcal{D}'(\Omega)$, and let $\alpha$ be a multi-index. The **derivative of a distribution** $u$ of order $\alpha$ is
$$ \langle \partial^\alpha u , \varphi \rangle = (-1)^{|\alpha|} \langle u , \partial^\alpha \varphi \rangle \qquad (\varphi \in C_c^\infty(\Omega)) . $$ {#eq:lcvx-derivative}
:::

::: lean def:lcvx-derivative
:::

If $|\langle u, \varphi \rangle| \le C p_m(\varphi)$ on $\mathcal{D}_K$, then $|\langle \partial^\alpha u, \varphi \rangle| \le C p_{m + |\alpha|}(\varphi)$ there. So each distribution has derivatives of all orders, and $\partial^\alpha \partial^\beta u = \partial^{\alpha + \beta} u$. If $g \in C^k(\Omega)$ and $|\alpha| \le k$, then $\partial^\alpha u_g = u_{\partial^\alpha g}$, by integration by parts and Fubini's theorem.

On $\mathbb{R}$, $\langle \delta', \varphi \rangle = - \varphi'(0)$, and in general $\langle \partial^\alpha \delta, \varphi \rangle = (-1)^{|\alpha|} \partial^\alpha \varphi(0)$. So by @prop:lcvx-point-support a distribution supported at $0$ is a finite sum $\sum_{|\alpha| \le m} (-1)^{|\alpha|} c_\alpha \, \partial^\alpha \delta$.

## Jumps, corners and logarithms

Let $H = \mathbf{1}_{(0, \infty)}$ be the Heaviside function on $\mathbb{R}$.

::: proposition prop:lcvx-heaviside (Three derivatives on the line)
1. $H' = \delta$.
2. $\big( \frac12 |x| \big)' = \frac12 \operatorname{sign} x$ and $\big( \frac12 |x| \big)'' = \delta$.
3. $(\log |x|)' = \operatorname{pv} \frac{1}{x}$.
:::

::: proof
Part 1. $\langle H', \varphi \rangle = - \int_0^\infty \varphi'(x) \, dx = \varphi(0)$.

Part 2. Integrate by parts on each half line. The boundary terms vanish, at $0$ because of the factor $x$:
$$ - \int_0^\infty \frac{x}{2} \varphi'(x) \, dx = \int_0^\infty \frac12 \varphi(x) \, dx , \qquad - \int_{-\infty}^0 \frac{-x}{2} \varphi'(x) \, dx = - \int_{-\infty}^0 \frac12 \varphi(x) \, dx . $$
So $(\frac12 |x|)' = \frac12 \operatorname{sign} x = H - \frac12$, and part 1 gives $(\frac12 |x|)'' = H' = \delta$.

Part 3. The function $\log |x|$ is locally integrable, so by dominated convergence
$$ \langle (\log |x|)', \varphi \rangle = - \int \log |x| \, \varphi'(x) \, dx = - \lim_{\varepsilon \to 0} \int_{|x| \ge \varepsilon} \log |x| \, \varphi'(x) \, dx . $$
Integration by parts on $[\varepsilon, \infty)$ and on $(-\infty, -\varepsilon]$ gives
$$ - \int_{|x| \ge \varepsilon} \log |x| \, \varphi'(x) \, dx = \log \varepsilon \, \big( \varphi(\varepsilon) - \varphi(-\varepsilon) \big) + \int_{|x| \ge \varepsilon} \frac{\varphi(x)}{x} \, dx . $$
The first term is at most $2 \varepsilon |\log \varepsilon| \sup |\varphi'|$, which tends to $0$. The second tends to $\langle \operatorname{pv} \frac1x, \varphi \rangle$.
:::

::: lean prop:lcvx-heaviside
:::

Part 2 is @eq:lcvx-corner again. The derivative sees a jump as a delta, and a corner as a jump of the derivative (@exr:lcvx-jump).

## Multiplication by smooth functions

Let $a \in C^\infty(\Omega)$ and $u \in \mathcal{D}'(\Omega)$. The product is
$$ \langle a u , \varphi \rangle = \langle u , a \varphi \rangle . $$
It is a distribution, since $p_m(a \varphi) \le c \, p_m(\varphi)$ on $\mathcal{D}_K$ by the Leibniz rule. For $u = u_g$ it is $a g$. The Leibniz rule holds:
$$ \langle \partial_j (a u), \varphi \rangle = - \langle u, a \, \partial_j \varphi \rangle = - \langle u, \partial_j (a \varphi) - (\partial_j a) \varphi \rangle = \langle a \, \partial_j u + (\partial_j a) u , \varphi \rangle . $$
For the delta, $a \delta = a(0) \delta$. Two distributions have no product in general: $(n \mathbf{1}_{[0, 1/n]})^2$ has no limit.

## Convergence of distributions

A sequence $u_j \in \mathcal{D}'(\Omega)$ converges to $u$ if $\langle u_j, \varphi \rangle \to \langle u, \varphi \rangle$ for each test function $\varphi$. This is the **convergence of distributions**. Two facts make it easy to use.

1. If $u_j \to u$, then $\partial^\alpha u_j \to \partial^\alpha u$ for each $\alpha$, by @eq:lcvx-derivative with $\partial^\alpha \varphi$ in place of $\varphi$.
2. If $\langle u_j, \varphi \rangle$ converges for each $\varphi$, the limits define a distribution, by part 2 of @thm:lcvx-frechet-baire on each Fréchet space $\mathcal{D}_K$, with $Y = \mathbb{C}$.

So a convergent series of distributions can be differentiated term by term, with no condition of uniform convergence.

::: proposition prop:lcvx-limits (Two limits)
On $\mathbb{R}$, as $n \to \infty$:

1. $\sin(n x) \to 0$ in $\mathcal{D}'(\mathbb{R})$;
2. $n \mathbf{1}_{[0, 1/n]} \to \delta$ in $\mathcal{D}'(\mathbb{R})$.
:::

::: proof
Part 1. Integration by parts gives
$$ \Big| \int \sin(n x) \, \varphi(x) \, dx \Big| = \Big| \frac1n \int \cos(n x) \, \varphi'(x) \, dx \Big| \le \frac1n \int |\varphi'| \, dx , $$
which tends to $0$.

Part 2. Since $n \int_0^{1/n} dx = 1$,
$$ \Big| n \int_0^{1/n} \varphi(x) \, dx - \varphi(0) \Big| \le n \int_0^{1/n} |\varphi(x) - \varphi(0)| \, dx \le \sup_{0 \le x \le 1/n} |\varphi(x) - \varphi(0)| , $$
which tends to $0$ because $\varphi$ is continuous.
:::

::: lean prop:lcvx-limits
:::

@fig:lcvx-delta shows part 2 and Gaussians of shrinking width (@exr:lcvx-approx-identity). @fig:lcvx-sin shows part 1: $\sin(n x)$ converges only at the multiples of $\pi$, yet the pairings tend to $0$.

::: figure fig:lcvx-delta {fig=n7-lcvx-delta width=0.95}
Left: the functions $n \mathbf{1}_{[0, 1/n]}$ for $n = 1$, $4$ and $16$, each of area $1$. Right: the Gaussians $e^{-x^2/(2 s^2)} / (s \sqrt{2 \pi})$ for $s = 1$, $0.3$ and $0.1$.
:::

::: figure fig:lcvx-sin {fig=n7-lcvx-sin width=0.95}
Left: the product $\sin(20 x) \, \varphi(x)$ for a test function $\varphi$, with $\pm \varphi$ as dashed envelopes. Right: the pairing $\int \sin(n x) \, \varphi(x) \, dx$ for $n = 1, \dots, 30$.
:::

## The Dirac comb

The deltas at the points $2 \pi k$, $k \in \mathbb{Z}$, add up to a distribution $\sum_k \delta_{2 \pi k}$, since a test function meets only finitely many of the points. It is a limit of trigonometric polynomials:
$$ \frac{1}{2 \pi} \sum_{|k| \le N} e^{i k x} \to \sum_{k \in \mathbb{Z}} \delta_{2 \pi k} \qquad \text{in } \mathcal{D}'(\mathbb{R}) \text{ as } N \to \infty . $$ {#eq:lcvx-comb}
We state this without proof. Paired with $\varphi$, it is the Poisson summation formula $\sum_k \varphi(2 \pi k) = \frac{1}{2 \pi} \sum_k \int \varphi(x) e^{i k x} \, dx$, which N8 proves. @fig:lcvx-comb shows the partial sums. They grow at the points $2 \pi k$ and oscillate in between.

::: figure fig:lcvx-comb {fig=n7-lcvx-comb width=0.95}
The partial sums $\frac{1}{2 \pi} \sum_{|k| \le N} e^{i k x}$ for $N = 3$ and $N = 10$ on $[-8, 8]$. The peaks at $0$ and $\pm 2 \pi$ have the heights $(2 N + 1)/(2 \pi)$.
:::

::: check chk:lcvx-derivatives
1. Compute $\langle \delta'', \varphi \rangle$ and $\langle x \delta'', \varphi \rangle$. Write $x \delta''$ through $\delta'$.
2. Find the second derivative of $|x|$ on $\mathbb{R}$ as a distribution.
3. Does $\cos(n x)$ converge in $\mathcal{D}'(\mathbb{R})$? Does $n \cos(n x)$?
:::
