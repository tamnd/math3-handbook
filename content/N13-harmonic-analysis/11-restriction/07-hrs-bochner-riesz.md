---
title: Smooth cuts at the sphere
---

## The means

How do we get $f$ back from $\hat f$? We can integrate $e^{2\pi i x \cdot \xi} \hat f(\xi)$ over the ball $|\xi| < R$ and let $R \to \infty$. The sharp cut at the sphere has a kernel that falls slowly. A smoother cut has a better kernel.

::: definition def:hrs-bochner-riesz (Bochner-Riesz means) {lean="none: Mathlib has no Bochner-Riesz means"}
Let $a \ge 0$ and $R > 0$. For $f \in \mathcal{S}(\mathbb{R}^n)$ the **Bochner-Riesz mean** of order $a$ is
$$ B_R^a f(x) = \int_{|\xi| < R} e^{2\pi i x \cdot \xi} \, \Big( 1 - \frac{|\xi|^2}{R^2} \Big)^a \, \hat f(\xi) \, d\xi . $$ {#eq:hrs-bochner-riesz}
:::

For $a = 0$ this is the sharp cut. Let $m_a(\xi) = (1 - |\xi|^2)^a$ for $|\xi| < 1$ and $m_a(\xi) = 0$ for $|\xi| \ge 1$. Then $B_1^a f = f * K_a$, where $K_a$ is the inverse transform of $m_a$. The dilation $x \mapsto Rx$ turns $B_R^a$ into $B_1^a$. So a bound $\lVert B_1^a f \rVert_p \le C \lVert f \rVert_p$ gives the same bound for all $B_R^a$, with the same $C$.

Suppose that there is such a bound for some $p < \infty$. Then $B_R^a f \to f$ in $L^p$ for all $f \in L^p$. For functions $f$ with $\hat f \in C_c^\infty(\mathbb{R}^n)$ this holds, because $(1 - \frac{|\xi|^2}{R^2})^a \hat f(\xi) \to \hat f(\xi)$ in $\mathcal{S}(\mathbb{R}^n)$. These functions are dense in $L^p$, and the bound does the rest.

::: lemma lem:hrs-kernel (Size of the kernel) {lean="none: Mathlib has no Bochner-Riesz means"}
Let $n \ge 2$ and $a \ge 0$. Then $|K_a(x)| \le C (1 + |x|)^{-(n+1)/2 - a}$.
:::

::: proof
The function $m_a$ is bounded with compact support, so $K_a$ is bounded. Let $|x| \ge 1$. We cut $m_a$ into thin shells near the sphere. Let $\varphi \in C_c^\infty((\frac12, 2))$ with $\sum_{k \ge 0} \varphi(2^k s) = 1$ for $0 < s \le 1$, and $\tilde\varphi(s) = s^a \varphi(s)$. Then
$$ m_a(\xi) = \sum_{k \ge 0} 2^{-ka} \, \varphi_k(\xi) , \qquad \varphi_k(\xi) = \tilde\varphi\big( 2^k (1 - |\xi|^2) \big) . $$ {#eq:hrs-shells}
The terms with $k = 0$ and $k = 1$ are in $C_c^\infty$, so their inverse transforms fall faster than each power. For $k \ge 2$ the function $\varphi_k$ lives in a shell of thickness $C 2^{-k}$ inside $\frac12 \le |\xi| \le 1$. In polar coordinates its inverse transform is $\int_{1/2}^1 \tilde\varphi(2^k(1 - r^2)) \, \hat\sigma(rx) \, r^{n-1} \, dr$. By @thm:hos-surface-decay this is at most $C \, 2^{-k} |x|^{-(n-1)/2}$. The function $\Delta^N \varphi_k$ is also radial, lives in the same shell, and is at most $C_N 2^{2Nk}$. Its inverse transform is $(-4\pi^2|x|^2)^N$ times the one of $\varphi_k$. So with $\check\varphi_k$ for the inverse transform,
$$ |\check\varphi_k(x)| \le C_N \, 2^{-k} \, |x|^{-(n-1)/2} \, \min\Big( 1, \frac{2^{2Nk}}{|x|^{2N}} \Big) . $$ {#eq:hrs-shell-kernel}
Take $2N > a + 1$ and sum $2^{-ka} |\check\varphi_k(x)|$ over $k$. The terms grow like a geometric series up to $2^k = |x|$ and fall like one after it. So the sum is at most $C |x|^{-(n-1)/2} |x|^{-(1 + a)}$.
:::

If $a > \frac{n-1}{2}$, then $K_a \in L^1$, and $B_1^a$ is bounded on every $L^p$. For smaller $a$ the exponent $p$ must be near $2$. The kernel shows how near. In @exr:hrs-critical we show that $\lVert B_1^a f \rVert_p \le C \lVert f \rVert_p$ for some $p < 2$ needs $K_a \in L^p$, and that this is the condition $a > \frac np - \frac{n+1}{2}$. The number
$$ a(p) = n \, \Big| \frac1p - \frac12 \Big| - \frac12 $$ {#eq:hrs-critical}
is the *critical index*.

## The theorem

::: theorem thm:hrs-bochner-riesz (Bochner-Riesz means and restriction) {lean="none: Mathlib has no Bochner-Riesz means"}
Let $n \ge 2$, and let $1 \le p \le \frac{2(n+1)}{n+3}$ or $\frac{2(n+1)}{n-1} \le p \le \infty$. If $a > a(p)$, then there is a constant $C$ with $\lVert B_R^a f \rVert_p \le C \lVert f \rVert_p$ for all $f \in \mathcal{S}(\mathbb{R}^n)$ and $R > 0$.
:::

The idea is this. We cut the kernel into rings. A ring of radius $2^j$ corresponds to a shell of thickness $2^{-j}$ around the sphere. In $L^2$ the restriction theorem bounds $\hat f$ on each sphere in the shell. The ring moves mass only by the distance $2^{j+1}$, so on a cube of side $2^j$ Hölder's inequality takes us from $L^2$ back to $L^p$.

::: proof thm:hrs-bochner-riesz
We can take $R = 1$. Let $p \le \frac{2(n+1)}{n+3}$ first, and write $K = K_a$.

*Rings.* Let $\eta \in C_c^\infty(\{\frac12 < |x| < 2\})$ and $\eta_0 \in C_c^\infty(\{|x| < 2\})$ be radial with $\eta_0(x) + \sum_{j \ge 1} \eta(2^{-j}x) = 1$. Let $\kappa_0 = \eta_0 K$ and $\kappa_j(x) = \eta(2^{-j}x) K(x)$. The function $\kappa_0$ is bounded with compact support, so Young's inequality bounds the convolution with $\kappa_0$ on $L^p$. For $j \ge 1$ @lem:hrs-kernel gives
$$ \lVert \kappa_j \rVert_2^2 \le C \, 2^{jn} \, 2^{-j(n + 1 + 2a)} = C \, 2^{-j(1 + 2a)} . $$ {#eq:hrs-ring-mass}

*From $L^p$ to $L^2$.* We claim that for $f \in L^p$ with bounded support
$$ \lVert f * \kappa_j \rVert_2 \le C \, 2^{-j(1/2 + a)} \, \lVert f \rVert_p . $$ {#eq:hrs-ring-bound}
Let $f \in \mathcal{S}(\mathbb{R}^n)$. The function $\hat\kappa_j$ is radial, and we write $\hat\kappa_j(r)$ for its value on $|\xi| = r$. Plancherel's theorem and polar coordinates give
$$ \lVert f * \kappa_j \rVert_2^2 = \int_0^\infty |\hat\kappa_j(r)|^2 \Big( \int_{S^{n-1}} |\hat f(r\omega)|^2 \, d\sigma(\omega) \Big) r^{n-1} \, dr . $$ {#eq:hrs-polar}
The function $\omega \mapsto \hat f(r\omega)$ is the restriction to $S^{n-1}$ of the transform of $r^{-n} f(\frac{x}{r})$. The norm of this function in $L^p$ is $r^{-n/p'} \lVert f \rVert_p$. By @thm:hrs-stein-tomas the inner integral is at most $C r^{-2n/p'} \lVert f \rVert_p^2$. For $r \ge \frac12$ the factor $r^{-2n/p'}$ is bounded. So this part of the integral is at most
$$ C \lVert f \rVert_p^2 \int_{1/2}^\infty |\hat\kappa_j(r)|^2 r^{n-1} \, dr \le C \lVert f \rVert_p^2 \, \lVert \kappa_j \rVert_2^2 , $$
and @eq:hrs-ring-mass gives the claim.

*The part $r < \frac12$.* Here $\hat\kappa_j$ is small, because $m_a$ is smooth on $|\xi| < 1$. We have
$$ \hat\kappa_j(\xi) = \int_{\mathbb{R}^n} m_a(\xi - \zeta) \, 2^{jn} \hat\eta(2^j\zeta) \, d\zeta . $$
The function $\eta$ is $0$ near the origin, so $\int \zeta^\beta \, \hat\eta(\zeta) \, d\zeta = 0$ for all $\beta$. We subtract from $m_a(\xi - \zeta)$ its Taylor polynomial of degree $N - 1$ in $\zeta$. Its coefficients are bounded for $|\xi| < \frac12$. For $|\zeta| \le \frac14$ the difference is at most $C|\zeta|^N$. For $|\zeta| \ge \frac14$ it is at most $C |\zeta|^N$ too, because $m_a$ is bounded and the degree of the polynomial is less than $N$. The integral of $|\zeta|^N 2^{jn} |\hat\eta(2^j\zeta)|$ is $C 2^{-jN}$. So $|\hat\kappa_j(r)| \le C_N 2^{-jN}$ for $r < \frac12$. The integral of $r^{n-1-2n/p'}$ over $(0, \frac12)$ is finite because $p' > 2$. With $N \ge \frac12 + a$ the claim follows for $f \in \mathcal{S}(\mathbb{R}^n)$. For $f \in L^p$ with bounded support we use mollifiers and Fatou's lemma.

*Cubes.* We cut $\mathbb{R}^n$ into cubes $Q$ of side $2^j$ and write $f = \sum_Q f 1_Q$. The support of $(f 1_Q) * \kappa_j$ is in the cube $Q^*$ with the same center and the side $5 \cdot 2^j$. Each point is in at most $C$ of the cubes $Q^*$. So by Hölder's inequality and @eq:hrs-ring-bound
$$ \lVert f * \kappa_j \rVert_p^p \le C \sum_Q \lVert (f1_Q) * \kappa_j \rVert_p^p \le C \sum_Q \Big( |Q^*|^{\frac1p - \frac12} \lVert (f1_Q) * \kappa_j \rVert_2 \Big)^p \le C \Big( 2^{jn(\frac1p - \frac12)} \, 2^{-j(\frac12 + a)} \Big)^p \sum_Q \lVert f1_Q \rVert_p^p . $$ {#eq:hrs-cubes}
The last sum is $\lVert f \rVert_p^p$. The bracket is $2^{-j(a - a(p))}$. For $a > a(p)$ the sum over $j$ converges, and this proves the theorem for $p \le \frac{2(n+1)}{n+3}$.

*Large exponents.* The kernel $K$ is real and even, so $\int (f * K) \, \overline g \, dx = \int f \, \overline{g * K} \, dx$ for $f, g \in \mathcal{S}(\mathbb{R}^n)$. By the converse of Hölder's inequality the bound for $p$ gives the bound for $p'$, and $a(p') = a(p)$.
:::

::: example ex:hrs-bochner-riesz-three (Exponents in $\mathbb{R}^3$)
For $n = 3$ the theorem covers $p \le \frac43$ and $p \ge 4$. At $p = \frac43$ the critical index is $3 \cdot \frac14 - \frac12 = \frac14$. At $p = 1$ it is $1$. For $p = 2$ every $a \ge 0$ is allowed, because $0 \le m_a \le 1$.

Between $\frac43$ and $2$ we interpolate on each ring. Let $0 < a \le 1$. Then $|m_a(\xi - \zeta) - m_a(\xi)| \le C |\zeta|^a$, and $\int \hat\eta(\zeta) \, d\zeta = 0$. So the formula for $\hat\kappa_j$ in the last proof gives $\sup |\hat\kappa_j| \le C 2^{-ja}$, and this bounds the ring on $L^2$. On $L^{4/3}$ its norm is at most $C 2^{-j(a - 1/4)}$ by @eq:hrs-cubes. By the Riesz-Thorin theorem the norm on $L^p$ is at most $C 2^{-j(a - \frac1p + \frac12)}$, and the sum over $j$ converges for $a > \frac1p - \frac12$. For $a > 1$ the kernel is in $L^1$. The conjectured range $a > \max(a(p), 0)$ is larger (@rem:hrs-conjectures).
:::

The case $a = 0$ is the multiplier $1_{\{|\xi| < 1\}}$ of the ball. A bounded multiplier on $L^p$ is a function $m$ for which $f \mapsto$ (inverse transform of $m \hat f$) is bounded on $L^p$. Is the indicator function of the ball one for some $p \ne 2$? For $n \ge 2$ it is not. Section 12.7 proves this with a set in the plane that contains thin triangles in many directions.

::: check chk:hrs-bochner-riesz
1. For $n = 1$ the kernel $K_0$ is $\frac{\sin(2\pi x)}{\pi x}$. For which $p$ is $B_1^0$ bounded on $L^p(\mathbb{R})$?
2. What is $\lVert B_1^a \rVert$ on $L^2(\mathbb{R}^n)$?
3. Where does the proof of @thm:hrs-bochner-riesz use that $p \le \frac{2(n+1)}{n+3}$?
:::
