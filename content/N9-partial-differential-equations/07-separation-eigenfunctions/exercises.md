---
title: Exercises
---

::: exercise exr:psv-rod-two {level=1}
Solve the heat equation on the rod $0 < x < \pi$ with ends at $0$ and the start $\sin x + 3 \sin 2x$. At which time is the size of the second wave $1$ percent of the size of the first?
:::

::: exercise exr:psv-square-five {level=1}
Find the first five different eigenvalues of the unit square and the multiplicity of each. Use @eq:psv-box.
:::

::: exercise exr:psv-disc-data {level=1}
Find the harmonic function in the unit disc with the boundary values $\cos^2\theta$, as a polynomial in $x$ and $y$. Then write the solution for a continuous $g(\theta)$ as a series in $r^m \cos m\theta$ and $r^m \sin m\theta$. Why does it converge for $r < 1$?
:::

::: exercise exr:psv-p2 {level=1}
Write $r^2 P_2(\cos\theta)$ and $r^3 P_3(\cos\theta)$ as polynomials in $x$, $y$, $z$, where $z = r\cos\theta$. Check that the first one is harmonic. Which harmonic function in the unit ball has the boundary values $z^2$?
:::

::: exercise exr:psv-insulated {level=2}
A rod $0 < x < L$ has insulated ends, $u_x = 0$. Let $g$ be continuous on $[0, L]$. Solve the heat equation by a cosine series, and prove that $u$ is continuous up to $t = 0$. Instead of the maximum principle use that $K_t * G$ is bounded by $\max |G|$, where $K_t$ is the heat kernel @eq:pht-kernel. Show that $u$ tends to the mean of $g$, and give the rate.
:::

::: exercise exr:psv-rectangle-ab {level=2}
Let $a \ge b$. Find the eigenvalues of the rectangle $(0, a) \times (0, b)$. Which rectangle of area $1$ has the smallest $\lambda_1$? For which $a$ and $b$ is $\lambda_2$ double? Which product belongs to $\lambda_3$ if $a > b$?
:::

::: exercise exr:psv-ball {level=2}
Show that $\frac{\sin \pi r}{r}$, with the value $\pi$ at $0$, is an eigenfunction of the unit ball in $\mathbb{R}^3$ for the eigenvalue $\pi^2$. Why is $\lambda_1 = \pi^2$?
:::

::: exercise exr:psv-plucked {level=2}
A string of length $L$ is pulled at its middle to the height $h$ and let go. So $g(x) = \frac{2h}{L} \min(x, L - x)$, and the speed at the start is $0$. Find the series. Show that it converges uniformly and that @eq:psv-dalembert holds. Where is $u$ not differentiable? In which sense does $u$ solve the wave equation?
:::

::: exercise exr:psv-trial-square {level=2}
Use $x(1 - x)y(1 - y)$ as a trial function on the unit square. Compare the bound with $\lambda_1$. Which bound for $\pi$ follows?
:::

::: exercise exr:psv-poincare {level=3}
Prove @prop:psv-poincare. Begin with a test function on one line across the space between the planes, and use its sine series. For the last claim let $(u_j)$ be a Cauchy sequence for the norm $D(u, u)^{1/2}$.
:::

::: exercise exr:psv-dimension {level=3}
Prove @prop:psv-dimension. For polynomials $p$ and $q$ with real coefficients let $p(\partial)$ be the differential operator with $\partial_i$ in place of $x_i$, and let $[p, q] = (p(\partial) q)(0)$. Show that this is an inner product on $\mathcal{P}_l$ and that $[r^2 s, q] = [s, \Delta q]$. For part 3 use Green's second identity in the unit ball.
:::

::: exercise exr:psv-addition {level=3}
Let $Y_1, \dots, Y_{2l+1}$ be an orthonormal basis of the spherical harmonics of degree $l$. The addition theorem says that for $\omega, y \in S$
$$ \sum_{j=1}^{2l+1} Y_j(\omega) Y_j(y) = \frac{2l+1}{4\pi} P_l(\omega \cdot y) . $$
Check it for $l = 1$ by a direct computation. Then prove it for all $l$.
:::

::: exercise exr:psv-monotone {level=3}
Prove @cor:psv-monotone. For insulated sides the eigenvalues of a rectangle belong to the products of cosines in @prop:psv-rectangle, and the lowest one is $0$. Find a rectangle inside the unit square whose second eigenvalue with insulated sides is smaller than that of the square.
:::

::: exercise exr:psv-neumann-cube {level=3}
The function $N_1$ of @lem:psv-cube counts the eigenvalues of a cube with insulated sides.

