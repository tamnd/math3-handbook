---
title: Exercises
---

::: exercise exr:schr-commutator {level=1}
Let $Q = x$ and $P = -i \frac{d}{dx}$ on $\mathcal{S}(\mathbb{R})$. Show that $a = (Q + iP)/\sqrt 2$ and $a^* = (Q - iP)/\sqrt 2$ agree with @eq:schr-ladder. Deduce $[a, a^*] = 1$ and $2 a^* a + 1 = P^2 + Q^2$ using only $[Q, P] = i$, without differentiating.
:::

::: exercise exr:schr-phi-two {level=1}
Compute $\varphi_3 = a^* \varphi_2 / \sqrt 3$ from @ex:schr-first-hermite, and compare with @eq:schr-hermite for $H_3 = 8x^3 - 12x$. Check directly that $a \varphi_2 = \sqrt 2 \, \varphi_1$, $H \varphi_2 = 5 \varphi_2$, $\lVert \varphi_2 \rVert = 1$ and $\langle \varphi_0, \varphi_2 \rangle = 0$.
:::

::: exercise exr:schr-planar-degeneracy {level=1}
Find the multiplicity of the eigenvalue $2N + 2$ of $-\Delta + |x|^2$ on $L^2(\mathbb{R}^2)$, and list the eigenvectors $\varphi_{k_1}(x_1) \varphi_{k_2}(x_2)$ for $N = 2$.
:::

::: exercise exr:schr-helium-ion {level=1}
The helium ion He$^+$ has one electron and a nucleus of charge $2$. Show directly, with @eq:schr-product, that $e^{-|x|}$ solves $-\Delta f - 2f/|x| = -f$ on $\mathbb{R}^3 \setminus \{0\}$. Then adapt the substitution in the proof of @prop:schr-ground-state to show $-\Delta - 2/|x| \ge -1$, and compare with the scaling at the end of @sec:schr-hydrogen.
:::

::: exercise exr:schr-mehler-trace {level=2}
Prove @prop:schr-mehler-trace. Use that $e^{-t \bar H}$ is positive with the eigenvalues $e^{-(2n+1)t}$ (@def:cst-trace-class), and compute $\int K_t(x, x) \, dx$ from @eq:schr-mehler.
:::

::: exercise exr:schr-oscillator-n {level=2}
Prove @prop:schr-oscillator-n. Show that the $\varphi_k$ form an orthonormal basis of $L^2(\mathbb{R}^n)$, that the closure of $H$ is the operator $\sum_k (2|k| + n) \langle \varphi_k, \cdot \rangle \varphi_k$ on its natural domain, and count the $k$ with $|k| = N$.
:::

::: exercise exr:schr-heisenberg {level=2}
For a unit vector $f \in \mathcal{S}(\mathbb{R})$ let $\langle x^2 \rangle = \lVert x f \rVert^2$ and $\langle p^2 \rangle = \lVert f' \rVert^2$. Show that in the state $\varphi_n$ both equal $n + \frac12$, by writing $x$ and $\frac{d}{dx}$ with $a$ and $a^*$. Deduce that $\langle x^2 \rangle \langle p^2 \rangle \ge \frac14$ holds in every $\varphi_n$, with equality only for $n = 0$, and compare with @thm:uncp-heisenberg.
:::

::: exercise exr:schr-harmonic-dimension {level=2}
Give a second proof of $\dim h_\ell = 2\ell + 1$. Write $p \in P_\ell$ as $p = \sum_{k=0}^{\ell} x_3^k p_k(x_1, x_2)$ with $p_k$ homogeneous of degree $\ell - k$ in two variables. Show that $\Delta p = 0$ if and only if $(k + 2)(k + 1) p_{k+2} = -(\partial_1^2 + \partial_2^2) p_k$ for all $k$, so that $p$ is determined by the free choice of $p_0$ and $p_1$.
:::

