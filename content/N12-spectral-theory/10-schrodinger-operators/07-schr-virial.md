---
title: The virial theorem
---

Let $U(\theta)$ be the dilation group of @prop:ston-dilation on $L^2(\mathbb{R}^3)$, $(U(\theta) f)(x) = e^{3\theta/2} f(e^\theta x)$, and let $\psi_\theta = U(\theta) \psi$. For a Borel function $G$, $U(\theta) M_G U(\theta)^{-1} = M_{G(e^\theta \cdot)}$, by the computation of part 3 of @prop:ston-dilation. Squeezing a normalized eigenvector $\psi$ of hydrogen by the factor $s = e^\theta$ changes its energy to $E(s) = \langle \psi_\theta, H \psi_\theta \rangle = s^2 T + s \langle \psi, V \psi \rangle$, where $T = \lVert \nabla \psi \rVert^2$ is the kinetic energy. As $\psi$ is an eigenvector, $E$ is stationary at $s = 1$ (@fig:schr-virial).

::: figure fig:schr-virial {fig=n12-schr-virial width=0.95}
The energy $E(s)$ of an eigenvector dilated by the factor $s$. (a) The ground state of hydrogen: $E(s) = \frac{s^2}{4} - \frac{s}{2}$, the kinetic part $\frac{s^2}{4}$ and the potential part $-\frac s2$ dashed, with the minimum $-\frac14$ at $s = 1$. (b) The ground state of the oscillator $-\frac{d^2}{dx^2} + x^2$: $E(s) = \frac{s^2}{2} + \frac{1}{2s^2}$, with the minimum $1$ at $s = 1$.
:::

