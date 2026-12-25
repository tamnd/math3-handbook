---
title: Exercises
---

::: exercise exr:ncvx-quartic-critical {level=1}
Find the critical points of $f(x) = x^4 - 2x^2$ and their types, with the values of $f$ and $f''$ there. Which of them are global minimizers? Then do the same for $g(x) = 3x^4 - 4x^3$, and show that $g$ has a critical point with $g'' = 0$ that is neither a minimum nor a maximum.
:::

::: exercise exr:ncvx-saddle-critical {level=1}
Let $f(x, y) = \frac12 x^2 - \frac12 y^2 + \frac14 y^4$ as in @eq:ncvx-saddle.

1. Find the critical points of $f$ and the Hessian at each. Show that $f \ge -\frac14$.
2. Find the set of points where the Hessian is not positive semidefinite.
3. Compare $f$ at the midpoint of the two minimizers with $f$ at the minimizers, and conclude that $f$ is not convex.
:::

::: exercise exr:ncvx-pl-not-convex {level=1}
Let $f(x) = x^2 + 3 \sin^2 x$.

1. Find the set of $x$ with $f''(x) < 0$.
2. Show that $0$ is the only minimizer of $f$.
3. Show that under the PL inequality every critical point is a global minimizer. Deduce that $x^4 - 2x^2$ does not satisfy the PL inequality for any $\mu > 0$.
:::

::: exercise exr:ncvx-strongly-convex-pl {level=2}
Prove @prop:ncvx-strongly-convex-pl from @eq:cvxf-strong-lower: minimize the right side over $y$. Then let $f$ be L-smooth, not constant, and satisfy the PL inequality with the constant $\mu$. Use @eq:cvxf-sufficient-decrease to show that $\mu \le L$. Give two functions that satisfy the PL inequality and are not strongly convex.
:::

::: exercise exr:ncvx-pl-example {level=2}
Complete the proof of @prop:ncvx-pl-example for $f(x) = x^2 + 3 \sin^2 x$. Show that $f(x) \le 4x^2$, and that $\lvert f'(x) \rvert \ge \lvert x \rvert/2$ on each of the three ranges of the plan. Deduce the PL inequality with $\mu = \frac{1}{32}$.
:::

::: exercise exr:ncvx-rayleigh-critical {level=2}
Let $A$ be a symmetric $n \times n$ matrix and $R(x) = x^{\mathsf T} A x$ on the unit sphere.

1. Show from the definition of the text that $x$ is a critical point of $R$ on the sphere exactly when $Ax = \lambda x$ for a number $\lambda$, and that then $\lambda = R(x)$. Compare with the condition of @thm:kkt-licq for the constraint $x^{\mathsf T} x = 1$ at a minimizer.
2. Let $A$ have the rows $(2, 1)$ and $(1, 2)$. Put $x = (\cos \theta, \sin \theta)$, and write $R$ as a function of $\theta$. Find its critical points and their types, and compare with the eigenvectors of $A$.
:::

::: exercise exr:ncvx-factorization {level=2}
Let $f(u, v) = (uv - 1)^2$ on $\mathbb{R}^2$.

1. Find all critical points of $f$, and show that every local minimizer is a global minimizer.
2. Find the Hessian at a point of the hyperbola $uv = 1$. Why is it singular?
3. Show that gradient descent with the step $t$ maps the line $u = -v$ into itself. For which steps does it converge to the origin from $(s, -s)$?
4. Show that $f(cu, v/c) = f(u, v)$ for $c \ne 0$. Which matrix $G$ of the text does this give?
:::

::: exercise exr:ncvx-piyavskii-hand {level=2}
Run @alg:ncvx-piyavskii by hand on $f(x) = \lvert x - 0.3 \rvert$ over $[0, 1]$ with $\varepsilon = 10^{-4}$.

1. With $L = 1$, show that the third point is $0.3$ and that the method stops after three evaluations.
2. With $L = 2$, find the next two points, and the best value and the least value of the sawtooth after these four evaluations. When two gaps have the same least value, take the left one.
:::

::: exercise exr:ncvx-branch-bound-hand {level=2}
Solve the integer program
$$ \text{maximize} \quad 3x_1 + 2x_2 \quad \text{subject to} \quad 2x_1 + 2x_2 \le 9 , \quad 3x_1 + x_2 \le 9 , \quad x_1, x_2 \ge 0 \text{ integers} $$
by @alg:ncvx-branch-bound. Solve each relaxation by hand from its vertices, explore the tree depth first with the child $x_j \le \lfloor x_j \rfloor$ first, and draw the tree with the fate of each node. Compare the optimum with the rounded solution of the root relaxation.
:::

