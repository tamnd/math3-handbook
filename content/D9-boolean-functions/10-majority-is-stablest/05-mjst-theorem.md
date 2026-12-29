---
title: Majority is stablest
---

Now we return to the cube. Let $f \colon \{-1, 1\}^n \to [0, 1]$ have small influences. We put Gaussian variables into the multilinear form of $f$, and Borell's theorem bounds the stability of the result. On the way the values can leave $[0, 1]$. A little noise and @prop:gsip-bounded control this.

::: definition def:mjst-low-degree (Low-degree influence) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \mathbb{R}$, $i \in [n]$ and $k \ge 0$. The **low-degree influence** of the coordinate $i$ at the degree $k$ is
$$ \operatorname{Inf}_i^{\le k}[f] = \sum_{S \ni i, \ \lvert S \rvert \le k} \hat{f}(S)^2 . $$
For $0 < \varepsilon < 1$ we put $k(\varepsilon) = \lfloor \ln(1/\varepsilon)/\ln 81 \rfloor$.
:::

By @prop:infl-fourier, $\operatorname{Inf}_i^{\le k}[f]$ is the influence of $i$ on the part of $f$ of degree at most $k$, and it is at most $\operatorname{Inf}_i[f]$. The degree $k(\varepsilon)$ is the one of @prop:gsip-bounded. For $\varepsilon = 10^{-6}$ it is $3$.

