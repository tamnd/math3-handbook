---
title: Hypercontractivity from coins
---

Chapter 6 proved that $\lVert T_\rho f \rVert_q \le \lVert f \rVert_p$ on the cube for $0 \le \rho \le \sqrt{(p - 1)/(q - 1)}$, with a bound that does not depend on the number of bits. This section carries the inequality to Gaussian space. The route through the cube goes back to Gross [@gross1975], as the notes of [@odonnell2014, Chapter 9] tell it. A standard Gaussian variable is the limit in law of $(x_1 + \dots + x_m)/\sqrt{m}$ for uniform signs $x_l$, and under this limit the operator $T_\rho$ on the $m$ signs goes over to $U_\rho$.

::: theorem thm:gsip-hypercontractive (Hypercontractivity in Gaussian space) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
Let $1 < p \le q < \infty$ and $0 \le \rho \le \sqrt{(p - 1)/(q - 1)}$. For every $f \in L^p(\gamma_n)$,
$$ \lVert U_\rho f \rVert_q \le \lVert f \rVert_p . $$ {#eq:gsip-hypercontractive}
:::

This is **Gaussian hypercontractivity**. For $p = q$ the range is $0 \le \rho \le 1$, and the claim is part 1 of @prop:gsip-noise. The bound also holds for $-1 \le \rho < 0$ when $\lvert \rho \rvert \le \sqrt{(p - 1)/(q - 1)}$, since $U_\rho f(z) = U_{\lvert \rho \rvert} f(-z)$ and $z \mapsto -z$ keeps $\gamma_n$. The range of $\rho$ is exact for $p < q$; @exr:gsip-sharp shows this with the functions $e^{a z}$.

::: proof
*Step 1: bounded continuous $f$.* Let $h = U_\rho f$. By part 4 of @prop:gsip-noise, $h$ is bounded and continuous. If $\lVert h \rVert_q = 0$ there is nothing to prove, so let $\lVert h \rVert_q > 0$. Let $q' = q/(q - 1)$, and put $g = \operatorname{sgn}(h) \lvert h \rvert^{q - 1}$. Since $q > 1$, $g$ is bounded and continuous, $\lvert g \rvert^{q'} = \lvert h \rvert^q$ and $h g = \lvert h \rvert^q$. So $\lVert g \rVert_{q'} = \lVert h \rVert_q^{q - 1}$, and by part 2 of @prop:gsip-noise, for a $\rho$-correlated pair $(G, G')$, $\lVert h \rVert_q^q = \mathbb{E}[h(G) g(G)] = \mathbb{E}[g(G) f(G')]$. Now we go to the cube. Let $m \ge 1$, and index $N = n m$ bits as $x_{i, l}$ with $i \in [n]$ and $l \in [m]$. Define $S : \{-1, 1\}^N \to \mathbb{R}^n$ by $S_i(x) = m^{-1/2} \sum_{l = 1}^m x_{i, l}$, and put $f_m = f \circ S$ and $g_m = g \circ S$. Let $(x, y)$ be a $\rho$-correlated pair on $\{-1, 1\}^N$. Take $r = p - 1$ and $s = q' - 1 = 1/(q - 1)$. Then $r s = (p - 1)/(q - 1) \ge \rho^2$, and part 2 of @thm:hypc-main gives
$$ \mathbb{E}[g_m(x) f_m(y)] \le \lVert g_m \rVert_{q'} \, \lVert f_m \rVert_p . $$ {#eq:gsip-hc-cube}
Let $m \to \infty$. The vectors $V_l = (x_{1, l}, \dots, x_{n, l}, y_{1, l}, \dots, y_{n, l})$ for $l = 1, \dots, m$ are independent with the same law in $\mathbb{R}^{2n}$, by @def:nstb-correlated. They have the mean $0$, and $\mathbb{E}[x_{i, l} x_{j, l}] = \mathbb{E}[y_{i, l} y_{j, l}] = \delta_{i j}$ and $\mathbb{E}[x_{i, l} y_{j, l}] = \rho \, \delta_{i j}$. This is the covariance matrix of @def:gsip-correlated. The vector $(S(x), S(y))$ is $m^{-1/2} \sum_l V_l$, so the central limit theorem in $\mathbb{R}^{2n}$ (@thm:lind-multivariate) gives $(S(x), S(y)) \Rightarrow (G, G')$. The functions $(u, v) \mapsto g(u) f(v)$, $\lvert g(u) \rvert^{q'}$ and $\lvert f(v) \rvert^p$ are bounded and continuous on $\mathbb{R}^{2n}$. By @def:wconv-weak,
$$ \mathbb{E}[g_m(x) f_m(y)] \to \mathbb{E}[g(G) f(G')] , \quad \lVert g_m \rVert_{q'} \to \lVert g \rVert_{q'} , \quad \lVert f_m \rVert_p \to \lVert f \rVert_p . $$
So @eq:gsip-hc-cube gives $\lVert h \rVert_q^q \le \lVert g \rVert_{q'} \lVert f \rVert_p = \lVert h \rVert_q^{q - 1} \lVert f \rVert_p$. Divide by $\lVert h \rVert_q^{q - 1}$.

*Step 2: all $f \in L^p(\gamma_n)$.* By @lem:gsip-dense there are bounded continuous $f_k$ with $\lVert f_k - f \rVert_p \to 0$. By part 1 of @prop:gsip-noise and linearity, $\lVert U_\rho f_k - U_\rho f \rVert_p \le \lVert f_k - f \rVert_p \to 0$. By @thm:lsp-riesz-fischer a subsequence of $(U_\rho f_k)$ converges to $U_\rho f$ almost everywhere. Fatou's lemma (@thm:mct-fatou) along it and Step 1 give
$$ \mathbb{E}\big[ \lvert U_\rho f(G) \rvert^q \big] \le \liminf_k \mathbb{E}\big[ \lvert U_\rho f_k(G) \rvert^q \big] \le \liminf_k \lVert f_k \rVert_p^q = \lVert f \rVert_p^q . $$
The last equality holds since $\big\lvert \lVert f_k \rVert_p - \lVert f \rVert_p \big\rvert \le \lVert f_k - f \rVert_p$ by Minkowski's inequality.
:::

The proof uses the form of @thm:hypc-main with two functions, since $T_\rho f_m(x)$ is not a function of $S(x)$. The pairing with $g$ turns the norm into the mean of one bounded continuous function of $(S(x), S(y))$.

## Polynomials of low degree

On the cube, hypercontractivity bounds the norms of a function of low degree (@prop:hypc-norms). The same proof works in Gaussian space, now for all polynomials, multilinear or not. Let $q \ge 2$ and let $f \in L^2(\gamma_n)$ have $\hat{f}(\alpha) = 0$ for $\lvert \alpha \rvert > k$. Put $\rho = 1/\sqrt{q - 1}$ and $g = \sum_{\lvert \alpha \rvert \le k} \rho^{-\lvert \alpha \rvert} \hat{f}(\alpha) h_\alpha$. Then $U_\rho g = f$ by @prop:gsip-eigen, and $\lVert g \rVert_2^2 \le \rho^{-2k} \lVert f \rVert_2^2$. With $p = 2$, @thm:gsip-hypercontractive gives
$$ \lVert f \rVert_q \le (q - 1)^{k/2} \, \lVert f \rVert_2 , \qquad \text{so} \qquad \mathbb{E}[f(G)^4] \le 9^k \, \mathbb{E}[f(G)^2]^2 . $$ {#eq:gsip-gauss-bonami}
For example $h_2$ has $\mathbb{E}[h_2^4] = \frac{1}{4} \mathbb{E}[(Z^2 - 1)^4] = \frac{1}{4}(105 - 60 + 18 - 4 + 1) = 15$, below the bound $81$. For multilinear polynomials in Gaussian variables, @eq:gsip-gauss-bonami is also part 2 of @prop:hypc-biased, since $\mathbb{E}[Z^3] = 0$ and $\mathbb{E}[Z^4] = 3 \le 9$.

::: check chk:gsip-hypercontractive

1. Where does the proof of @thm:gsip-hypercontractive use $q > 1$, and where $p > 1$?
2. Take $p = 2$, $q = 4$ and $f = h_1$. Compare the two sides of @eq:gsip-hypercontractive for $\rho = 1/\sqrt{3}$.
3. Why does Step 2 of the proof not need $U_\rho f$ to be continuous?
:::
