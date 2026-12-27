---
title: The Neumann problem and the outside
---

In the Neumann problem the flow through the edge is given: find $u$, harmonic in $\Omega$, with $\partial_n^{\mathrm{in}} u = g$. Two facts are known before any computation. By @eq:layr-energy-inside a solution exists only if $\int_\Gamma g \, ds = 0$: in a steady flow without sources as much goes in as goes out. And with $u$ also $u + c$ is a solution for each constant $c$.

A single layer potential fits this problem, since its normal derivative is known. By @eq:layr-single-jump $u = S_0\psi$ is a solution if
$$ \big( K' + \tfrac12 \big) \psi = g . $$ {#eq:layr-neumann}
Now the equation with $g = 0$ has a solution that is not 0. Indeed $(K + \frac12) 1 = 0$ by Gauss's lemma, and $K + \frac12$ and $K' + \frac12$ have null spaces of the same dimension.

::: theorem thm:layr-neumann (The Neumann problem) {lean="none: the library has no layer potentials and no integral equations on a curve"}
1. The solutions $\varphi \in C(\Gamma)$ of $(K + \frac12)\varphi = 0$ are the constants. The solutions $\psi \in C(\Gamma)$ of $(K' + \frac12)\psi = 0$ are the multiples of one function $\psi_0$ with $\int_\Gamma \psi_0 \, ds = 1$.
2. For $g \in C(\Gamma)$ the equation $(K' + \frac12)\psi = g$ has a solution if and only if $\int_\Gamma g \, ds = 0$. Then exactly one solution has $\int_\Gamma \psi \, ds = 0$.
3. Let $g \in C(\Gamma)$. There is a harmonic function $u$ in $\Omega$ with the normal derivative $\partial_n^{\mathrm{in}} u = g$ if and only if $\int_\Gamma g \, ds = 0$. Then the functions $S_0\psi + c$ are all the solutions, where $\psi$ is one solution of $(K' + \frac12)\psi = g$ and $c$ is a constant.
:::

::: proof
*Part 1.* Let $(K' + \frac12)\psi = 0$ and $\int_\Gamma \psi \, ds = 0$. We show that $\psi = 0$. The potential $v = S_0\psi$ has $\partial_n^{\mathrm{in}} v = K'\psi + \frac12 \psi = 0$. By part 1 of @lem:layr-parallel $v$ is a constant $c$ in $\Omega$, and by continuity also on $\Gamma$. From outside $\partial_n^{\mathrm{ex}} v = K'\psi - \frac12 \psi = - \psi$. The total charge is 0, so part 2 of @lem:layr-parallel says that
$$ \int_{\Omega'} |\nabla v|^2 \, dx = \int_\Gamma \bar v \, \psi \, ds = \bar c \int_\Gamma \psi \, ds = 0 . $$
So $v$ is constant in $\Omega'$, and $\psi = - \partial_n^{\mathrm{ex}} v = 0$.

Hence the linear map $\psi \mapsto \int_\Gamma \psi \, ds$ is one to one on the null space of $K' + \frac12$, and this space has at most the dimension 1. The null space of $K + \frac12$ contains the constants. By @thm:fdet-alternative for the kernel $-2k$ the two dimensions are equal. So both are 1. The null space of $K' + \frac12$ has a function that is not 0, and its integral is not 0. We divide by the integral and get $\psi_0$.

*Part 2.* The equation is $\psi + 2K'\psi = 2g$. By part 2 of @thm:fdet-alternative it is solvable if and only if $\int_\Gamma g \varphi \, ds = 0$ for all $\varphi$ with $\varphi + 2K\varphi = 0$, so for constant $\varphi$. Two solutions differ by a multiple of $\psi_0$. If $\psi$ is one of them, then $\psi - (\int_\Gamma \psi \, ds) \, \psi_0$ is the only one with the integral 0.

*Part 3.* If there is a solution $u$, then $\int_\Gamma g \, ds = 0$ by @eq:layr-energy-inside. Conversely let $\int_\Gamma g \, ds = 0$, and let $\psi$ be as in part 2. Then $S_0\psi$ is a solution by @eq:layr-single-jump. The difference $v$ of two solutions has $\partial_n^{\mathrm{in}} v = 0$, so it is constant by @lem:layr-parallel.
:::

In a program the matrix of $K' + \frac12$ is nearly singular, since the operator has a null space. We add the number $\int_\Gamma \psi \, ds$ to the left side: the equation
$$ \big( K' + \tfrac12 \big) \psi + \int_\Gamma \psi \, ds = g $$ {#eq:layr-neumann-program}
has exactly one solution for each $g$. To see this, integrate over $\Gamma$. By @eq:layr-adjoint-charge the first term gives 0, so $|\Gamma| \int_\Gamma \psi \, ds = \int_\Gamma g \, ds$. For $g = 0$ the integral of $\psi$ is 0, and then $\psi = 0$ by part 2 of the theorem. Now use part 3 of @thm:fdet-alternative for the kernel $-2k(y, x) - 2$. If $\int_\Gamma g \, ds = 0$, then the solution is the one with $\int_\Gamma \psi \, ds = 0$. For $e^{x_1} \cos x_2$ on our ellipse, with the exact normal derivative as $g$, the program with 64 nodes finds $S_0\psi(x) = e^{x_1} \cos x_2 - 1.90291$ at $x = (.5, .3)$, and the error is less than $10^{-11}$. We come back to the constant in @sec:layr-neumann-poincare.

## The Dirichlet problem outside

Outside a curve the Dirichlet problem needs a condition at infinity. Outside the unit circle, $\log|x|$ and 0 have the same boundary values. We ask for a bounded solution. The function $D\varphi$ is bounded there, but it tends to 0 at infinity, and this is too much: for $f = 1$ the solution is 1. So we add a constant, and we take the total $\int_\Gamma \varphi \, ds$ for it.

::: theorem thm:layr-exterior (The Dirichlet problem outside) {lean="none: the library has no layer potentials and no integral equations on a curve"}
Let $f \in C(\Gamma)$. The equation
$$ \big( K + \tfrac12 \big) \varphi + \int_\Gamma \varphi \, ds = f $$ {#eq:layr-exterior}
has exactly one solution $\varphi \in C(\Gamma)$. The function
$$ u = D\varphi + \int_\Gamma \varphi \, ds \text{ in } \Omega' , \qquad u = f \text{ on } \Gamma , $$
is the only bounded continuous function on $\Omega' \cup \Gamma$ that is harmonic in $\Omega'$ and equal to $f$ on $\Gamma$. It has a limit at infinity, and
$$ \lim_{|x| \to \infty} u(x) = \int_\Gamma \varphi \, ds = \int_\Gamma f \psi_0 \, ds . $$ {#eq:layr-exterior-limit}
:::

::: proof
*The equation.* Let $\varphi$ be a solution. We multiply @eq:layr-exterior by $\psi_0$ and integrate. By @eq:layr-pairing the first term gives $\int_\Gamma \varphi \, (K' + \frac12)\psi_0 \, ds = 0$. So $\int_\Gamma \varphi \, ds = \int_\Gamma f \psi_0 \, ds$. For $f = 0$ it follows that $\int_\Gamma \varphi \, ds = 0$ and $(K + \frac12)\varphi = 0$. Then $\varphi$ is constant by part 1 of @thm:layr-neumann, and it is 0. The equation has the form $\varphi - L\varphi = 2f$, where $L$ has the continuous kernel $-2k(x, y) - 2$. By part 3 of @thm:fdet-alternative there is exactly one solution for each $f$.

*The function.* By @thm:layr-double-jump $u$ is continuous on $\Omega' \cup \Gamma$, and it is harmonic in $\Omega'$. By @eq:layr-double-decay it is bounded and has the limit $\int_\Gamma \varphi \, ds$ at infinity.

*Uniqueness.* Let $w$ be the difference of two bounded solutions, $|w| \le M$. We can suppose that $w$ is real. Choose a closed disc $\{ |x - z| \le \rho \}$ in $\Omega$. For $\varepsilon > 0$ let
$$ h(x) = w(x) - \varepsilon \log \frac{|x - z|}{\rho} , \qquad x \in \Omega' \cup \Gamma . $$
This function is harmonic in $\Omega'$ and at most 0 on $\Gamma$. If $R$ is large, it is also at most 0 on the circle $|x - z| = R$, since $w \le M$ and the logarithm tends to infinity. By @thm:harm-maximum, used on each connected part of the points of $\Omega'$ in this circle, $h \le 0$ there. This is true for all large $R$, so $w(x) \le \varepsilon \log \frac{|x - z|}{\rho}$ in $\Omega'$. As $\varepsilon \to 0$ we get $w \le 0$. The same proof for $-w$ gives $w = 0$.
:::

::: example ex:layr-exterior-ellipse (An outer problem)
Let $\Gamma$ be the ellipse with the half axes 2 and 1, and let $f(x) = x_1^2$. The program with 64 nodes finds the limit 2 at infinity, $u(3, 0) = 2.60612$ and $u(3, 2) = 2.09983$. A formula checks this. For $\zeta \in \mathbb{C}$ with $|\zeta| \ge 1$ put $x_1 + i x_2 = \frac12 \big( 3\zeta + \frac1\zeta \big)$. For $\zeta = e^{it}$ this is the point $(2 \cos t, \sin t)$, and there $f = 4 \cos^2 t = 2 + 2 \cos 2t$. So $u = 2 + 2 \operatorname{Re} \zeta^{-2}$. The point $(3, 0)$ has $\zeta = 1 + \sqrt{2/3}$, and $u = 2 + 2 \zeta^{-2} = 2.60612$.
:::

## The Neumann problem outside

One of the four problems remains. Step 1 to step 3 in the proof of @thm:layr-dirichlet have already solved it.

::: proposition prop:layr-outer-neumann (The Neumann problem outside) {lean="none: the library has no layer potentials and no integral equations on a curve"}
Let $g \in C(\Gamma)$.

1. The equation $(K' - \frac12)\psi = g$ has exactly one solution $\psi \in C(\Gamma)$. The function $u = S_0\psi$ is harmonic in $\Omega'$ with $\partial_n^{\mathrm{ex}} u = g$, and
$$ \int_\Gamma \psi \, ds = - \int_\Gamma g \, ds , \qquad u(x) = \frac{1}{2\pi} \Big( \int_\Gamma g \, ds \Big) \log|x| + O \Big( \frac{1}{|x|} \Big) . $$ {#eq:layr-outer-flux}
2. There is a bounded harmonic function in $\Omega'$ with the outer normal derivative $g$ if and only if $\int_\Gamma g \, ds = 0$. Two such functions differ by a constant.
:::

::: proof
*Part 1.* We have seen that $\psi = 2K'\psi$ has only the solution 0. So @thm:fdet-alternative gives exactly one solution $\psi$ of $\psi - 2K'\psi = -2g$. The normal derivative is @eq:layr-single-jump. We integrate the equation over $\Gamma$ with @eq:layr-adjoint-charge and find $-\int_\Gamma \psi \, ds = \int_\Gamma g \, ds$. Then @eq:layr-single-infinity gives the last formula.

*Part 2.* If $\int_\Gamma g \, ds = 0$, then $S_0\psi$ is bounded in $\Omega'$. Conversely let $v$ be bounded with $\partial_n^{\mathrm{ex}} v = g$. By @thm:layr-exterior for the boundary values of $v$ there are $\varphi$ and a constant $c$ with $v = D\varphi + c$. So $v - c$ satisfies the bounds at infinity in part 2 of @lem:layr-parallel, by @eq:layr-double-decay. The second formula of that lemma says that $\int_\Gamma g \, ds = 0$. If $v$ is the difference of two solutions, then $g = 0$, and the first formula says that $v - c$ is constant.
:::

@fig:layr-diagram and the table collect the results. The four operators are two pairs of transposed operators, and each pair takes one problem from inside and one from outside.

::: figure fig:layr-diagram {fig=n24-layr-diagram width=0.9}
Four problems and four operators. A horizontal line joins two transposed operators. They have null spaces of the same dimension: 0 in the first row and 1 in the second row.
:::

| problem | solution | equation | condition |
| --- | --- | --- | --- |
| Dirichlet inside | $D\varphi$ | $(K - \frac12)\varphi = f$ | none |
| Neumann outside | $S_0\psi$ | $(K' - \frac12)\psi = g$ | none, bounded if $\int g = 0$ |
| Neumann inside | $S_0\psi + c$ | $(K' + \frac12)\psi = g$ | $\int g = 0$ |
| Dirichlet outside | $D\varphi + \int\varphi$ | $(K + \frac12)\varphi + \int\varphi = f$ | none |

::: check chk:layr-neumann
1. Let $\Gamma$ be the unit circle and $g = \cos\theta$. Find the solution $\psi$ of $(K' + \frac12)\psi = g$ with the integral 0, and all solutions of the inner Neumann problem.
2. Let $\Gamma$ be the unit circle and $f = 1 + \cos\theta$. Guess the bounded solution outside. What is its limit at infinity?
3. Let $\Gamma$ be the unit circle and $g = 1$. Solve $(K' - \frac12)\psi = g$. What is $S_0\psi$ outside?
:::