::: exercise exr:schr-ground-state {level=2}
Let $\ell \ge 0$ and $\kappa = 1/(2(\ell + 1))$. For real $u \in C_c^\infty(0, \infty)$ write $u = r^{\ell + 1} e^{-\kappa r} v$, and show that
$$ \int_0^\infty \Big( u'^2 + \Big( \frac{\ell(\ell + 1)}{r^2} - \frac1r \Big) u^2 \Big) \, dr = \int_0^\infty r^{2\ell + 2} e^{-2\kappa r} v'^2 \, dr - \kappa^2 \int_0^\infty u^2 \, dr . $$
Deduce that the bottom of $\tau_\ell$ on these functions is $-1/(4(\ell + 1)^2)$, and use @prop:schr-radial-reduction to give a second proof of the bound of @prop:schr-ground-state for $f$ in the span of the $r^{-1} u(r) Y(\omega)$.
:::

::: exercise exr:schr-laguerre {level=3}
The Laguerre polynomials are $L_k^{(\alpha)}(s) = \sum_{j=0}^{k} (-1)^j \binom{k + \alpha}{k - j} \frac{s^j}{j!}$, and they solve $s y'' + (\alpha + 1 - s) y' + k y = 0$.

1. Show that $v_{n\ell}(r)$ is a multiple of $L_{n - \ell - 1}^{(2\ell + 1)}(r/n)$.
2. Write down $u_{20}$, $u_{21}$, $u_{30}$, $u_{31}$ and $u_{32}$, normalized in $L^2(0, \infty)$, and check $\langle u_{20}, u_{30} \rangle = 0$.
3. Find the zeros of $u_{30}$ and $u_{31}$ in $(0, \infty)$, and compare with @fig:schr-hydrogen.
:::

::: exercise exr:schr-mean-values {level=3}
Let $\ell = n - 1$, so that $u_{n, n-1} = r^n e^{-r/(2n)}$.

1. Compute $\langle r \rangle = n(2n + 1)$ and $\langle 1/r \rangle = 1/(2n^2)$ in this state, and compare the second with @cor:schr-no-positive.
2. Compute $\langle r^2 \rangle$ and show that the relative spread $\sqrt{\langle r^2 \rangle - \langle r \rangle^2} / \langle r \rangle$ tends to $0$ as $n \to \infty$. Classically, which orbit does this state resemble?
:::

::: exercise exr:schr-oscillator-virial {level=3}
The potential $|x|^2$ is not in $L^2 + L^\infty$, so @thm:schr-virial does not apply to $H = -\Delta + |x|^2$ on $L^2(\mathbb{R}^n)$. Let $A = x \cdot \nabla + \frac n2$ on $\mathcal{S}(\mathbb{R}^n)$.

1. Show $[-\Delta, A] = -2\Delta$ and $[|x|^2, A] = -2|x|^2$ on $\mathcal{S}(\mathbb{R}^n)$.
2. Let $\psi$ be an eigenvector of the closure of $H$. Show that $\psi \in \mathcal{S}(\mathbb{R}^n)$ and $\langle \psi, [H, A] \psi \rangle = 0$, and deduce $\lVert \nabla \psi \rVert^2 = \lVert |x| \psi \rVert^2$: the kinetic and potential energies are equal in every eigenstate.
3. Derive the same from the function $E(s) = s^2 T + s^{-2} \langle \psi, |x|^2 \psi \rangle$ of @fig:schr-virial.
:::

::: exercise exr:schr-planar-oscillator {level=3}
Let $H = -\Delta + |x|^2$ on $L^2(\mathbb{R}^2)$, in polar coordinates $x = (r \cos\theta, r \sin\theta)$, where $\Delta = \partial_r^2 + \frac1r \partial_r + \frac{1}{r^2} \partial_\theta^2$.

1. For $m \in \mathbb{Z}$ and $k \ge 0$ show that $f = e^{im\theta} r^{|m|} L_k^{(|m|)}(r^2) e^{-r^2/2}$, with the Laguerre polynomials of @exr:schr-laguerre, satisfies $H f = 2(2k + |m| + 1) f$.
2. Deduce again the multiplicity $N + 1$ of $2N + 2$ (@exr:schr-planar-degeneracy), and find which $m$ occur for each $N$.
3. Show that $-i \partial_\theta$, the angular momentum, commutes with $H$ on $\mathcal{S}(\mathbb{R}^2)$, and that these $f$ are joint eigenvectors.
:::

::: exercise exr:schr-explicit-bound {level=3}
1. Let $V \in L^2(\mathbb{R}^3)$ be real. Use @eq:schr-explicit-bound with $V_2 = 0$ and the best $\alpha$ to show $-\Delta + V \ge -4 \lVert V \rVert_2^4/(27\pi^2)$.
2. Let $V_Z = -Z/|x|$ for $|x| < 1$ and $V_Z = 0$ otherwise. Show that part 1 gives $-\Delta + V_Z \ge -64 Z^4/27$, while $V_Z \ge -Z/|x|$ and @eq:schr-stability give $-\Delta + V_Z \ge -Z^2/4$.
3. For which $Z$ is the bound of part 1 the better one? Explain why it must lose for large $Z$.
:::

::: exercise exr:schr-schrodinger1926a {level=4 source=schrodinger1926a}
Schrödinger [@schrodinger1926a] found the levels of hydrogen by solving the radial equation with Laplace's integrals.

1. Show that a smooth $\psi$ at which $\int (|\nabla \psi|^2 - |\psi|^2/|x|) \, dx$ is stationary under the constraint $\int |\psi|^2 \, dx = 1$, with a Lagrange multiplier $E$, satisfies $-\Delta \psi - \psi/|x| = E \psi$ away from $0$. This is how Schrödinger first wrote his equation.
2. With $z = 2\kappa r$, show that $v$ of Step 2 of the proof of @thm:schr-hydrogen solves Kummer's equation $z w'' + (b - z) w' - a w = 0$ with $b = 2\ell + 2$ and $a = \ell + 1 - 1/(2\kappa)$.
3. Let $0 < a < b$ and $w(z) = \int_0^1 e^{zt} t^{a-1} (1 - t)^{b - a - 1} \, dt$. Show that $w$ solves Kummer's equation, that $w(0) \ne 0$, and that $w(z) e^{-z} z^{b - a} \to \Gamma(b - a)$ as $z \to \infty$.
4. Deduce that for $\kappa > 1/(2\ell + 2)$ the solution $u = C u_0$ of the proof of @thm:schr-hydrogen grows like $e^{\kappa r} r^{-1/(2\kappa)}$, so that no eigenvector with this $\ell$ has the eigenvalue $-\kappa^2$. Restore Schrödinger's physical units and show that the levels are $-m e^4/(2\hbar^2 n^2)$.
:::

::: exercise exr:schr-pauli1926 {level=4 source=pauli1926}
Pauli [@pauli1926] solved hydrogen with the vector of Runge and Lenz, in matrix mechanics, at the same time as Schrödinger. Let $L = x \times p$.

1. Classically, with $H = |p|^2 - 1/|x|$ and Hamilton's equations $\dot x = 2p$, $\dot p = -x/|x|^3$, show that $A = 2 p \times L - x/|x|$ is constant along every orbit, and that $|A|^2 = 4 H |L|^2 + 1$.
2. In quantum mechanics, with $p = -i\nabla$ and $A = p \times L - L \times p - x/|x|$, Pauli found the relations $[H, A_j] = 0$, $A \cdot L = L \cdot A = 0$, $[L_j, A_k] = i \epsilon_{jkl} A_l$, $[A_j, A_k] = -4i H \epsilon_{jkl} L_l$ and $|A|^2 = 4H(|L|^2 + 1) + 1$. Take them as given. On an eigenspace of $H$ with the eigenvalue $E < 0$ let $M = A/(2\sqrt{-E})$, $K = (L + M)/2$ and $N = (L - M)/2$. Show that $K$ and $N$ satisfy the commutation relations of angular momentum, commute with each other, and have $|K|^2 = |N|^2$ and $4|K|^2 + 1 = -1/(4E)$.
3. Use that $|K|^2 = j(j + 1)$ with $2j \in \{0, 1, 2, \ldots\}$ on an irreducible space of dimension $2j + 1$ to get $E = -1/(4n^2)$ with $n = 2j + 1$. If the eigenspace is irreducible for $K$ and $N$ together, show that its dimension is $n^2$, and that $L = K + N$ splits it into the values $\ell = 0, \ldots, n - 1$, as in @thm:schr-hydrogen.
:::

::: exercise exr:schr-compute-radial {level=2 compute=true}
With `RadialEigenvalues` of `examples/N12/schrodinger`, compute the four lowest eigenvalues of the radial operators for $\ell = 0, 1, 2, 3$ on $(0, 200)$ with the step $0.01$, and compare them with $-1/(4n^2)$, $n = k + \ell + 1$. Which values are off by more than $10^{-6}$, and why? How large must $R$ be for the level $n = 7$?
:::

::: exercise exr:schr-lean-hermite {level=2 lean=true}
Mathlib's `Polynomial.hermite n` is the probabilists' Hermite polynomial $He_n$, with $He_{n+1} = x He_n - He_n'$ (`Polynomial.hermite_succ`). Prove in Lean with Mathlib that `hermite 3 = X ^ 3 - 3 * X` over $\mathbb{Z}$. Then show by hand that $H_n(x) = 2^{n/2} He_n(\sqrt2 \, x)$ for $n = 3$, with $H_3 = 8x^3 - 12x$.
:::

## Talk about it

- The oscillator and hydrogen are solved exactly, and almost nothing else is. What makes them special: the ladder, the hidden symmetry of @exr:schr-pauli1926, or something else?
- The spectrum of hydrogen came from the lines of a spectroscope, long before the operator. Which parts of @thm:schr-hydrogen does an experiment see, and which does it not, such as the multiplicity $n^2$?
- Project: change `RadialMatrix` to compute the levels of the screened potential $-e^{-r/D}/r$ for $D = 10, 20, 50$, and watch the levels with large $n$ leave the spectrum as $D$ decreases. Compare with @thm:mmax-coulomb-infinite, which needs the slow decay of $-1/r$.
