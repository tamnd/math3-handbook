---
title: The limit
---

For each $N \ge 1$ we have an approximate orbit $x_N$ with $\beta \le \Phi(x_N) \le \pi\rho^2$. This section lets $N$ go to infinity. The loops $x_N$ have a limit, the limit is an orbit of $K$, and its action is still at least $\beta$. Then the milestone of this volume is proved.

## Bounds that do not depend on $N$

::: lemma lem:nsqz-uniform (Uniform bounds) {lean="none: depends on the critical points of the finite-dimensional problems"}
Let $B_1 = \bigl(1 + 2(\pi + \varepsilon)/\kappa\bigr)B_0$. For all $N \ge 1$ and all real $s$ and $t$
$$ \lVert x_N \rVert_2 \le \frac{B_0}\kappa , \qquad \lVert x_N' \rVert_2 \le B_1 , \qquad |x_N(t)| \le \frac{B_0}\kappa + B_1 , \qquad |x_N(t) - x_N(s)| \le B_1|t - s|^{1/2} . $$ {#eq:nsqz-uniform}
:::

::: proof
The first bound is part of @lem:nsqz-gap. By @eq:nsqz-approximate we have $ix_N' = P_N(\nabla K(x_N))$, and $P_N$ does not make the norm $\lVert \cdot \rVert_2$ larger. By part 4 of @lem:nsqz-bounds, $|\nabla K(z)| \le 2(\pi + \varepsilon)|z| + B_0$. So
$$ \lVert x_N' \rVert_2 \le \lVert \nabla K(x_N) \rVert_2 \le 2(\pi + \varepsilon)\lVert x_N \rVert_2 + B_0 \le B_1 . $$
For $s < t \le s + 1$ the Cauchy-Schwarz inequality gives
$$ |x_N(t) - x_N(s)| \le \int_s^t|x_N'| \le (t - s)^{1/2}\lVert x_N' \rVert_2 \le B_1(t - s)^{1/2} . $$
If $t - s > 1$, we move $s$ by an integer. Finally, some time $t_0$ has $|x_N(t_0)| \le \lVert x_N \rVert_2$, and each $t$ has a distance of at most $1$ from some $t_0 + j$ with an integer $j$. This gives the third bound.
:::

We use the norm $\lVert x_N' \rVert_2$ and not the maximum of $|x_N'|$. A projection $P_N$ can make the maximum of a continuous function larger, by a factor that grows with $N$. For the norm $\lVert \cdot \rVert_2$ this does not happen, and the bound of the order $\frac12$ in @eq:nsqz-uniform is enough.

## The limit is an orbit

::: proposition prop:nsqz-limit (Convergence) {lean="none: depends on the critical points of the finite-dimensional problems"}
A subsequence of $(x_N)$ converges uniformly to a smooth loop $x$ with $x' = X_K(x)$ and $\Phi(x) \ge \beta$.
:::

::: proof
*A uniform limit.* By @lem:nsqz-uniform the $2n$ real coordinates of the $x_N$ are bounded and equicontinuous on $[0, 1]$. By @thm:asc-arzela-ascoli, applied to one coordinate after the other, a subsequence converges uniformly to a continuous $x$. Since $x_N(0) = x_N(1)$, $x$ is a loop. From now on $N$ runs through this subsequence.

