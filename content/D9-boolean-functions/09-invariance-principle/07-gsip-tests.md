---
title: Tests that are not smooth
---

@thm:gsip-invariance needs a test function with a Lipschitz third derivative. The tests we care about are rougher. The absolute value $\lvert s \rvert$ gives the mean distance from $0$, and the indicator of $(-\infty, u]$ gives the distribution function. This section smooths such tests by a Gaussian kernel or by a smooth step and pays for the smoothing.

Throughout, $F = \sum_{\lvert S \rvert \le k} c_S \, x^S$ is a multilinear polynomial, and $X$ and $Y$ are random vectors whose independent coordinates satisfy @eq:gsip-moments. We write $\delta = 9^k \sum_{t = 1}^n \operatorname{Inf}_t[F]^2$, so that @eq:gsip-invariance reads $\lvert \mathbb{E}[\psi(F(X))] - \mathbb{E}[\psi(F(Y))] \rvert \le M \delta/12$. By @eq:gsip-sum-squares, $\delta \le 9^k k \tau \operatorname{Var}(F(X))$ when all influences are at most $\tau$.

## Lipschitz tests

Let $\psi$ be Lipschitz with the constant $L$, and let $\eta > 0$. With a standard normal $Z$ put
$$ \psi_\eta(s) = \mathbb{E}[\psi(s + \eta Z)] = \int_{\mathbb{R}} \psi(v) \, \frac{1}{\eta} \Phi'\Big( \frac{v - s}{\eta} \Big) \, dv . $$
It adds an independent Gaussian variable to the argument. Since $\lvert \psi(s + \eta Z) - \psi(s) \rvert \le L \eta \lvert Z \rvert$ and $\mathbb{E} \lvert Z \rvert = \sqrt{2/\pi}$,
$$ \lvert \psi_\eta(s) - \psi(s) \rvert \le \sqrt{2/\pi} \, L \eta \qquad \text{for all } s . $$ {#eq:gsip-smooth-close}

The derivatives of $\psi_\eta$ fall on the kernel. Put $z = (v - s)/\eta$. By @eq:gsip-rodrigues, $\frac{d^j}{ds^j} \Phi'((v - s)/\eta) = \eta^{-j} H_j(z) \, \Phi'(z)$, where $H_j$ is the polynomial of @def:gsip-hermite before normalization. We may differentiate under the integral sign (@thm:mct-parameter-derivative). Indeed $\lvert \psi(v) \rvert \le \lvert \psi(0) \rvert + L \lvert v \rvert$, and for $s$ in a bounded interval the derivatives of the kernel are bounded by a polynomial times $e^{-v^2/(4 \eta^2)}$, which is integrable. So
$$ \psi_\eta'''(s) = \frac{1}{\eta^3} \, \mathbb{E}\big[ \psi(s + \eta Z) \, H_3(Z) \big] , \qquad H_3(z) = z^3 - 3z . $$
For two points $v$ and $w$ this gives $\lvert \psi_\eta'''(v) - \psi_\eta'''(w) \rvert \le \eta^{-3} L \lvert v - w \rvert \, \mathbb{E} \lvert H_3(Z) \rvert$. The mean is $c_4 = \mathbb{E} \lvert Z^3 - 3Z \rvert = 8 \, \Phi'(\sqrt{3}) + 2 \, \Phi'(0) = 1.5100$, since $(1 - z^2) \Phi'(z)$ is an antiderivative of $(z^3 - 3z) \Phi'(z)$ and $z^3 - 3z$ changes sign at $\sqrt{3}$. So $\psi_\eta'''$ is Lipschitz with the constant $c_4 L/\eta^3$, and no derivative of $\psi$ itself is needed.

::: corollary cor:gsip-lipschitz (Lipschitz tests and distribution functions in degree 1) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
Let $F$, $X$, $Y$ and $\delta$ be as above.

1. If $\psi : \mathbb{R} \to \mathbb{R}$ is Lipschitz with the constant $L$, then
$$ \big\lvert \mathbb{E}[\psi(F(X))] - \mathbb{E}[\psi(F(Y))] \big\rvert \le 1.49 \, L \, \delta^{1/4} . $$
2. Let $F = \sum_{i = 1}^n a_i x_i$ with $\sum_i a_i^2 = 1$, and let $Y = G$ be standard Gaussian. Then for all $u \in \mathbb{R}$,
$$ \big\lvert \Pr[F(X) \le u] - \Phi(u) \big\rvert \le 2.88 \Big( \sum_{i = 1}^n a_i^4 \Big)^{1/5} . $$
:::

::: proof
Part 1. Both means are finite, since $\lvert \psi(s) \rvert \le \lvert \psi(0) \rvert + L \lvert s \rvert$ and $F(X)$ and $F(Y)$ have finite second moments. The function $\psi_\eta$ has derivatives of all orders, and $\psi_\eta'''$ is Lipschitz with the constant $c_4 L/\eta^3$. So @thm:gsip-invariance applies to $\psi_\eta$. Together with @eq:gsip-smooth-close on both sides,
$$ \big\lvert \mathbb{E}[\psi(F(X))] - \mathbb{E}[\psi(F(Y))] \big\rvert \le 2 \sqrt{2/\pi} \, L \eta + \frac{c_4 L \delta}{12 \, \eta^3} . $$
If $\delta = 0$, let $\eta \to 0$. Otherwise use the least value $\frac{4}{3} a^{3/4} (3b)^{1/4}$ of $a \eta + b \eta^{-3}$ from the proof of @prop:gsip-sums. With $a = 2 \sqrt{2/\pi}$ and $b = c_4 \delta/12$ it is $1.4839 \, \delta^{1/4}$ times $L$, at $\eta = 0.697 \, \delta^{1/4}$.

Part 2. Here we need a step with a Lipschitz third derivative. Let $r(v) = 1 - 35 v^4 + 84 v^5 - 70 v^6 + 20 v^7$ for $0 \le v \le 1$, with $r = 1$ on $(-\infty, 0)$ and $r = 0$ on $(1, \infty)$. Then $r(0) = 1$, $r(1) = 0$ and $r'(v) = -140 \, v^3 (1 - v)^3$. So $r$ decreases, and $r'$, $r''$ and $r'''$ vanish at $0$ and $1$. Hence $r$ has three continuous derivatives on $\mathbb{R}$. On $[0, 1]$, $r''''(v) = -140 \, (6 - 72 v + 180 v^2 - 120 v^3)$, and its largest absolute value is $840$, at the ends. The cubic in the bracket has its critical points at $v = (1 \pm 1/\sqrt{5})/2$, where its absolute value is below $2.7$. So $r'''$ is Lipschitz with the constant $840$.

Let $\eta > 0$ and $\psi(s) = r((s - u)/\eta)$. Then $\mathbf{1}\{s \le u\} \le \psi(s) \le \mathbf{1}\{s \le u + \eta\}$, and $\psi'''$ is Lipschitz with $M = 840/\eta^4$. For $k = 1$, $\operatorname{Inf}_t[F] = a_t^2$ and $\delta = 9 \sum_t a_t^4$. By part 2 of @prop:lind-gaussian-linear, $F(G)$ is standard normal. So @thm:gsip-invariance and $\Phi' \le 1/\sqrt{2 \pi}$ give
$$ \Pr[F(X) \le u] \le \mathbb{E}[\psi(F(G))] + \frac{840 \cdot 9}{12 \, \eta^4} \sum_t a_t^4 \le \Phi(u) + \frac{\eta}{\sqrt{2 \pi}} + \frac{630}{\eta^4} \sum_t a_t^4 . $$
The step $r((s - u + \eta)/\eta)$ gives the same bound for $\Phi(u) - \Pr[F(X) \le u]$. For $a, b > 0$ the least value of $a \eta + b \eta^{-4}$ is $\frac{5}{4} a^{4/5} (4b)^{1/5}$, at $\eta = (4b/a)^{1/5}$. With $a = 1/\sqrt{2 \pi}$ and $b = 630 \sum_t a_t^4$ it is $2.8702 \, (\sum_t a_t^4)^{1/5}$.
:::

For signs with equal weights $a_i = 1/\sqrt{n}$, part 2 gives $2.87 \, n^{-1/5}$, against $1.99 \, n^{-1/8}$ from @prop:gsip-sums. The new bound is smaller for $n \ge 134$. For $n = 10^6$ the two bounds are $0.181$ and $0.354$. Both rates stay far from the true order $1/\sqrt{n}$.

## Distribution functions in higher degree

For $k = 1$ the proof of part 2 used one fact on the Gaussian side: $F(G)$ lies in an interval of length $\eta$ with probability at most $\eta/\sqrt{2 \pi}$. For a polynomial of higher degree we need such a bound on the probability that $F(G)$ lies near a point. Carbery and Wright proved one [@carberywright2001]. We state it in the form of [@odonnell2014, Section 11.6], which cites Theorem 8 of their paper. We do not prove it here.

**Carbery and Wright, stated.** There is a universal constant $C$ with the following property. Let $p : \mathbb{R}^n \to \mathbb{R}$ be a polynomial of degree at most $k$, where $k \ge 1$, not necessarily multilinear, and let $G$ have the law $\gamma_n$ with $\mathbb{E}[p(G)^2] = 1$. Then for all $\varepsilon > 0$,
$$ \Pr\big[ \lvert p(G) \rvert \le \varepsilon \big] \le C k \, \varepsilon^{1/k} . $$ {#eq:gsip-carbery-wright}

For $p(z) = z^k$ and $n = 1$ the probability is of the order $\varepsilon^{1/k}$, so the exponent $1/k$ cannot be improved. Take @eq:gsip-carbery-wright as given. Let $k \ge 1$ and $\operatorname{Var}(F(G)) = 1$. Then @eq:gsip-carbery-wright for $(F - u - \eta/2)/s$, with $s = \lVert F(G) - u - \eta/2 \rVert_2 \ge 1$, gives $\Pr[u < F(G) \le u + \eta] \le C k \, \eta^{1/k}$. The step $r$ then gives, as in part 2,
$$ \big\lvert \Pr[F(X) \le u] - \Pr[F(G) \le u] \big\rvert \le C k \, \eta^{1/k} + \frac{70 \, \delta}{\eta^4} , $$
and $\eta = \delta^{k/(4k + 1)}$ makes the right side $(C k + 70) \, \delta^{1/(4k + 1)}$. @exr:gsip-cdf-degree asks for the details. If all influences are at most $\tau$, then $\delta \le 9^k k \tau$, and the error is at most a constant times $k \, \tau^{1/(4k + 1)}$.

This is the bound that [@odonnell2014, Theorem 11.71] states for $X$ uniform on the cube, $F$ of degree at most $k$ with all influences at most $\tau$, and $\operatorname{Var}(F(X)) = 1$. Mossel, O'Donnell and Oleszkiewicz prove bounds of this kind for vectors whose coordinates are signs, Gaussian variables or uniform on $[-\sqrt{3}, \sqrt{3}]$, and for more general ones [@mosselodonnelloleszkiewicz2010]. The exponent $1/(4k + 1)$ is small: the passage to rough tests loses most of the strength of the smooth form. Chapter 10 needs only the smooth form, through @sec:gsip-bounded.

::: check chk:gsip-tests

1. Compute $\psi_\eta$ for $\psi(s) = s$. What is the Lipschitz constant of $\psi_\eta'''$?
2. Show that $r(\frac{1}{2}) = \frac{1}{2}$.
3. For $F = (x_1 + \dots + x_n)/\sqrt{n}$, for which $n$ is the bound of part 2 of @cor:gsip-lipschitz below $0.1$?
:::
