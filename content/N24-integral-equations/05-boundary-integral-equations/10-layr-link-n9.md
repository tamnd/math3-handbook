---
title: "Link: potential theory and waves"
---

Here are three places where the layer potentials meet other parts of the theory of partial differential equations. Nothing later depends on them.

## Green's function {#sec:layr-link-green link=N9}

N9 solves the Dirichlet problem with the Green's function $G(x, y) = \Phi(y - x) - h_x(y)$ of @def:pgn-green. For fixed $x \in \Omega$ the function $h_x$ is harmonic in $\Omega$ with the values $\Phi(\cdot - x)$ on the boundary. For a ball there is a formula. For other regions we have an integral equation now, and with it a program: solve $(K - \frac12)\varphi = \Phi(\cdot - x)$ and put $h_x = D\varphi$.

A single layer says more. Let $k_x(y) = \frac{\partial \Phi(x - y)}{\partial n(y)}$ for $y \in \Gamma$, and let $\omega_x \in C(\Gamma)$ be the solution of
$$ \big( K' - \tfrac12 \big) \, \omega_x = k_x . $$ {#eq:layr-link-sweep}
Let $v = S_0\omega_x - \Phi(\cdot - x)$. By @eq:layr-single-jump the outer normal derivative of $v$ is 0. The integral of @eq:layr-link-sweep over $\Gamma$ gives $-\int_\Gamma \omega_x \, ds = -1$. So $\omega_x$ has the total charge 1, and $v$ tends to 0 at infinity. By @lem:layr-parallel $v = 0$ in $\Omega'$. This means that the charge $\omega_x$ on $\Gamma$ has the same potential outside as a unit charge at $x$. On $\Gamma$ we have $S_0\omega_x = \Phi(\cdot - x)$ too, so $h_x = S_0\omega_x$ in $\Omega$. The solution for the boundary values $f$ is
$$ u(x) = \int_\Gamma k_x \, \big( K - \tfrac12 \big)^{-1} f \, ds = \int_\Gamma \omega_x \, f \, ds , $$
since $K'$ is the transposed operator of $K$. So $\omega_x$ is for $\Omega$ what the kernel of Poisson is for a disc. The measure $\omega_x \, ds$ is the [harmonic measure]{.idx} of $\Omega$ as seen from $x$.

The equilibrium density has the same meaning for the outside. By @eq:layr-exterior-limit the bounded solution outside has the value $\int_\Gamma f \psi_0 \, ds$ at infinity. So $\psi_0 \, ds$ is the harmonic measure of $\Omega'$ as seen from infinity.

## Perron's method {#sec:layr-link-perron link=N9}

N9 has another existence theorem. Perron's method builds the solution as the supremum of all subharmonic functions below the data (@thm:pgn-perron). By @thm:pgn-regular it has the right boundary values if there is a ball outside $\Omega$ at each boundary point. By part 4 of @lem:layr-tube a curve of class $C^2$ has such discs on both sides. So for our regions both theorems hold.

They give different things. Perron's method needs no normal vector and no connected complement, and with a barrier it works for many regions with corners and holes. But a supremum of a large family is no method of computation. The integral equation needs a boundary with a curvature. In return it gives a formula for the solution, a linear system of small size, the outer problem with the same matrix, and the Neumann problem. For regions with a very irregular boundary there is no normal vector at all, but Perron's solution exists, and so does the harmonic measure. The planned volume Harmonic Measure and Rectifiability asks when this measure still has a density with respect to the length.

N9 also computes with charges that lie outside the region (@alg:pgn-charges). The columns of its matrix are nearly dependent. The matrix of @alg:layr-dirichlet is close to an operator of the second kind that has a bounded inverse. Both methods lose their accuracy near the boundary for the same reason, a kernel with a narrow peak (@pit:pgn-near-boundary).

## Waves and false resonances {#sec:layr-link-waves link=N11}

A wave of one frequency in $\mathbb{R}^3$ satisfies the Helmholtz equation $-\Delta u - k^2 u = 0$ with a number $k > 0$ (@def:pfs-helmholtz). Its outgoing fundamental solution is $E_k(x) = \frac{e^{ik|x|}}{4\pi|x|}$ (@prop:pfs-helmholtz). The gradient of $E_k(x) - \frac{1}{4\pi|x|}$ is bounded. So the potentials $S_k$ and $D_k$ with $E_k$ in the place of $\Phi$ have the same jumps as in @thm:layr-surface. If a wave meets a body $\Omega$, one has to solve the Dirichlet problem outside, with an outgoing solution. It has exactly one solution for each $k > 0$. With $u = D_k\varphi$ the equation is
$$ \big( K_k + \tfrac12 \big) \varphi = f . $$ {#eq:layr-link-helmholtz}

This equation fails for some $k$. By @prop:eei-neumann there are infinitely many numbers $\mu = k^2 > 0$ and functions $w \ne 0$ in $\Omega$ with $-\Delta w = k^2 w$ and $\partial_n w = 0$ on $\Gamma$. Let $\Gamma$ be so smooth that $w$ is of class $C^1$ up to $\Gamma$. Green's representation holds for $w$ with $E_k$, since its proof uses only that both functions satisfy the same equation. So $D_kw = -w$ in $\Omega$ and $D_kw = 0$ in $\Omega'$. The second statement and the jump relation say that $\varphi = w|_\Gamma$ solves @eq:layr-link-helmholtz with $f = 0$. And $\varphi$ is not 0, since otherwise $w = -D_k\varphi = 0$.

So at the frequencies of the *inner* Neumann problem the equation of the *outer* Dirichlet problem breaks down, although the outer problem has no resonance there. These are the [false resonances]{.idx}. For the unit ball the functions $w = \frac{\sin k|x|}{|x|}$ with $\tan k = k$ give some of them, and the smallest of these $k$ is $4.4934$. For $k$ near such a number a program has a matrix that is nearly singular.

Brakhage and Werner found a remedy in 1965 [@brakhagewerner1965]. They take a sum of both potentials, $u = D_k\varphi - i\eta \, S_k\varphi$ with a real number $\eta \ne 0$. The equation is then
$$ \big( K_k + \tfrac12 - i\eta \, S_k \big) \varphi = f , $$
and it has exactly one solution for each $k > 0$. In @thm:layr-exterior we had a small case of the same difficulty. There $K + \frac12$ has the null space of the constants, which come from the inner Neumann problem with $\mu = 0$, and one more term repairs it. The planned volume Electromagnetic Waves and Photonics treats Maxwell's equations, where the same difficulty comes back.