*The right side.* Put $g_N = \nabla K(x_N)$ and $g = \nabla K(x)$. All loops have their values in one ball, and $\nabla K$ is uniformly continuous there. So $g_N \to g$ uniformly. We claim that $\lVert P_Ng_N - g \rVert_2 \to 0$. We have
$$ \lVert P_Ng_N - g \rVert_2 \le \lVert P_N(g_N - g) \rVert_2 + \lVert P_Ng - g \rVert_2 \le \lVert g_N - g \rVert_2 + \lVert P_Ng - g \rVert_2 . $$ {#eq:nsqz-projection-limit}
The first term goes to $0$. For the second one let $\eta > 0$. By @cor:sw-trigonometric, applied to each complex coordinate of $g(\frac\theta{2\pi})$, there is a trigonometric sum $w \in E_{N_0}$ with $\lVert g - w \rVert_2 < \eta$. For $N \ge N_0$ we have $P_Nw = w$. So $g - P_Ng$ is the part of $g - w$ that is orthogonal to $E_N$, and its norm is less than $\eta$.

*The equation.* We integrate @eq:nsqz-approximate:
$$ x_N(t) = x_N(0) - i\int_0^t(P_Ng_N)(s)\,ds . $$ {#eq:nsqz-integrated}
For $0 \le t \le 1$ the integrals of $P_Ng_N$ and $g$ differ by at most $\lVert P_Ng_N - g \rVert_2$. So in the limit $x(t) = x(0) - i\int_0^t\nabla K(x(s))\,ds$. Hence $x$ is differentiable, and $x' = -i\nabla K(x) = X_K(x)$. If $x$ is of class $C^k$, then the right side is of class $C^k$, and $x$ is of class $C^{k + 1}$. So $x$ is smooth.

*The action.* By @lem:nsqz-action and @eq:nsqz-approximate
$$ \Phi(x_N) = \frac12\int\langle P_Ng_N, x_N\rangle\,dt - \int K(x_N)\,dt . $$ {#eq:nsqz-action-limit}
Here $P_Ng_N \to g$ in the norm $\lVert \cdot \rVert_2$, and $x_N \to x$ uniformly. So the right side converges to $\frac12\int\langle g, x\rangle - \int K(x)$. Since $g = ix'$, this is $\Phi(x)$. All values $\Phi(x_N)$ are at least $\beta$, so $\Phi(x) \ge \beta$.
:::

## The end of the proof

::: proof (Proof of @thm:nsqz-periodic)
Let $n$, $m$ and $H$ be as in the theorem. We make the choices in the order of the list in @sec:nsqz-extension. The first of them replaces $H$ by $H \circ \psi$, which is enough. By @prop:nsqz-critical-points there are critical points $x_N$ for all $N \ge 1$. By @prop:nsqz-limit there is a smooth loop $x$ with $x' = X_K(x)$ and $\Phi(x) \ge \beta > 0$. By @cor:nsqz-enough the loop $x$, run backwards, is an orbit of $H$ with the period $1$ that is not constant.
:::

::: proof (Proof of @thm:nsqz-gromov)
@thm:nsqz-periodic holds for all $n \ge 1$. By @prop:nsqz-periodic-implies the non-squeezing theorem holds for all $n \ge 1$.
:::

This proof uses nothing from @sec:nsqz-curves and nothing from Chapter 9. Its tools are the flow of a differential equation, Fourier sums, the theorem of Arzelà and Ascoli and the degree.

## Looking back

Each hypothesis of @thm:nsqz-periodic has its place in the proof.

- *The support lies in $Z(1)$.* So it fits into the ellipsoid $\{ q < 1 \}$, whose shortest axis has the area $\pi$. The large axes have the weights $M^{-2}$. For a long support they make $\rho$ larger and $\kappa$ smaller. They change neither $\beta$ nor the condition $m > \pi$.
- *The maximum is larger than $\pi$.* So $K$ can grow faster than $\pi q$ outside, and $\Phi$ is at most $0$ on the far part of $\partial\Sigma_N$.
- *$H = m$ near a point.* So $K$ vanishes near $0$, and the quadratic part wins on the small sphere $\Gamma_N$.
- *$0 \le H \le m$.* So $0 \le K$, and $K \le C|z|^4$ for all $z$.

The proof finds an orbit and does not tell where it is. For one function in the plane, @exr:nsqz-compute finds it by a computer in $E_8$. The critical value there is $.6069$, and the orbit is close to a circle of the radius $.46$.

Take the supremum of all $m$ for which a function on an open set, as in the theorem, has no fast orbit. This is a new number that belongs to the set. For the ball and for the cylinder of the radius $1$ it is $\pi$. Chapter 11 makes this number into a definition.

::: check chk:nsqz-limit
1. Which bound in @eq:nsqz-uniform shows that the family $(x_N)$ is equicontinuous?
2. Why does $\Phi(x_N) \to \Phi(x)$ not follow from the uniform convergence $x_N \to x$ without the equation?
3. At which place does the proof use that no $x_N$ has a small action?
:::
