---
title: From ergodic to uniquely ergodic
---

The next theorem closes the gap between almost every point and each point. Its map is that of @ex:uqe-squares if $c(x) = 2x + \alpha$.

::: theorem thm:uqe-furstenberg (Furstenberg's theorem on skew products)
Let $X$ be a compact metric space, let $T : X \to X$ be continuous and uniquely ergodic with the invariant measure $\nu$, and let $c : X \to \mathbb{T}^d$ be continuous. If the skew product $F(x, y) = (Tx, y + c(x))$ of $X \times \mathbb{T}^d$ is ergodic for $\nu \times m$, then $F$ is uniquely ergodic.
:::

::: proof
Let $\lambda = \nu \times m$, and let $E$ be the set of the generic points of $F$ for $\lambda$. It is a Borel set, since countably many functions are enough. By @thm:uqe-generic $\lambda(E) = 1$.

*The set $E$ is a union of whole fibers.* For $t \in \mathbb{T}^d$ let $V_t(x, y) = (x, y + t)$. Then $V_t F = F V_t$, and $V_t$ keeps $\lambda$. If $q \in E$ and $f$ is continuous, then $A_N f(V_t q) = A_N (f \circ V_t)(q)$ tends to $\int f \circ V_t \, d\lambda = \int f \, d\lambda$. So $V_t q \in E$. Hence $E = E_0 \times \mathbb{T}^d$ with $E_0 = \{ x : (x, 0) \in E \}$. This is a Borel set, and $\nu(E_0) = 1$.

*Each invariant measure sees $E$.* Let $\rho \in M(X \times \mathbb{T}^d, F)$, and let $\pi(x, y) = x$. Since $\pi F = T \pi$, the image $\pi_*\rho$ lies in $M(X, T)$. So $\pi_*\rho = \nu$, and $\rho(E) = \rho(\pi^{-1}E_0) = \nu(E_0) = 1$.

*Conclusion.* For continuous $f$ the averages $A_N f$ converge to $\int f \, d\lambda$ on $E$, so almost everywhere for $\rho$. They are bounded, and $\int A_N f \, d\rho = \int f \, d\rho$ for each $N$. By dominated convergence $\int f \, d\rho = \int f \, d\lambda$. So $\rho = \lambda$.
:::

The same proof holds for maps $(x, y) \mapsto (Tx, y \, c(x))$ with $y$ in another compact metric group and its Haar measure. There $V_t(x, y) = (x, ty)$, and $F$ keeps $\lambda$ because Haar measure is invariant under right translations too.

Both hypotheses are needed. If $T$ keeps two different measures $\nu, \nu'$, then $F$ keeps $\nu \times m$ and $\nu' \times m$. And $F(x, y) = (x + \alpha, y)$ keeps $m \times \delta_t$ for each $t$.

## A tower of rotations

The next map is made for polynomials of degree $d$.

::: proposition prop:uqe-tower (A skew product for each degree)
Let $d \ge 1$ and let $\alpha$ be irrational. The map $F_d(x_1, \dots, x_d) = (x_1 + \alpha, x_2 + x_1, \dots, x_d + x_{d-1})$ of $\mathbb{T}^d$ is uniquely ergodic, and its invariant measure is Lebesgue measure $m$.
:::

::: proof
*Ergodicity.* Let $f \in L^2(\mathbb{T}^d, m)$ with $f \circ F_d = f$ and the Fourier coefficients $c_k$. We have $e_k \circ F_d = e^{2\pi i k_1 \alpha} e_{Bk}$ with $Bk = (k_1 + k_2, \dots, k_{d-1} + k_d, k_d)$. This matrix has the determinant $1$, so $B$ is one-to-one on $\mathbb{Z}^d$. We compare coefficients and get $c_{Bk} = e^{2\pi i k_1 \alpha} c_k$. So $\lvert c_{Bk} \rvert = \lvert c_k \rvert$. If the vectors $k, Bk, B^2k, \dots$ are all different, then $c_k = 0$, because $\sum_k \lvert c_k \rvert^2$ is finite. If two of them are equal, then $B^q k = k$ for some $q \ge 1$. Write $B = I + D$, so $D^d = 0$. Suppose that $Dk \ne 0$, and let $r \ge 1$ be the largest number with $D^r k \ne 0$. We apply $D^{r-1}$ to $0 = B^q k - k = q \, Dk + \binom q2 D^2 k + \dots$ and get $q \, D^r k = 0$, a contradiction. So $Dk = 0$, that is, $k = (k_1, 0, \dots, 0)$. Then $Bk = k$ and $c_k = e^{2\pi i k_1 \alpha} c_k$. As $\alpha$ is irrational, $c_k = 0$ unless $k = 0$. So $f$ is constant almost everywhere, and $F_d$ is ergodic for $m$ by @thm:mps-ergodic-forms.

*Unique ergodicity.* We use induction on $d$. For $d = 1$ the map is the rotation $R_\alpha$, and we apply @thm:erg-rotation. For $d \ge 2$ the map $F_d$ is the skew product of $F_{d-1}$ with $c(x_1, \dots, x_{d-1}) = x_{d-1}$. The map $F_{d-1}$ is uniquely ergodic by induction, and $F_d$ is ergodic. So @thm:uqe-furstenberg applies.
:::

::: example ex:uqe-squares-again (The map for the squares)
Let $F(x, y) = (x + \alpha, y + 2x + \alpha)$ with irrational $\alpha$. Now $e_{(k, l)} \circ F = e^{2\pi i (k + l)\alpha} e_{(k + 2l, \, l)}$. The vectors $(k + 2jl, l)$ with $j \ge 0$ are all different if $l \ne 0$. So the argument above works again, and $F$ is uniquely ergodic. Each orbit is equidistributed in the torus, also the orbit of $(0, 0)$ (@fig:uqe-skew).
:::

::: figure fig:uqe-skew {fig=n16-uqe-skew width=0.95}
The first $1500$ points of the orbit of $(0, 0)$ under $F(x, y) = (x + \alpha, y + 2x + \alpha)$. Left: $\alpha = \sqrt2$. Right: $\alpha = \frac{7}{20}$, where the orbit has only $20$ points.
:::

::: check chk:uqe-skew
1. Let $T$ be a map of one point. What does @thm:uqe-furstenberg say?
2. In the proof, where do we use that $T$ is uniquely ergodic?
3. Is $(x, y) \mapsto (x + \sqrt2, y + \sqrt3)$ of this kind? Is it uniquely ergodic?
:::
