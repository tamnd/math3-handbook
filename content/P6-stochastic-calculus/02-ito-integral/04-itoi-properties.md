---
title: "Properties of the integral"
---

The characterization @eq:itoi-characterization turns each rule of calculation into a statement about covariations. Two processes in $\mathbb{H}^2$ with the same covariation with every $N$ are equal, by the uniqueness in @thm:itoi-integral.

::: proposition prop:itoi-stopping (Rules for the integral)
Let $M, N \in \mathbb{H}^2$, $H \in L^2(M)$, $K \in L^2(N)$, and let $\tau$ be a stopping time.

1. $H \cdot M$ is linear in $H$, and $H \cdot (M + M') = H \cdot M + H \cdot M'$ for $M' \in \mathbb{H}^2$ and $H \in L^2(M) \cap L^2(M')$.
2. $\langle H \cdot M, K \cdot N \rangle_t = \int_0^t H_s K_s \, d\langle M, N \rangle_s$.
3. $(H \cdot M)^\tau = H \cdot M^\tau = (H \mathbf{1}_{[0, \tau]}) \cdot M$.
:::

::: proof
(1) Linearity in $H$ is part of @cor:itoi-isometry. As measures, $\langle M + M' \rangle \le 2 \langle M \rangle + 2 \langle M' \rangle$, since $2 \langle M \rangle + 2 \langle M' \rangle - \langle M + M' \rangle = \langle M - M' \rangle$ is increasing. So $H \in L^2(M + M')$, and $H \cdot M + H \cdot M'$ satisfies @eq:itoi-characterization for $M + M'$ because the covariation is bilinear.

(2) The integrals exist by @thm:qvs-kunita-watanabe. By @eq:itoi-characterization for $K \cdot N$ and the symmetry of the covariation, $\langle M, K \cdot N \rangle = \int K \, d\langle M, N \rangle$. Then @eq:itoi-characterization for $H \cdot M$ with $K \cdot N$ in the place of $N$ gives
$$ \langle H \cdot M, K \cdot N \rangle_t = \int_0^t H_s \, d\Bigl( \int_0^s K_r \, d\langle M, N \rangle_r \Bigr) = \int_0^t H_s K_s \, d\langle M, N \rangle_s . $$

(3) The process $\mathbf{1}_{[0, \tau]}(t) = \mathbf{1}_{\{t \le \tau\}}$ is the pointwise limit of the continuous adapted processes $1 - \min(1, n(t - \tau)^+)$. These are progressive by @prop:qvs-continuous-progressive, part 1, so the limit is progressive, and $H \mathbf{1}_{[0, \tau]} \in L^2(M)$. Since $\langle M^\tau \rangle = \langle M \rangle^\tau$, also $H \in L^2(M^\tau)$. The proof of @thm:itoi-integral showed $\langle Y^\tau, N \rangle = \langle Y, N \rangle^\tau$ for $Y, N \in \mathbb{H}^2$. So for every $N \in \mathbb{H}^2$ the three processes have the covariation
$$ \langle (H \cdot M)^\tau, N \rangle_t = \int_0^{t \wedge \tau} H_s \, d\langle M, N \rangle_s = \int_0^t H_s \mathbf{1}_{[0, \tau]}(s) \, d\langle M, N \rangle_s = \int_0^t H_s \, d\langle M^\tau, N \rangle_s . $$
All three are in $\mathbb{H}^2$, so they are equal.
:::