::: exercise exr:ncvx-gd-stationary-proof {level=3}
Prove @thm:ncvx-gd-stationary. Then show that the iterates satisfy $\sum_{j \ge 0} \lVert \nabla f(x_j) \rVert^2 < \infty$, so that $\nabla f(x_k) \to 0$ for every step $t \in (0, 2/L)$.
:::

::: exercise exr:ncvx-pl-linear-proof {level=3}
Prove @thm:ncvx-pl-linear, and show that one can take $C = \sqrt{2(f(x_0) - f_{\inf})/L} / (1 - q)$.
:::

::: exercise exr:ncvx-rayleigh-landscape-proof {level=3}
Prove @thm:ncvx-rayleigh-landscape. Show also that $\pm v_i$ is a local maximizer of $R$ on the sphere only for $i = 1$, and a local minimizer only for $i = n$.
:::

::: exercise exr:ncvx-piyavskii-count-proof {level=3}
Prove @prop:ncvx-piyavskii-count. For part 2, write the bump function between two neighbours explicitly, and show that it is L-Lipschitz.
:::

::: exercise exr:ncvx-lojasiewicz {level=4 source=lojasiewicz1963}
S. Łojasiewicz proved @eq:ncvx-lojasiewicz for real analytic functions [@lojasiewicz1963]. Three cases in one variable show what the exponent measures.

1. Let $p$ be a polynomial with $p(0) = p'(0) = 0$ and not identically zero, and let $m \ge 2$ be the order of its zero at $0$. Show that @eq:ncvx-lojasiewicz holds near $0$ with $\theta = 1 - 1/m$.
2. Let $f(x) = e^{-1/x^2}$ for $x \ne 0$ and $f(0) = 0$. This function is smooth but not analytic. Show that @eq:ncvx-lojasiewicz fails near $0$ for every $\theta \in [\frac12, 1)$.
3. Run gradient descent with the step $t$ on $f(x) = x^4$ from $x_0 > 0$ with $8t x_0^2 \le 1$. Show that $x_0^{-2} + 8tk \le x_k^{-2} \le x_0^{-2} + 24tk$, so that $x_k$ is of the order $k^{-1/2}$. How does this relate to the exponent $\theta = \frac34$?
:::

::: exercise exr:ncvx-murty-kabadi {level=4 source=murty1987}
K. G. Murty and S. N. Kabadi proved @thm:ncvx-local-min-hard by a reduction from the subset sum problem [@murty1987].

1. Show that $D$ is copositive exactly when the least value of $x^{\mathsf T} D x$ over the simplex $\{ x \ge 0 : x_1 + \dots + x_n = 1 \}$ is at least $0$.
2. Show that a symmetric $2 \times 2$ matrix with the entries $a$, $b$ and $c$ in the rows $(a, b)$ and $(b, c)$ is copositive exactly when $a \ge 0$, $c \ge 0$ and $b \ge -\sqrt{ac}$.
3. If $D$ has integer entries and is not copositive, show that there is an $x \ge 0$ with rational entries and $x^{\mathsf T} D x < 0$. Why does this make the question "is $D$ not copositive?" easy to check once $x$ is given? What do Murty and Kabadi show about deciding whether such an $x$ exists?
:::

::: exercise exr:ncvx-random-starts-compute {level=2 compute=true}
Run gradient descent on @eq:ncvx-saddle from $1000$ random starts in $[-2, 2]^2$, with the seed $12$, for the steps $t = \frac14$ and $t = \frac12$. Count the starts that end at $(0, 1)$, at $(0, -1)$, and on the other side of the line $y = 0$ from their start. Find the mean and largest number of iterates within the distance $\frac12$ of the saddle. Explain the counts by the map $\varphi$ of one step in $y$. Does a step $t > 1/L$ on the square break the conclusion of @thm:ncvx-saddle-measure-zero here?
:::

::: exercise exr:ncvx-piyavskii-compute {level=2 compute=true}
Run Piyavskii's algorithm on $f(x) = \cos(20 \pi x) + (x - 0.62)^2$ over $[0, 1]$ with $\varepsilon = 10^{-4}$, first with $L = 65$ and then with $L = 130$. Compare the counts of evaluations with each other and with the bound of @prop:ncvx-piyavskii-count. Why does a larger $L$ cost more evaluations, even though both values are valid Lipschitz constants?
:::

::: exercise exr:ncvx-lean-cubic {level=2 lean=true}
The function $x^3$ has a critical point at $0$ that is not a local minimizer. Prove it in Lean: `simp` computes the derivative, and for the second part take the point $-\varepsilon/2$ in the ball given by `Metric.eventually_nhds_iff`.
```lean
import Mathlib
theorem ncvx_cube_critical :
    deriv (fun x : ℝ => x ^ 3) 0 = 0 ∧ ¬ IsLocalMin (fun x : ℝ => x ^ 3) 0 := by
  sorry
```
:::

::: lean exr:ncvx-lean-cubic
:::
