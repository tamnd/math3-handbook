---
title: Riesz projections and stability
---

Let $A$ be closed. By @thm:ubd-resolvent-analytic, $\rho(A)$ is open and $R(z) = (z - A)^{-1}$ is analytic there, with the resolvent identity $R(z) - R(w) = (w - z) R(z) R(w)$ and commuting values. Curve integrals of continuous operator-valued functions are norm limits of Riemann sums, with $\langle x, (\oint F) y \rangle = \oint \langle x, F y \rangle$, so Cauchy's theorem (@thm:cint-general) applies to them.

::: definition def:krel-riesz-projection (Riesz projection)
Let $\Gamma$ be a circle $|z - z_0| = r$ in $\rho(A)$, oriented counterclockwise. The **Riesz projection** of $A$ for $\Gamma$ is
$$ P_\Gamma = \frac{1}{2\pi i} \oint_\Gamma R(z) \, dz . $$ {#eq:krel-riesz}
:::

For a matrix, the term $(z - \lambda)^{-1}$ of $R(z)$ picks out the eigenvalues $\lambda$ inside $\Gamma$, as in the Cauchy integral formula. @fig:krel-riesz shows a circle around an isolated eigenvalue.

::: proposition prop:krel-riesz-projection (Properties of the Riesz projection)
Let $\Gamma$ and $P = P_\Gamma$ be as in @def:krel-riesz-projection, let $D$ be the open disk inside $\Gamma$, and let $\sigma_{in} = \sigma(A) \cap D$ and $\sigma_{out} = \sigma(A) \setminus D$.

1. $P^2 = P$, and $P$ commutes with every $R(w)$. $P$ maps $D(A)$ into $D(A)$ with $A P x = P A x$, and $\operatorname{ran} P \subset D(A)$.
2. With $\mathcal{H}_1 = \operatorname{ran} P$ and $\mathcal{H}_2 = \ker P$, $A$ is the direct sum of the bounded operator $A_1 = A|_{\mathcal{H}_1}$ and the closed operator $A_2 = A|_{D(A) \cap \mathcal{H}_2}$, and $\sigma(A_1) = \sigma_{in}$, $\sigma(A_2) = \sigma_{out}$. If $\sigma_{in} = \emptyset$, then $P = 0$.
3. If $A$ is self-adjoint, then $P = E(D \cap \mathbb{R})$, an orthogonal projection. If $\sigma_{in} = \{ \lambda \}$, then $P$ is the projection onto $\ker(A - \lambda)$.
:::

::: proof
$\Gamma$ is compact and $\sigma(A)$ is closed, so some annulus $r - \delta \le |z - z_0| \le r + \delta$ lies in $\rho(A)$. By Cauchy's theorem in this annulus, the circles of radii between $r - \delta$ and $r + \delta$ all give the same $P$.

*Part 1.* Let $\Gamma'$ be the circle of radius $r' = r + \delta$. By the resolvent identity and Fubini's theorem (@thm:fub-fubini),
$$ P^2 = \frac{1}{(2\pi i)^2} \oint_\Gamma \oint_{\Gamma'} \frac{R(z) - R(w)}{w - z} \, dw \, dz = \frac{1}{2\pi i} \oint_\Gamma R(z) \, dz - \frac{1}{2\pi i} \oint_{\Gamma'} R(w) \Big( \frac{1}{2\pi i} \oint_\Gamma \frac{dz}{w - z} \Big) dw , $$
since $\frac{1}{2\pi i} \oint_{\Gamma'} \frac{dw}{w - z} = 1$ for $z$ inside $\Gamma'$. For $w$ on $\Gamma'$, outside $\Gamma$, the inner integral is $0$, so $P^2 = P$. Each $R(z)$ commutes with $R(w)$, so $P R(w) = R(w) P$. For $x \in D(A)$ and $w \in \rho(A)$, write $x = R(w) y$; then $P x = R(w) P y \in D(A)$ and $(w - A) P x = P y = P (w - A) x$, so $A P x = P A x$. Last, $A R(z) = z R(z) - I$ is continuous in $z$. Since $A$ is closed, it passes under the integral, and $A P = \frac{1}{2\pi i} \oint_\Gamma z R(z) \, dz$ is bounded, so $\operatorname{ran} P \subset D(A)$.

*Part 2.* By part 1, $\mathcal{H} = \mathcal{H}_1 \oplus \mathcal{H}_2$ as a direct sum of closed subspaces, both invariant under $A$ and every $R(w)$, and $A_1$ is bounded. For $w \notin \Gamma$ let
$$ S(w) = \frac{1}{2\pi i} \oint_\Gamma \frac{R(z)}{w - z} \, dz . $$
Since $(w - A) R(z) = (w - z) R(z) + I$, and $\frac{1}{2\pi i} \oint_\Gamma \frac{dz}{w - z}$ is $0$ for $w$ outside $\Gamma$ and $-1$ for $w$ inside, we get $(w - A) S(w) = P$ for $w$ outside and $(w - A) S(w) = P - I$ for $w$ inside, and $S(w)$ commutes with $A$ as in part 1. So $S(w)$ restricted to $\mathcal{H}_1$ inverts $w - A_1$ for $w$ outside $\Gamma$, and $-S(w)$ restricted to $\mathcal{H}_2$ inverts $w - A_2$ for $w$ inside. Moving $\Gamma$ within the annulus covers the points of $\Gamma$ as well. So $\sigma(A_1) \subset D$ and $\sigma(A_2) \cap D = \emptyset$. Since $w - A$ is invertible exactly when $w - A_1$ and $w - A_2$ are, $\sigma(A) = \sigma(A_1) \cup \sigma(A_2)$, which gives $\sigma(A_1) = \sigma_{in}$ and $\sigma(A_2) = \sigma_{out}$. If $\sigma_{in} = \emptyset$, then $R$ is analytic on a neighbourhood of the closed disk, and $P = 0$ by Cauchy's theorem.

*Part 3.* By @prop:spub-integral, $\langle x, R(z) x \rangle = \int (z - t)^{-1} \, d\mu_x(t)$, and $|z - t| \ge \operatorname{dist}(\Gamma, \sigma(A)) > 0$ for $z \in \Gamma$ and $t \in \sigma(A)$, where $\mu_x$ lives. By Fubini's theorem and the Cauchy integral formula (@thm:cif-integral-formula),
$$ \langle x, P x \rangle = \int \frac{1}{2\pi i} \oint_\Gamma \frac{dz}{z - t} \, d\mu_x(t) = \int \chi_D(t) \, d\mu_x(t) = \langle x, E(D \cap \mathbb{R}) x \rangle . $$
By polarization $P = E(D \cap \mathbb{R})$. If $\sigma_{in} = \{ \lambda \}$, then $E(D \cap \mathbb{R}) = E(\{ \lambda \})$, the projection onto $\ker(A - \lambda)$ by @prop:spub-spectrum-support.
:::

::: figure fig:krel-riesz {fig=n12-krel-riesz width=0.95}
(a) A self-adjoint operator with the spectrum $\{ -1 \} \cup [1, 3]$ and the circle $\Gamma$ of radius $\frac12$ around the isolated eigenvalue $-1$. Here $P_\Gamma$ projects onto the eigenspace of $-1$. (b) The eigenvalues of $A + \beta K$ against $\beta$, for $A = \operatorname{diag}(-1, 1, 1.5, 2, 2.5, 3)$ and the symmetric $6 \times 6$ matrix $K$ with all entries $\frac16$, so $\lVert K \rVert = 1$. The shaded band is the real part of the disk inside $\Gamma$. Each eigenvalue moves by at most $\lVert \beta K \rVert = \beta$, so for $\beta < \frac12$ the band holds exactly one eigenvalue.
:::

## Stability of isolated eigenvalues

Let $A$ be closed with $i \in \rho(A)$, and put $W(z) = I + (z - i) R(i)$. Since $(z - A) R(i) = W(z)$ on $\mathcal{H}$ and $R(i)$ commutes with $W(z)$, one checks that $z \in \rho(A)$ if and only if $W(z)$ is invertible, and then
$$ R(z) = R(i) \, W(z)^{-1} . $$ {#eq:krel-resolvent-at-i}

::: theorem thm:krel-stability (Stability of isolated eigenvalues)
Let $A_n$ and $A$ be self-adjoint with $\lVert (A_n - i)^{-1} - (A - i)^{-1} \rVert \to 0$. Let $\lambda$ be an isolated point of $\sigma(A)$ that is an eigenvalue of multiplicity $m < \infty$, and let $\varepsilon > 0$ with $\sigma(A) \cap [\lambda - \varepsilon, \lambda + \varepsilon] = \{ \lambda \}$. Then for all large $n$, $\sigma(A_n) \cap (\lambda - \varepsilon, \lambda + \varepsilon)$ consists of eigenvalues of total multiplicity $m$, and these eigenvalues tend to $\lambda$.
:::

::: proof
Let $\Gamma$ be the circle $|z - \lambda| = \varepsilon$, which lies in $\rho(A)$, and let $R_n$ and $W_n$ belong to $A_n$. On the compact set $\Gamma$, $W(z)$ is invertible and continuous, so $\lVert W(z)^{-1} \rVert \le M$. Since $\lVert W_n(z) - W(z) \rVert \le |z - i| \lVert R_n(i) - R(i) \rVert \to 0$ uniformly on $\Gamma$, the Neumann series shows that $W_n(z)$ is invertible for large $n$, with $W_n(z)^{-1} \to W(z)^{-1}$ uniformly on $\Gamma$. By @eq:krel-resolvent-at-i, $\Gamma \subset \rho(A_n)$ and $R_n(z) \to R(z)$ uniformly on $\Gamma$. So the Riesz projections satisfy $\lVert P_n - P \rVert \to 0$.

If two projections $P_n$ and $P$ have $\lVert P_n - P \rVert < 1$, their ranges have the same dimension. Indeed, if $\dim \operatorname{ran} P_n > \dim \operatorname{ran} P$, then $P$ restricted to $\operatorname{ran} P_n$ has a nonzero kernel, and a unit vector $x$ in it has $\lVert (P_n - P) x \rVert = \lVert x \rVert = 1$; the other case is the same with the roles exchanged. By part 3 of @prop:krel-riesz-projection, $\dim \operatorname{ran} P = m$, so $\dim \operatorname{ran} P_n = m$ for large $n$. By part 2, $\sigma(A_n) \cap (\lambda - \varepsilon, \lambda + \varepsilon)$ is the spectrum of $A_n$ on the $m$-dimensional space $\operatorname{ran} P_n$, so it consists of eigenvalues of total multiplicity $m$. Smaller $\varepsilon$ shows that they tend to $\lambda$.
:::

::: check chk:krel-riesz
1. Let $A = \operatorname{diag}(1, 2, 5)$ and $\Gamma$ the circle $|z - 1| = 2$. Compute $P_\Gamma$ from @eq:krel-riesz.
2. Let $A_n = A + \frac1n K$ with $K$ bounded and symmetric. Show that $\lVert (A_n - i)^{-1} - (A - i)^{-1} \rVert \le \frac1n \lVert K \rVert$.
:::