The integral is also associative. If $H \in L^2(M)$ and $K$ is progressive with $KH \in L^2(M)$, then $K \in L^2(H \cdot M)$, because $\mathbb{E} \int K^2 \, d\langle H \cdot M \rangle = \mathbb{E} \int K^2 H^2 \, d\langle M \rangle$, and
$$ K \cdot (H \cdot M) = (KH) \cdot M . $$ {#eq:itoi-associativity}
@exr:itoi-associativity proves it by the same method. In the notation of differentials, @eq:itoi-associativity says that $dY = H \, dM$ implies $K \, dY = KH \, dM$.

::: example ex:itoi-stopping (Stopping an integral of $B$)
Let $\tau = \inf \{ t : |B_t| = 1 \} \wedge 1$ and $H = B \mathbf{1}_{[0, 1]}$. By @prop:itoi-stopping (3), stopping the integral $(H \cdot B^1)$ at $\tau$ gives the same process as integrating $B \mathbf{1}_{[0, \tau]}$. By (2), its bracket is $\int_0^{t \wedge \tau} B_s^2 \, ds$, and the isometry gives
$$ \mathbb{E} \Bigl( \int_0^\tau B_s \, dB_s \Bigr)^2 = \mathbb{E} \int_0^\tau B_s^2 \, ds \le \mathbb{E} \tau \le 1 . $$
Here Section 2.5 shows $\int_0^\tau B \, dB = (B_\tau^2 - \tau)/2$. @fig:itoi-stopping shows the stopped integral on one path, computed both ways.
:::

::: figure fig:itoi-stopping {fig=p6-itoi-stopping width=0.95}
(a) A path of $B$ on $[0, 1]$ and the time $\tau$ at which $|B|$ first reaches $1$. (b) The integral $\int_0^t B \, dB$ (gray), the stopped integral $(\int_0^{\cdot} B \, dB)^\tau$, and the integral of $B \mathbf{1}_{[0, \tau]}$ (dashed), which agree.
:::

Rule (2) with $N = M$ and $K = H$ gives $\langle H \cdot M \rangle = \int H^2 \, d\langle M \rangle$. With @prop:qvs-h2-bracket and polarization, it also gives the isometry for two integrals. Let $H \in L^2(M)$ and $K \in L^2(N)$, and write $X = H \cdot M$ and $Y = K \cdot N$. The processes $X + Y$ and $X - Y$ are in $\mathbb{H}^2$, and $4 XY = (X + Y)^2 - (X - Y)^2$ and $4 \langle X, Y \rangle = \langle X + Y \rangle - \langle X - Y \rangle$. So @prop:qvs-h2-bracket and rule (2) give
$$ \mathbb{E} \bigl[ (H \cdot M)_\infty (K \cdot N)_\infty \bigr] = \mathbb{E} \int_0^\infty H_s K_s \, d\langle M, N \rangle_s . $$ {#eq:itoi-polarized}
The right side is finite by @thm:qvs-kunita-watanabe and the inequality of Cauchy and Schwarz. In particular, two integrals against the same $M$ are uncorrelated when $HK = 0$, and two integrals against martingales with $\langle M, N \rangle = 0$ are always uncorrelated.

::: example ex:itoi-correlated (Correlated Brownian motions)
Let $B$ and $B'$ be independent Brownian motions such that the increments of the pair $(B, B')$ after the time $s$ are independent of $\mathcal{F}_s$, and let $-1 \le \rho \le 1$. The process $W = \rho B + \sqrt{1 - \rho^2} \, B'$ is a continuous Gaussian process with mean $0$ and the covariance $(\rho^2 + 1 - \rho^2) \min(s, t) = \min(s, t)$, so it is a Brownian motion. The product $B B'$ is a martingale: for $s < t$,
$$ B_t B'_t - B_s B'_s = B_s (B'_t - B'_s) + B'_s (B_t - B_s) + (B_t - B_s)(B'_t - B'_s) , $$
and each term has the conditional mean $0$ given $\mathcal{F}_s$, the last one because the two increments are independent with mean $0$. So $(B \pm B')^2 - 2t = (B^2 - t) + (B'^2 - t) \pm 2 B B'$ are martingales, $\langle B + B' \rangle = \langle B - B' \rangle$, and $\langle B, B' \rangle = 0$ by @def:qvs-covariation. By bilinearity, $\langle B, W \rangle_t = \rho t$. Now @eq:itoi-polarized for the stopped processes $B^1$ and $W^1$ gives
$$ \mathbb{E} \Bigl[ W_1 \int_0^1 s \, dB_s \Bigr] = \rho \int_0^1 s \, ds = \frac{\rho}{2} , \qquad \mathbb{E} \Bigl[ \int_0^1 s \, dB_s \int_0^1 (1 - s) \, dW_s \Bigr] = \rho \int_0^1 s (1 - s) \, ds = \frac{\rho}{6} . $$
For $\rho = 1$, $W = B$, and the second number $1/6$ is the inner product of the integrands $s$ and $1 - s$ in $L^2[0, 1]$, as in Section 2.6. For $\rho = 0$, both numbers are $0$, although the integrands are not orthogonal.
:::

::: check chk:itoi-properties
1. Find $\langle B \cdot B^1 \rangle_t$ for $0 \le t \le 1$.
2. Find $\langle H \cdot B^1, K \cdot B^1 \rangle_1$ for $H_s = 1$ and $K_s = s$.
:::
