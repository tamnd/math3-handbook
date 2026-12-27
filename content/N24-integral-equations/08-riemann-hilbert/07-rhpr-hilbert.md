---
title: Hilbert's problem
---

So far the condition on the curve connects two functions, one from each side. Now there is only one holomorphic function $F$ in the disc, and the condition connects its real part and its imaginary part. The Dirichlet problem is of this kind: it gives the real part of $F$ on the circle. In this section $\Gamma$ is the unit circle.

::: definition def:rhpr-hilbert (Hilbert's problem) {lean="none: Mathlib has no boundary value problem for a holomorphic function"}
Let $\lambda \colon \Gamma \to \mathbb{C} \setminus \{0\}$ and $c \colon \Gamma \to \mathbb{R}$ be continuous. **Hilbert's boundary value problem** asks for a function $F$ that is continuous for $|z| \le 1$, holomorphic for $|z| < 1$, and satisfies
$$ \operatorname{Re} \big( \overline{\lambda(t)} \, F(t) \big) = c(t) \qquad (|t| = 1) . $$ {#eq:rhpr-hilbert}
:::

For complex numbers $\lambda$ and $F$ the number $\operatorname{Re}(\bar\lambda F)$ is the scalar product of the two vectors in the plane. So the condition prescribes the component of $F(t)$ in the direction $\lambda(t)$. For $c = 0$ the vector $F(t)$ is perpendicular to $\lambda(t)$. With $\lambda = \lambda_1 + i\lambda_2$ and $F = u + iv$ the equation is $\lambda_1 u + \lambda_2 v = c$. Real multiples of solutions of the homogeneous problem are solutions, but multiples by $i$ in general are not. So we count over the real numbers.

## A guess by reflection

We can turn the problem into one of the earlier sections. For a solution $F$ put $\Phi(z) = F(z)$ inside and $\Phi(z) = \overline{F(1/\bar z)}$ outside. The second function is holomorphic for $|z| > 1$ and bounded at $\infty$, and on the circle $\Phi^- = \overline F$. The equation $\bar\lambda F + \lambda \overline F = 2c$ becomes
$$ \Phi^+ = -\frac{\lambda}{\bar\lambda} \, \Phi^- + \frac{2c}{\bar\lambda} . $$ {#eq:rhpr-reflected}
The index of this coefficient is $2\kappa$ with $\kappa = \operatorname{wind} \lambda$. By @thm:rhpr-homogeneous the homogeneous problem has $2\kappa + 1$ complex constants for $\kappa \ge 0$. But only the solutions with $\Phi = \Phi_*$ come from a function $F$, where $\Phi_*(z) = \overline{\Phi(1/\bar z)}$. If $\Phi$ is a solution, then $\Phi_*$ is one too. We have $(\Phi_*)_* = \Phi$ and $(i\Phi)_* = -i\Phi_*$. For $c = 0$ each solution is therefore in one way $\Phi_1 + i\Phi_2$ with symmetric $\Phi_1$ and $\Phi_2$. So the symmetric solutions have half of the real dimension. We expect $2\kappa + 1$ real constants. For $\kappa < 0$ we expect $-2\kappa - 1$ real conditions in place of as many complex ones.

The theorem confirms both numbers. We prove it directly, because the direct proof gives explicit solutions.

## The theorem

Let $0 < \alpha < 1$, $\lambda \in C^\alpha(\Gamma)$ and $\kappa = \operatorname{wind} \lambda$. By @prop:rhpr-index there is a real function $\omega \in C^\alpha(\Gamma)$ with
$$ \lambda(t) = t^\kappa \, |\lambda(t)| \, e^{i\omega(t)} . $$ {#eq:rhpr-omega}
For a real function $w \in C^\alpha(\Gamma)$ with the Fourier coefficients $\hat w_k$ let
$$ (Hw)(z) = \hat w_0 + 2 \sum_{k=1}^\infty \hat w_k z^k \qquad (|z| < 1) . $$ {#eq:rhpr-schwarz}
By @eq:plem-circle this is $2(Cw)(z) - \hat w_0$. By @thm:plem-privalov it extends to $|z| \le 1$ as a Hölder continuous function. On the circle $\operatorname{Re} Hw = w$, because $\hat w_{-k} = \overline{\hat w_k}$. Finally let
$$ q = iH\omega , \qquad c_1(t) = \frac{c(t)}{|\lambda(t)|} \, e^{-\operatorname{Re} q(t)} , \qquad K = Hc_1 . $$ {#eq:rhpr-hilbert-data}
So $\operatorname{Im} q = \omega$ on the circle.

::: theorem thm:rhpr-hilbert (Hilbert's problem) {lean="none: rests on thm:plem-privalov, which is not in Mathlib"}
Let $0 < \alpha < 1$, $\lambda, c \in C^\alpha(\Gamma)$, $\lambda(t) \ne 0$ for all $t$, $c$ real, and $\kappa = \operatorname{wind} \lambda$.

1. If $\kappa \ge 0$, there is a solution for each $c$. The solutions are
$$ F(z) = e^{q(z)} \Big( z^\kappa K(z) + \sum_{k=0}^{2\kappa} h_k z^k \Big) \qquad \text{with} \quad h_{2\kappa - k} = -\overline{h_k} \quad (0 \le k \le 2\kappa) . $$ {#eq:rhpr-hilbert-solution}
They have $2\kappa + 1$ free real parameters.
2. If $\kappa < 0$, there is a solution if and only if
$$ \int_0^{2\pi} c_1(e^{i\theta}) \, e^{-ik\theta} \, d\theta = 0 \qquad (k = 0, 1, \ldots, -\kappa - 1) . $$ {#eq:rhpr-hilbert-conditions}
These are $-2\kappa - 1$ independent real conditions. Then $F(z) = z^\kappa e^{q(z)} K(z)$ is the only solution.
:::

The plan of the proof: the factor $e^q$ removes $\omega$ and $|\lambda|$, so that only $t^\kappa$ is left of $\lambda$. Then we compare Fourier coefficients.

::: proof
*Reduction.* Write $F = e^q H$. This is a one to one map between the functions $F$ and $H$ that are continuous for $|z| \le 1$ and holomorphic inside. On the circle $\overline{\lambda} = t^{-\kappa} |\lambda| e^{-i\omega}$ and $e^q = e^{\operatorname{Re} q} e^{i\omega}$. So $\bar\lambda F = |\lambda| e^{\operatorname{Re} q} \, t^{-\kappa} H$, and @eq:rhpr-hilbert is equivalent to
$$ \operatorname{Re} \big( t^{-\kappa} H(t) \big) = c_1(t) \qquad (|t| = 1) . $$ {#eq:rhpr-hilbert-reduced}

*The homogeneous problem.* Let $c_1 = 0$ and $H(z) = \sum_{k \ge 0} h_k z^k$, and put $h_k = 0$ for $k < 0$. Since $H$ is continuous for $|z| \le 1$, the $h_k$ are the Fourier coefficients of $H$ on the circle: integrate over $|z| = r$ and let $r \to 1$. The function $t^{-\kappa} H$ has the coefficient $h_{\kappa + n}$ of $t^n$, and its conjugate has the coefficient $\overline{h_{\kappa - n}}$. So @eq:rhpr-hilbert-reduced says $h_{\kappa + n} + \overline{h_{\kappa - n}} = 0$ for all $n \in \mathbb{Z}$, that is,
$$ h_{2\kappa - k} = -\overline{h_k} \qquad (k \in \mathbb{Z}) . $$ {#eq:rhpr-symmetry}
For $k > 2\kappa$ the left side is 0, so $h_k = 0$. If $\kappa < 0$, these are all $k \ge 0$, and $H = 0$. If $\kappa \ge 0$, then $H$ is a polynomial of degree at most $2\kappa$. We can choose $h_0, \ldots, h_{\kappa - 1}$ in $\mathbb{C}$ and $h_\kappa$ in $i\mathbb{R}$, and the others follow. These are $2\kappa + 1$ real parameters. Conversely, each such polynomial solves the homogeneous problem.

*Case $\kappa \ge 0$.* The function $H = z^\kappa K$ solves @eq:rhpr-hilbert-reduced, because $\operatorname{Re} K = c_1$ on the circle. This gives part 1.

*Case $\kappa < 0$.* Let $H$ be a solution and $W(z) = z^{-\kappa} H(z)$. Then $W$ is holomorphic inside, has a zero of order at least $-\kappa$ at 0, and $\operatorname{Re} W = c_1$ on the circle. By the homogeneous case with the index 0, $W = K + i\beta$ with a real number $\beta$. The coefficient of $z^0$ is $\hat c_0 + i\beta$ with the real number $\hat c_0 = \frac{1}{2\pi} \int_0^{2\pi} c_1 \, d\theta$. It is 0 only if $\hat c_0 = 0$ and $\beta = 0$. The coefficients of $z^k$ for $1 \le k \le -\kappa - 1$ are $2\hat c_k$, and they must be 0. So the conditions @eq:rhpr-hilbert-conditions are necessary. If they hold, then $H = z^\kappa K$ is holomorphic inside and solves the problem.

The condition for $k = 0$ is one real condition, and each of the others is two. The sum is $1 + 2(-\kappa - 1) = -2\kappa - 1$. They are independent, because $c_1$ can be any real trigonometric polynomial.
:::

For $\kappa = 0$ and $\lambda = 1$ we have $q = 0$ and $F = Hc + ia$ with $a \in \mathbb{R}$. This is the Dirichlet problem for the real part of $F$, and the free parameter is the constant in the conjugate function.

::: example ex:rhpr-hilbert (Vector fields along the circle)
Let $\lambda(t) = t$ and $c = 0$. Then $\kappa = 1$, $q = 0$, and the solutions are the polynomials with $h_2 = -\overline{h_0}$ and $h_1 \in i\mathbb{R}$:
$$ F(z) = b + iaz - \bar b z^2 \qquad (a \in \mathbb{R}, \; b \in \mathbb{C}) . $$ {#eq:rhpr-tangent}
There are three real parameters. Indeed, $\operatorname{Re}(\bar t F(t)) = \operatorname{Re}(b \bar t + ia - \bar b t) = 0$. The direction $\lambda(t) = t$ is the radius, so the vector $F(t)$ is tangent to the circle (@fig:rhpr-hilbert). If a point moves with the velocity $F(z)$, it stays in the disc. The number 3 is also the number of real parameters in @thm:conf-disc-automorphisms.
:::

::: figure fig:rhpr-hilbert {fig=n24-rhpr-hilbert width=0.95}
Left: the direction $\lambda(t) = t$ at 16 points of the circle, and at the same points the vectors $F(t)$ of the solution $F(z) = 1 - z^2$ of the homogeneous problem. They are perpendicular to $\lambda(t)$ and are 0 at $\pm 1$. Right: the field $F$ in the disc. All vectors are drawn with a third of their length on the left and a sixth on the right.
:::

## A derivative in an oblique direction

Let $u$ be a harmonic function in the disc, and let $\ell(t)$ be a direction, $|\ell(t)| = 1$, at each point of the circle. The *oblique derivative problem* prescribes the derivative of $u$ in the direction $\ell$ on the circle. The function $F = u_x - iu_y$ is holomorphic, and
$$ \frac{\partial u}{\partial \ell} = \ell_1 u_x + \ell_2 u_y = \operatorname{Re}(\ell F) . $$ {#eq:rhpr-oblique}
This is Hilbert's problem with $\lambda = \bar\ell$. So $\kappa = -\operatorname{wind} \ell$. If we know $F$, then $u$ is the real part of an integral of $F$, and one more real constant is free. We take $u$ with first derivatives that are continuous up to the circle, and Hölder continuous data.

- For a fixed direction $\ell$ the index is 0, and there is a solution for each $c$. It has 2 free real constants.
- For the normal direction $\ell(t) = t$ the index is $-1$. There is one real condition, $\int_0^{2\pi} c \, d\theta = 0$, and $u$ is unique up to a constant. This is the Neumann problem as in @prop:cmap-neumann.
- For $\ell(t) = \bar t$ the index is 1. There is a solution for each $c$, and it has 4 free real constants.

The equation $\Delta u = 0$ is the same in the three cases. The condition on the boundary decides if the problem has too many solutions or too few. An operator of this kind has an index that depends on the turns of a vector field on the boundary.

::: check chk:rhpr-hilbert
1. Find all functions $F$ with $\operatorname{Re} F(t) = \operatorname{Re} t^2$ on the circle.
2. How many real parameters has the homogeneous problem for $\lambda(t) = t^2$? Write them down.
3. The direction $\ell(t) = t^2$ turns twice. How many conditions must $c$ satisfy in the oblique derivative problem?
:::