::: theorem thm:schr-virial (Virial theorem)
Let $V \in C^1(\mathbb{R}^3 \setminus \{0\})$ be real, and suppose that $V$ and $G = x \cdot \nabla V$ both lie in $L^2(\mathbb{R}^3) + L^\infty(\mathbb{R}^3)$. If $\psi \in H^2(\mathbb{R}^3)$ and $(-\Delta + V) \psi = \lambda \psi$, then
$$ 2 \langle \psi, -\Delta \psi \rangle = \langle \psi, (x \cdot \nabla V) \psi \rangle . $$ {#eq:schr-virial}
:::

::: proof
Let $H = -\Delta + V$ on $H^2(\mathbb{R}^3)$, self-adjoint by @thm:krel-kato. By part 3 of @prop:ston-dilation, $H_\theta = U(\theta) H U(\theta)^{-1} = e^{-2\theta} (-\Delta) + M_{V(e^\theta \cdot)}$ on $U(\theta) H^2 = H^2$, it is self-adjoint, and $H_\theta \psi_\theta = \lambda \psi_\theta$. So
$$ \langle \psi_\theta, (H_\theta - H) \psi \rangle = \langle H_\theta \psi_\theta, \psi \rangle - \langle \psi_\theta, H \psi \rangle = \lambda \langle \psi_\theta, \psi \rangle - \lambda \langle \psi_\theta, \psi \rangle = 0 . $$
Here $(H_\theta - H) \psi = (e^{-2\theta} - 1)(-\Delta \psi) + \big( V(e^\theta \cdot) - V \big) \psi$, and for $x \ne 0$
$$ V(e^\theta x) - V(x) = \int_0^\theta \frac{d}{ds} V(e^s x) \, ds = \int_0^\theta G(e^s x) \, ds . $$
Divide by $\theta$ and let $\theta \to 0$. The first term gives $-2 \langle \psi, -\Delta \psi \rangle$, since $\psi_\theta \to \psi$. For the second, $\psi$ is bounded (@lem:krel-sobolev-infinity) and the norms of $G(e^s \cdot)$ in $L^2 + L^\infty$ are bounded for $|s| \le 1$, so Fubini's theorem (@thm:fub-fubini) gives
$$ \frac1\theta \big\langle \psi_\theta, \big( V(e^\theta \cdot) - V \big) \psi \big\rangle = \frac1\theta \int_0^\theta \langle \psi_\theta, G(e^s \cdot) \psi \rangle \, ds = \frac1\theta \int_0^\theta \langle \psi_{\theta - s}, G \psi_{-s} \rangle \, ds , $$
using $M_{G(e^s \cdot)} = U(s) M_G U(-s)$. By part 3 of @prop:ston-dilation, $\Delta U(t) f = e^{2t} U(t) \Delta f$, so $U(t) f \to f$ in $H^2(\mathbb{R}^3)$ as $t \to 0$. By @eq:krel-kato-bound applied to $G$, $G \psi_{-s} \to G \psi$ in $L^2$, and the average tends to $\langle \psi, G \psi \rangle$. So $-2 \langle \psi, -\Delta \psi \rangle + \langle \psi, G \psi \rangle = 0$.
:::

::: corollary cor:schr-no-positive (No nonnegative eigenvalues)
Let $V \in C^1(\mathbb{R}^3 \setminus \{0\})$ be real and homogeneous of degree $-\beta$, $V(tx) = t^{-\beta} V(x)$ for $t > 0$, with $0 < \beta < \frac32$. Then every eigenvalue of $-\Delta + V$ is negative. For an eigenvector $\psi$ with the kinetic energy $T = \langle \psi, -\Delta \psi \rangle$,
$$ \lambda \lVert \psi \rVert^2 = \Big( 1 - \frac2\beta \Big) T , \qquad \langle \psi, V \psi \rangle = -\frac2\beta \, T . $$ {#eq:schr-virial-homogeneous}
:::

::: proof
With $M = \max_{S^2} |V|$, $|V(x)| \le M |x|^{-\beta}$, which is square integrable on $|x| < 1$ as $2\beta < 3$ and bounded on $|x| \ge 1$. Differentiating $V(tx) = t^{-\beta} V(x)$ at $t = 1$ gives $x \cdot \nabla V = -\beta V$, so @thm:schr-virial applies and gives $2T = -\beta \langle \psi, V \psi \rangle$. Then $\lambda \lVert \psi \rVert^2 = T + \langle \psi, V \psi \rangle = (1 - 2/\beta) T$. Finally $T = \int 4\pi^2 |\xi|^2 |\hat\psi(\xi)|^2 \, d\xi > 0$ for $\psi \ne 0$, and $1 - 2/\beta < 0$.
:::

For $\frac32 \le \beta < 2$ the potential is not in $L^2 + L^\infty$, and the corollary needs the form methods of Chapter 7: Hardy's inequality (@thm:krel-hardy) and the KLMN theorem (@thm:krel-klmn) define $-\Delta + V$ as a form sum.

For hydrogen, $\beta = 1$: a normalized eigenvector with the eigenvalue $E$ has $T = -E$ and $\langle \psi, V \psi \rangle = 2E$. For $\psi_{n\ell m}$ this gives the mean value $\langle 1/r \rangle = 1/(2n^2)$, without an integral. Both identities make up the **quantum virial theorem**, the analogue of the virial theorem for the time averages of a classical orbit.

Without scaling there is *Kato's theorem on positive eigenvalues* [@reedsimon1978, Section XIII.13]: if a real $V \in L^2 + L^\infty$ on $\mathbb{R}^3$ is continuous outside a ball and $|x| V(x) \to 0$ as $|x| \to \infty$, then $-\Delta + V$ has no eigenvalues in $(0, \infty)$. The condition cannot be weakened to $|V(x)| \le C/|x|$: von Neumann and Wigner found an oscillating potential of this size with a positive eigenvalue.

::: check chk:schr-virial
1. Check @eq:schr-virial for $\psi = x_3 e^{-|x|/4}$, the eigenvector of @ex:schr-hydrogen-states, by computing $\langle 1/r \rangle$ in it.
2. Why does @cor:schr-no-positive not apply to the oscillator $-\Delta + |x|^2$?
:::