::: theorem thm:mjst-majority-stablest (Majority is stablest) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Let $0 \le \rho < 1$ and $0 < \varepsilon \le e^{-e}$, and put
$$ \psi(\varepsilon) = \frac{\ln \ln(1/\varepsilon)}{\ln(1/\varepsilon)} , \qquad C_\rho = 9 + \frac{3}{1 - \rho} . $$ {#eq:mjst-rate}
Let $f \colon \{-1, 1\}^n \to [0, 1]$ have the mean $\mu$ and $\operatorname{Inf}_i[f] \le \varepsilon$ for $i = 1, \dots, n$. Then
$$ \operatorname{Stab}_\rho[f] \le \Lambda_\rho(\mu, \mu) + C_\rho \, \psi(\varepsilon) . $$ {#eq:mjst-main}
:::

As $\varepsilon$ falls from $e^{-e}$ to $0$, $\psi(\varepsilon)$ falls from $1/e$ to $0$. For $\mu = \frac{1}{2}$ the main term is $\frac{1}{4} + \frac{\arcsin \rho}{2\pi}$ by part 3 of @prop:mjst-lambda, the limit of the stability of $\frac{1}{2}(1 + \mathrm{Maj}_n)$ by @thm:nstb-majority. This gives the name of the **majority is stablest theorem**.

::: proof
We prove more. Let $g \colon \{-1, 1\}^n \to [0, 1]$ be a second function, with the mean $\nu$ and all $\operatorname{Inf}_i[g] \le \varepsilon$. Let $(x, y)$ be a $\rho$-correlated pair. We show
$$ \mathbb{E}[f(x) g(y)] \le \Lambda_\rho(\mu, \nu) + C_\rho \, \psi(\varepsilon) . $$ {#eq:mjst-two}
For $g = f$ this is @eq:mjst-main. Put $L = \ln(1/\varepsilon) \ge e$, so that $\psi(\varepsilon) = \ln L/L$.

If $6 \psi(\varepsilon) > \frac{1}{2}$, then $C_\rho \psi(\varepsilon) > 12/12 = 1$, since $C_\rho \ge 12$. The left side of @eq:mjst-two is at most $1$ and $\Lambda_\rho \ge 0$, so @eq:mjst-two holds. From now on $\gamma = 6 \psi(\varepsilon) \le \frac{1}{2}$. Let $F = T_{1 - \gamma} f$ and $H = T_{1 - \gamma} g$. By @def:nstb-noise-operator their values lie in $[0, 1]$.

*Step 1: a little noise.* By @prop:nstb-stability and @prop:nstb-noise-operator,
$$ \mathbb{E}[f(x) g(y)] - \mathbb{E}[F(x) H(y)] = \sum_{S \ne \emptyset} \rho^{\lvert S \rvert} \big( 1 - (1 - \gamma)^{2 \lvert S \rvert} \big) \hat{f}(S) \hat{g}(S) . $$
For $s \ge 1$, Bernoulli's inequality gives $1 - (1 - \gamma)^{2s} \le 2 \gamma s$, and $s \rho^s \le \rho + \rho^2 + \dots + \rho^s \le \rho/(1 - \rho)$. A function $h$ with values in $[0, 1]$ has $\operatorname{Var}(h) \le \mathbb{E}[(h - \frac{1}{2})^2] \le \frac{1}{4}$. So the Cauchy-Schwarz inequality and @thm:wcub-parseval give $\sum_{S \ne \emptyset} \lvert \hat{f}(S) \hat{g}(S) \rvert \le \frac{1}{4}$, and
$$ \mathbb{E}[f(x) g(y)] \le \mathbb{E}[F(x) H(y)] + \frac{\gamma \rho}{2 (1 - \rho)} . $$ {#eq:mjst-step-noise}
This bound does not depend on $n$.

*Step 2: Gaussian space.* Let $F$ and $H$ also denote the multilinear polynomials $\sum_S \hat{F}(S) x^S$ and $\sum_S \hat{H}(S) x^S$ on $\mathbb{R}^n$, and let $(G, G')$ be a $\rho$-correlated Gaussian pair. Part 2 of @prop:gsip-noise and @eq:gsip-multilinear give $\mathbb{E}[F(G) H(G')] = \mathbb{E}[F(G) \, (T_\rho H)(G)]$. The products $G^S$ are orthonormal in $L^2(\gamma_n)$ by @thm:gsip-hermite-basis. So this mean is $\sum_S \rho^{\lvert S \rvert} \hat{F}(S) \hat{H}(S) = \mathbb{E}[F(x) H(y)]$, with no error.

*Step 3: clipping.* Let $c(s) = \min(\max(s, 0), 1)$ be the point of $[0, 1]$ nearest to $s$, and put $\tilde{F} = c \circ F$ and $\tilde{H} = c \circ H$. These are measurable functions on $\mathbb{R}^n$ with values in $[0, 1]$. Since $\operatorname{Inf}_i^{\le k}[f] \le \operatorname{Inf}_i[f] \le \varepsilon$, @prop:gsip-bounded applies to $f$ with $[a, b] = [0, 1]$, $k = k(\varepsilon)$ and our $\gamma$. It gives $\lVert F - \tilde{F} \rVert_2 \le \eta$ in $L^2(\gamma_n)$, with $\eta = \sqrt{5} \, \varepsilon^{\gamma/6}$. In the same way $\lVert H - \tilde{H} \rVert_2 \le \eta$. Now
$$ \mathbb{E}[F(G) H(G')] - \mathbb{E}[\tilde{F}(G) \tilde{H}(G')] = \mathbb{E}[(F - \tilde{F})(G) \, H(G')] + \mathbb{E}[\tilde{F}(G) \, (H - \tilde{H})(G')] . $$
Here $G'$ has the law $\gamma_n$, and $\lVert H \rVert_2^2 = \sum_S \hat{H}(S)^2 = \mathbb{E}[H(x)^2] \le 1$ by orthonormality, and $0 \le \tilde{F} \le 1$. By the Cauchy-Schwarz inequality the right side is at most $2 \eta$.

*Step 4: Borell's theorem and the means.* Let $\tilde{\mu}$ and $\tilde{\nu}$ be the means of $\tilde{F}(G)$ and $\tilde{H}(G)$. Part 1 of @cor:mjst-borell-stability gives $\mathbb{E}[\tilde{F}(G) \tilde{H}(G')] \le \Lambda_\rho(\tilde{\mu}, \tilde{\nu})$. The mean of $F(G)$ is $\hat{F}(\emptyset) = \hat{f}(\emptyset) = \mu$, so $\lvert \tilde{\mu} - \mu \rvert \le \mathbb{E} \lvert \tilde{F} - F \rvert(G) \le \eta$, and in the same way $\lvert \tilde{\nu} - \nu \rvert \le \eta$. By the Lipschitz bound of part 4 of @prop:mjst-lambda, $\Lambda_\rho(\tilde{\mu}, \tilde{\nu}) \le \Lambda_\rho(\mu, \nu) + 2 \eta$.

*Step 5: the choice of $\gamma$.* Steps 1 to 4 give
$$ \mathbb{E}[f(x) g(y)] \le \Lambda_\rho(\mu, \nu) + \frac{\gamma \rho}{2 (1 - \rho)} + 4 \sqrt{5} \, \varepsilon^{\gamma/6} . $$ {#eq:mjst-error}
For $\gamma = 6 \ln L/L$ we get $\varepsilon^{\gamma/6} = e^{-\ln L} = 1/L$, and $1/L = \psi(\varepsilon)/\ln L \le \psi(\varepsilon)$ since $L \ge e$. With $4 \sqrt{5} = 8.944 < 9$, the error is at most $(3\rho/(1 - \rho) + 9) \psi(\varepsilon) = (6 + 3/(1 - \rho)) \psi(\varepsilon) \le C_\rho \psi(\varepsilon)$.
:::

The choice of $\gamma$ balances the two errors of @eq:mjst-error: more noise makes the clipping cheaper and Step 1 dearer. As $\rho \to 1$ the constant $C_\rho$ grows like $3/(1 - \rho)$ because of Step 1, although the main term tends to $\mu$ (@exr:mjst-lambda-ends).

The pair $(x, y)$ enters only in Steps 1 and 2, which use only the Fourier coefficients. The invariance step, @prop:gsip-bounded, is applied to $f$ and to $g$ separately. So two functions need no invariance principle for pairs.

::: corollary cor:mjst-low-degree (Low-degree influences are enough) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Let $0 \le \rho < 1$ and $0 < \varepsilon \le e^{-e}$. Let $f, g \colon \{-1, 1\}^n \to [0, 1]$ have the means $\mu$ and $\nu$, with $\operatorname{Inf}_i^{\le k(\varepsilon)}[f] \le \varepsilon$ and $\operatorname{Inf}_i^{\le k(\varepsilon)}[g] \le \varepsilon$ for all $i$. Then @eq:mjst-two holds for a $\rho$-correlated pair $(x, y)$.
:::

::: proof
The proof of @eq:mjst-two uses the influences only in Step 3, through the hypothesis of @prop:gsip-bounded. That hypothesis is the bound on $\operatorname{Inf}_t[f^{\le k}]$ for $k = k(\varepsilon)$, which is $\operatorname{Inf}_t^{\le k(\varepsilon)}[f]$ by @prop:infl-fourier.
:::

The weaker hypothesis matters. The parity $\frac{1}{2}(1 + x_1 x_2 \cdots x_n)$ with $n > k(\varepsilon)$ has every $\operatorname{Inf}_i^{\le k(\varepsilon)} = 0$, but each $\operatorname{Inf}_i = \frac{1}{4}$.

::: example ex:mjst-dictator (Where the proof fails for a dictator)
Let $f = \frac{1}{2}(1 + x_1)$, with $\mu = \frac{1}{2}$. By @prop:nstb-stability, $\operatorname{Stab}_{1/2}[f] = \frac{3}{8}$, above $\Lambda_{1/2}(\frac{1}{2}, \frac{1}{2}) = \frac{1}{3}$. Steps 1, 2 and 4 hold for every function, so the proof breaks in Step 3. Here $F(G) = \frac{1}{2}(1 + (1 - \gamma) G_1)$ leaves $[0, 1]$ when $\lvert G_1 \rvert > 1/(1 - \gamma)$. For $\gamma = 0.1$ we get $\lVert F - \tilde{F} \rVert_2 = 0.154$, and a smaller $\gamma$ makes it larger. For $\varepsilon \le \frac{1}{81}$ the hypothesis of @prop:gsip-bounded fails, since $\operatorname{Inf}_1^{\le 1}[f] = \frac{1}{4}$.
:::

The error term is large. For $\varepsilon = 10^{-6}$, $\psi(\varepsilon) = 0.19006$, and the bound $C_{1/2} \psi(\varepsilon) = 2.851$ says nothing, since a stability is at most $1$. For $C_{1/2} \psi(\varepsilon) \le \frac{1}{100}$ we need $\ln(1/\varepsilon) \ge 14358$, so $\varepsilon < 10^{-6235}$. The program `examples/D9/stablest` checks these numbers.

Our proof follows the outline of O'Donnell, whose error is a constant times $\psi(\varepsilon)/(1 - \rho)$ [@odonnell2014, Section 11.7]. Mossel, O'Donnell and Oleszkiewicz first proved the theorem [@mosselodonnelloleszkiewicz2010].

## Negative correlation

For $\rho < 0$ the inequality turns round. The proof uses the reflection of @eq:mjst-reflection, as in part 2 of @cor:mjst-borell-stability.

::: corollary cor:mjst-negative (Negative correlation) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Let $-1 < \rho < 0$ and $0 < \varepsilon \le e^{-e}$, and put $C'_\rho = C_{\lvert \rho \rvert} = 9 + 3/(1 + \rho)$.

1. If $f \colon \{-1, 1\}^n \to [0, 1]$ has the mean $\mu$ and $\operatorname{Inf}_i^{\le k(\varepsilon)}[f] \le \varepsilon$ for all $i$, then $\operatorname{Stab}_\rho[f] \ge \Lambda_\rho(\mu, \mu) - C'_\rho \psi(\varepsilon)$.
2. If $f \colon \{-1, 1\}^n \to \{-1, 1\}$ has $\operatorname{Inf}_i^{\le k(\varepsilon)}[f] \le 4 \varepsilon$ for all $i$, then $\operatorname{Stab}_\rho[f] \ge \frac{2}{\pi} \arcsin \rho - 4 C'_\rho \psi(\varepsilon)$.
:::

::: proof
*Part 1.* Let $h(z) = 1 - f(-z)$, with values in $[0, 1]$ and the mean $1 - \mu$. For $S \ne \emptyset$ we have $\hat{h}(S) = -(-1)^{\lvert S \rvert} \hat{f}(S)$, so $h$ and $f$ have the same low-degree influences. Let $(x, y)$ be $\rho$-correlated. By @eq:nstb-correlated, $(x, -y)$ is $\lvert \rho \rvert$-correlated. Since $f(x) f(y) = f(x) - f(x) h(-y)$, @cor:mjst-low-degree for $\lvert \rho \rvert$ gives
$$ \operatorname{Stab}_\rho[f] \ge \mu - \Lambda_{\lvert \rho \rvert}(\mu, 1 - \mu) - C_{\lvert \rho \rvert} \psi(\varepsilon) = \Lambda_\rho(\mu, \mu) - C'_\rho \psi(\varepsilon) , $$
by @eq:mjst-reflection.

*Part 2.* Let $F = \frac{1}{2}(1 + f)$, with values in $\{0, 1\}$ and the mean $\mu = \Pr[f = 1]$. For $S \ne \emptyset$, $\hat{F}(S) = \frac{1}{2} \hat{f}(S)$, so $\operatorname{Inf}_i^{\le k(\varepsilon)}[F] \le \varepsilon$. Expand $f = 2F - 1$:
$$ \operatorname{Stab}_\rho[f] = 4 \operatorname{Stab}_\rho[F] - 4 \mu + 1 \ge q(\mu) - 4 C'_\rho \psi(\varepsilon) , \qquad q(\mu) = 4 \Lambda_\rho(\mu, \mu) - 4 \mu + 1 , $$
by part 1. It remains to show $q(\mu) \ge q(\frac{1}{2}) = \frac{2}{\pi} \arcsin \rho$, where the value at $\frac{1}{2}$ comes from part 3 of @prop:mjst-lambda. The function $q$ is continuous on $[0, 1]$ by part 4 of @prop:mjst-lambda. For $0 < \mu < 1$ let $s = \Phi^{-1}(\mu)$. By @eq:mjst-derivatives and the symmetry of $\Lambda_\rho$, with $\sigma = \sqrt{1 - \rho^2}$,
$$ q'(\mu) = 8 \, \Phi\Big( \frac{s - \rho s}{\sigma} \Big) - 4 = 8 \, \Phi\Big( s \sqrt{\frac{1 - \rho}{1 + \rho}} \Big) - 4 . $$
This is negative for $\mu < \frac{1}{2}$ and positive for $\mu > \frac{1}{2}$. So $q$ decreases on $[0, \frac{1}{2}]$ and increases on $[\frac{1}{2}, 1]$, by the mean value theorem.
:::

At the ends $q(0) = q(1) = 1$, the stability of a constant. @sec:mjst-elections and @sec:mjst-max-cut use part 2.

::: check chk:mjst-theorem

1. Let $f = \frac{1}{2}(1 + \mathrm{Maj}_3)$. Compute $\operatorname{Inf}_1^{\le 1}[f]$ and $\operatorname{Inf}_1[f]$.
2. Which steps of the proof of @eq:mjst-two use $\rho \ge 0$?
:::
