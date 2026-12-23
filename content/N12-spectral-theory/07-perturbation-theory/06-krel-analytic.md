---
title: Analytic families
---

::: definition def:krel-analytic-family (Analytic family of type (A))
Let $D \subset \mathbb{C}$ be open and connected. A family of closed operators $T(\beta)$, $\beta \in D$, is an **analytic family of type (A)** if all $T(\beta)$ have the same domain $D_0$ and $\beta \mapsto T(\beta) x$ is analytic on $D$ for every $x \in D_0$. The family is self-adjoint if $D$ meets $\mathbb{R}$ and $T(\beta)$ is self-adjoint for every real $\beta \in D$.
:::

Let $A$ be self-adjoint and $B$ symmetric with @eq:krel-relative. For $|\beta| a < 1$, $\lVert A u \rVert \le \lVert (A + \beta B) u \rVert + |\beta| (a \lVert A u \rVert + b \lVert u \rVert)$, so the graph norms of $A$ and $A + \beta B$ are equivalent and $A + \beta B$ is closed on $D(A)$. So $A + \beta B$, $|\beta| < 1/a$, is an analytic family of type (A), and it is self-adjoint by @thm:krel-kato-rellich.

::: theorem thm:krel-rellich (Rellich's theorem)
Let $T(\beta)$ be a self-adjoint analytic family of type (A) on $D$, let $\beta_0 \in D$ be real, and let $E_0$ be an isolated eigenvalue of $T(\beta_0)$ of multiplicity $1$, with the eigenvector $\psi_0$. Then there are a disk $U$ around $\beta_0$, an $\varepsilon > 0$ and analytic functions $E \colon U \to \mathbb{C}$ and $\psi \colon U \to \mathcal{H}$ with $E(\beta_0) = E_0$, $\psi(\beta_0) = \psi_0$, $\psi(\beta) \ne 0$ and $T(\beta) \psi(\beta) = E(\beta) \psi(\beta)$. For $\beta \in U$, $E(\beta)$ is the only point $z$ of $\sigma(T(\beta))$ with $|z - E_0| < \varepsilon$. For real $\beta$ it is real and of multiplicity $1$.
:::

::: proof
*The resolvent.* Fix $z_0 \in \rho(T(\beta_0))$ and write $R_0(z) = (z - T(\beta_0))^{-1}$. For each $\beta$, $T(\beta) R_0(z_0)$ is closed and defined on all of $\mathcal{H}$, so it is bounded by the closed graph theorem (@thm:omap-closed-graph). Each $\beta \mapsto F(\beta) y = T(\beta) R_0(z_0) y$ is analytic, so bounded on closed disks in $D$, and so is $\lVert F(\beta) \rVert$ by the Banach-Steinhaus theorem (@thm:omap-banach-steinhaus). The Cauchy formula $F(\beta) y = \frac{1}{2\pi i} \oint F(\zeta) y \, \frac{d\zeta}{\zeta - \beta}$ holds for each $y$, and with this bound it shows that the difference quotients of $F$ converge in norm, so $F$ is analytic in norm. Let $\Gamma$ be the circle $|z - E_0| = \varepsilon$, with $\varepsilon$ so small that $E_0$ is the only point of $\sigma(T(\beta_0))$ in the closed disk. For $z \in \Gamma$ put
$$ K(\beta, z) = \big( F(\beta) - F(\beta_0) \big) \big( I + (z_0 - z) R_0(z) \big) = \big( T(\beta) - T(\beta_0) \big) R_0(z) . $$
It is analytic in $\beta$, continuous in $z$, and $K(\beta_0, z) = 0$, so $\lVert K(\beta, z) \rVert \le \frac12$ for $z \in \Gamma$ and $\beta$ in a disk $U$ around $\beta_0$. On $D_0$, $z - T(\beta) = (I - K(\beta, z)) (z - T(\beta_0))$, so $\Gamma \subset \rho(T(\beta))$ and
$$ R(\beta, z) = R_0(z) \big( I - K(\beta, z) \big)^{-1} , $$
which is analytic in $\beta$ in norm, by the Neumann series, and continuous in $z$.

*The eigenvalue.* The Riesz projection $P(\beta) = \frac{1}{2\pi i} \oint_\Gamma R(\beta, z) \, dz$ is analytic in $\beta$, and $P(\beta_0)$ is the projection onto $\mathbb{C} \psi_0$ by @prop:krel-riesz-projection. After $U$ is made smaller, $\lVert P(\beta) - P(\beta_0) \rVert < 1$, and the argument in the proof of @thm:krel-stability gives $\dim \operatorname{ran} P(\beta) = 1$. Let $\psi(\beta) = P(\beta) \psi_0$. It is analytic, $\psi(\beta_0) = \psi_0$, and $\psi(\beta) \ne 0$ on a smaller $U$. By parts 1 and 2 of @prop:krel-riesz-projection, $\operatorname{ran} P(\beta) = \mathbb{C} \psi(\beta)$ lies in $D_0$, is invariant under $T(\beta)$, and $\sigma(T(\beta))$ inside $\Gamma$ is the single eigenvalue $E(\beta)$ of $T(\beta)$ on it. As in part 1 of @prop:krel-riesz-projection, $T(\beta) P(\beta) = \frac{1}{2\pi i} \oint_\Gamma z R(\beta, z) \, dz$, which is analytic, so
$$ E(\beta) = \frac{\langle \psi_0, T(\beta) P(\beta) \psi_0 \rangle}{\langle \psi_0, P(\beta) \psi_0 \rangle} $$
is analytic. The denominator is not $0$ on a smaller $U$, since it tends to $\lVert \psi_0 \rVert^2$. For real $\beta$, $T(\beta)$ is self-adjoint, so $E(\beta)$ is real, and $P(\beta)$ is the projection onto $\ker(T(\beta) - E(\beta))$ by part 3, so the multiplicity is $1$.
:::

The proof also shows that $T(\beta_0) P(\beta) = \frac{1}{2\pi i} \oint_\Gamma (z R_0(z) - I) (I - K(\beta, z))^{-1} \, dz$ is analytic in norm, since $T(\beta_0) R_0(z) = z R_0(z) - I$. So $T(\beta_0) \psi(\beta) = T(\beta_0) P(\beta) \psi_0$ is analytic, and $\psi$ is analytic into $D_0$ with the graph norm of $T(\beta_0)$.

## The Rayleigh-Schrödinger series

Let $H_0$ be self-adjoint with compact resolvent. By @thm:spub-compact-resolvent it has an orthonormal basis of eigenvectors $\psi_k$, $k \ge 0$, with eigenvalues $\lambda_k$. Let $\lambda_0$ be simple, and let $B$ be symmetric and $H_0$-bounded. The Taylor series $E(\beta) = \sum_{j \ge 0} E_j \beta^j$ of the eigenvalue of $H_0 + \beta B$ near $\lambda_0$ is the **Rayleigh-Schrödinger series**.

::: proposition prop:krel-rayleigh-schrodinger (The first two terms)
In this setting, the eigenvalue $E(\beta)$ of $H_0 + \beta B$ with $E(0) = \lambda_0$ is analytic near $\beta = 0$, and
$$ E_1 = \langle \psi_0, B \psi_0 \rangle , \qquad E_2 = - \sum_{k \ge 1} \frac{|\langle \psi_k, B \psi_0 \rangle|^2}{\lambda_k - \lambda_0} . $$ {#eq:krel-second-order}
:::

::: proof
By @thm:krel-rellich, applied to the family $H_0 + \beta B$, $E$ and $\psi$ are analytic near $0$. Since $\langle \psi_0, \psi(0) \rangle = 1$, $\varphi(\beta) = \psi(\beta) / \langle \psi_0, \psi(\beta) \rangle$ is analytic near $0$, with $\langle \psi_0, \varphi(\beta) \rangle = 1$. It is analytic into $D(H_0)$ with the graph norm, and $B$ is bounded on this space, so $B \varphi(\beta)$ is analytic and its Taylor coefficients are $B$ applied to those of $\varphi$. Write $\varphi(\beta) = \psi_0 + \beta \varphi_1 + O(\beta^2)$, where $\langle \psi_0, \varphi_1 \rangle = 0$. Take the inner product of $(H_0 + \beta B) \varphi = E \varphi$ with $\psi_k$, and use $\langle \psi_k, H_0 \varphi \rangle = \lambda_k \langle \psi_k, \varphi \rangle$:
$$ (E(\beta) - \lambda_k) \langle \psi_k, \varphi(\beta) \rangle = \beta \langle \psi_k, B \varphi(\beta) \rangle . $$
For $k = 0$ this is $E(\beta) - \lambda_0 = \beta \langle \psi_0, B \varphi(\beta) \rangle$, and the terms of order $\beta$ and $\beta^2$ give $E_1 = \langle \psi_0, B \psi_0 \rangle$ and $E_2 = \langle \psi_0, B \varphi_1 \rangle = \langle B \psi_0, \varphi_1 \rangle$. For $k \ge 1$ the terms of order $\beta$ give $(\lambda_0 - \lambda_k) \langle \psi_k, \varphi_1 \rangle = \langle \psi_k, B \psi_0 \rangle$, so
$$ \varphi_1 = - \sum_{k \ge 1} \frac{\langle \psi_k, B \psi_0 \rangle}{\lambda_k - \lambda_0} \, \psi_k , $$
and $\langle B \psi_0, \varphi_1 \rangle$ is @eq:krel-second-order.
:::

For the ground state $\lambda_k > \lambda_0$, so $E_2 \le 0$.

::: proposition prop:krel-hellmann-feynman (The Hellmann-Feynman theorem)
Let $A$ and $B$ be as in @thm:krel-kato-rellich, and let $E(\beta)$ and $\psi(\beta)$ be as in @thm:krel-rellich for the family $A + \beta B$. Then for real $\beta \in U$,
$$ E'(\beta) = \frac{\langle \psi(\beta), B \psi(\beta) \rangle}{\lVert \psi(\beta) \rVert^2} . $$
:::

This is the **Hellmann-Feynman theorem**; @exr:krel-hellmann-feynman proves it.

## Crossings

::: example ex:krel-crossing (A crossing and an avoided crossing)
Let $\gamma \ge 0$ and
$$ T(\beta) = \begin{pmatrix} \beta & \gamma \\ \gamma & -\beta \end{pmatrix} \quad \text{on } \mathbb{C}^2 , \qquad \text{with the eigenvalues } \pm \sqrt{\beta^2 + \gamma^2} . $$
For $\gamma = 0$ the eigenvalues $\beta$ and $-\beta$ are analytic and cross at $\beta = 0$, where the eigenvalue $0$ has multiplicity $2$. @thm:krel-rellich does not apply there, but the branches are analytic. For $\gamma > 0$ the eigenvalues never meet on $\mathbb{R}$: the gap at $\beta = 0$ is $2\gamma$, an avoided crossing (@fig:krel-crossing). But $\sqrt{\beta^2 + \gamma^2}$ has branch points at $\beta = \pm i\gamma$, where the two eigenvalues meet, so its Taylor series at $0$ has radius $\gamma$. A small gap means a small disk of convergence.
:::

::: figure fig:krel-crossing {fig=n12-krel-crossing width=0.95}
The eigenvalues of @ex:krel-crossing against real $\beta$. (a) For $\gamma = 0$ the lines $\pm\beta$ cross at $\beta = 0$. (b) For $\gamma = 0.3$ the curves $\pm\sqrt{\beta^2 + \gamma^2}$ keep the gap $2\gamma$ at $\beta = 0$; the dashed lines are the curves of panel (a).
:::

::: check chk:krel-analytic
1. Let $T(\beta) = \operatorname{diag}(0, 1) + \beta \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. Find $E_1$ and $E_2$ for the eigenvalue near $0$ from @eq:krel-second-order, and compare them with the exact eigenvalue $\frac12 (1 - \sqrt{1 + 4\beta^2})$.
2. For the family of @ex:krel-crossing with $\gamma > 0$, at which $\beta$ does the series of $\sqrt{\beta^2 + \gamma^2}$ at $0$ stop converging on the real axis?
:::