1. Show that $N_0$ and $N_1$ obey the same law @eq:psv-weyl.
2. Let $n = 2$. Show that $N_1 - N_0 = 2\lfloor R \rfloor + 1$, and express the number $L(R)$ of all $m \in \mathbb{Z}^2$ with $|m| \le R$ by $N_0$ and $\lfloor R \rfloor$.
3. It is known that $L(R) = \pi R^2 + o(R)$. Find the second term of $N_0$ and of $N_1$ for a square, and compare the signs.
:::

::: exercise exr:psv-weyl-courant {level=4 source=weyl1912}
Weyl worked with integral operators, and Courant with the min-max formula [@courant1920]. For a compact self-adjoint operator $T$ let $\mu_1(T) \ge \mu_2(T) \ge \cdots$ be its positive eigenvalues with repetition, followed by zeros if there are only finitely many.

1. Prove Weyl's inequality $\mu_{i+j-1}(T_1 + T_2) \le \mu_i(T_1) + \mu_j(T_2)$ for $i, j \ge 1$.
2. Let $k \mu_k(T_1) \to A$, $k \mu_k(T_2) \to 0$ and $k \mu_k(-T_2) \to 0$ as $k \to \infty$. Show that $k \mu_k(T_1 + T_2) \to A$. So a small change of the operator does not change the law.
3. Let $U \subset \mathbb{R}^2$ be bounded and open. For $0 < \rho \le 1$ let the area of the set of the points at a distance of at most $\rho$ from $\partial U$ be at most $C_0 \rho$. Prove an error bound of the kind that Courant found,
$$ \Big| N(\lambda) - \frac{|U| \lambda}{4\pi} \Big| \le C \sqrt\lambda \log \lambda \qquad (\lambda \ge 2) . $$
Use large squares far from $\partial U$ and small ones near it, with the sides $1, \frac12, \frac14, \dots$ down to about $\frac{1}{\sqrt\lambda}$.
:::

::: exercise exr:psv-isospectral {level=4 source=gordonwebbwolpert1992}
Gordon, Webb and Wolpert found two plane regions that are not congruent and have the same eigenvalues. This is a proof by Buser, Conway, Doyle and Semmler for a pair of this kind [@buserconwaydoylesemmler1994].

Let $T$ be a triangle close to an equilateral one, with sides $a$, $b$, $c$ of three different lengths. A copy glued to a triangle on one of its sides is its mirror image in this side. The region $U$ is the interior of a union of seven triangles. Glue $1$, $2$, $4$ to the triangle $0$ on the sides $a$, $b$, $c$. Then glue $6$ to $1$ on $c$, $5$ to $2$ on $a$, and $3$ to $4$ on $b$. The region $U'$ is made in the same way from $0'$, but in the second step glue $6'$ to $1'$ on $b$, $5'$ to $2'$ on $c$, and $3'$ to $4'$ on $a$.

1. Show that two bounded open sets with the same eigenvalues have the same volume if their boundaries are null sets.
2. Fold a function $f$ on $U$ to seven functions $f_0, \dots, f_6$ on $T$. Look for a map $f \mapsto f'$ from $V(U)$ to $V(U')$ that begins with $f_0' = f_1 + f_2 + f_4$ and $f_1' = f_0 + f_5 - f_4$. Prove that it takes eigenfunctions to eigenfunctions, and that $U$ and $U'$ have the same eigenvalues with the same multiplicities.
3. Show that $U$ and $U'$ are not congruent.
:::

::: exercise exr:psv-count-disc {level=2 compute=true}
Compute $N(\lambda)$ of the unit disc for $\lambda = 100$, $400$, $1000$, $2500$ and $10000$ from the zeros of the Bessel functions. Compare with $\frac\lambda4$, and with $\frac\lambda4 - \frac{\sqrt\lambda}{2}$. Why may you stop at the first $m$ that has no zero $j_{m,k} \le \sqrt\lambda$?
:::

::: exercise exr:psv-lean {level=1 lean=true}
In Lean with Mathlib, prove that for every natural number $n$ the function $e^{-n^2 t} \sin nx$ solves $u_t = u_{xx}$ and is $0$ for $x = 0$ and $x = \pi$.
:::

## Talk about it

- Bernoulli heard that a string sounds several tones at once, and concluded that every motion is a sum of sine waves. What did his ears prove, and what did they not prove?
- Explain to a friend why a drum has no clear pitch and a string has one. What would you change in a drum to give it a pitch?
- Weyl's law hears the area of a drum. Which other facts could a list of tones contain?
- Project: stretch a thin sheet over a round bowl, strew salt on it, and sing at it or place a loudspeaker near it. Draw the lines on which the salt rests at different tones, and find $m$ and $k$ for each picture.
