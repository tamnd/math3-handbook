---
title: Exercises
---

::: exercise exr:cprg-abs-square {level=1}
Let $x, t \in \mathbb{R}$. Show that $\lvert x \rvert \le t$ if and only if $(x, t) \in \mathbb{L}^2$, and also if and only if $(t - x, t + x) \in \mathbb{R}^2_+$. Show that $x^2 \le t$ if and only if $(2 x, t - 1, t + 1) \in \mathbb{L}^3$.
:::

::: exercise exr:cprg-dual-product {level=1}
Let $K_1 \subseteq E_1$ and $K_2 \subseteq E_2$ be nonempty closed convex cones, and give $E_1 \times E_2$ the inner product $\langle (x_1, x_2), (y_1, y_2) \rangle = \langle x_1, y_1 \rangle + \langle x_2, y_2 \rangle$. Show that $(K_1 \times K_2)^* = K_1^* \times K_2^*$.
:::

::: exercise exr:cprg-pencil {level=1}
Let $A(x) = \begin{pmatrix} 1 & x & 0 \\ x & 1 & x \\ 0 & x & 1 \end{pmatrix}$. Is $A(x) \succeq 0$ at $x = 0$, at $x = \frac12$ and at $x = 1$? Find all $x$ with $A(x) \succeq 0$.
:::

::: exercise exr:cprg-four-towns {level=1}
Add a fourth town $a_4 = (4, 3)$ to the towns $a_1 = (0, 0)$, $a_2 = (4, 0)$ and $a_3 = (0, 3)$ of @sec:cprg-opening. Write the dual problem of @eq:cprg-towns-dual for four towns. Find a point and four vectors with equal values, and so the least sum of the four distances.
:::

::: exercise exr:cprg-rank-one {level=1}
Let $F = \{ X \in \mathbb{S}^2_+ : X_{11} + X_{22} = 2 , \ 2 X_{12} = 1 \}$. Show that $F$ contains a matrix of rank 2, and find all matrices of rank 1 in $F$. Which part of @thm:cprg-barvinok-pataki do they confirm?
:::

::: exercise exr:cprg-hyperbolic {level=2}
Let $z \in \mathbb{R}^n$ and $x, y \in \mathbb{R}$. Show that $x \ge 0$, $y \ge 0$ and $x y \ge \lVert z \rVert^2$ hold together if and only if $(2 z, x - y, x + y) \in \mathbb{L}^{n+2}$.
:::

::: exercise exr:cprg-three-halves {level=2}
Show that $\{ (x, t) : x \ge 0 , \ x^{3/2} \le t \}$ is the set of the $(x, t)$ for which some $s \ge 0$ has $(2 x, t - s, t + s) \in \mathbb{L}^3$ and $(2 s, x - 1, x + 1) \in \mathbb{L}^3$. Use @exr:cprg-hyperbolic.
:::

::: exercise exr:cprg-two-largest {level=2}
Let $X = \operatorname{diag}(3, 1, 0, -2)$. Find all optimal $s$ in @eq:cprg-sk for $k = 2$, with an optimal $Z$ for each. Then give $U \in \mathbb{S}^4$ with $0 \preceq U \preceq I$, $\operatorname{tr} U = 2$ and $\langle U, X \rangle = s_2(X)$, and explain why $U$ shows that no pair $(s, Z)$ does better.
:::

::: exercise exr:cprg-entropy {level=2}
Let $x \ge 0$, $y > 0$ and $t \in \mathbb{R}$. Show that $x \log (x / y) \le t$, with $0 \log 0 = 0$, if and only if $(-t, x, y) \in K_{\exp}$. Let $q \in \mathbb{R}^n$ have positive entries with sum 1. Write the problem of minimizing $\sum_i p_i \log (p_i / q_i)$ over the $p \ge 0$ with $\sum_i p_i = 1$ with copies of $K_{\exp}$, and show that its value is $0$.
:::

::: exercise exr:cprg-enclosing-ball {level=2}
Let $a_1, \dots, a_m \in \mathbb{R}^n$. The smallest ball that contains them has the radius $\min \{ r : \lVert x - a_i \rVert \le r , \ i = 1, \dots, m \}$. Write this as a program with $m$ factors $\mathbb{L}^{n+1}$. Show that $\sum_i \langle a_i, y_i \rangle \le r$ for each feasible $(x, r)$ and all $y_i \in \mathbb{R}^n$, $s_i \ge 0$ with $\lVert y_i \rVert \le s_i$, $\sum_i s_i = 1$ and $\sum_i y_i = 0$. Find equal values for the three towns of @sec:cprg-opening.
:::

::: exercise exr:cprg-robust-ls {level=2}
Let $A \in \mathbb{R}^{m \times n}$, $b \in \mathbb{R}^m$ and $P \in \mathbb{R}^{m \times k}$, and put $r = A x - b$. Show by @thm:cprg-s-lemma that $\lVert r - P u \rVert^2 \le \tau$ for all $u$ with $\lVert u \rVert \le 1$ if and only if some $\lambda \ge 0$ has
$$ \begin{pmatrix} I_m & P & -r \\ P^{\mathsf T} & \lambda I_k & 0 \\ -r^{\mathsf T} & 0 & \tau - \lambda \end{pmatrix} \succeq 0 . $$
This is linear in $(x, \lambda, \tau)$, so the least worst case error is a semidefinite program. Check the result for $m = n = k = 1$, $A = 1$, $b = 0$ and $P = \rho > 0$.
:::

::: exercise exr:cprg-polygon-error {level=2}
(Compute) For $k = 2, \dots, 8$, compute the number of variables and inequalities of @eq:cprg-folds and the error $\delta(k) = 1/\cos(\pi/2^{k+1}) - 1$ of the polygon of @lem:cprg-folds. Check $\delta(k)$ with the program of @sec:cprg-polyhedral or with your own: test the system on many directions. How does $\delta(k)$ change from one fold to the next, and what is the limit of $4^{k+1} \delta(k)$?
:::

::: exercise exr:cprg-not-exposed {level=2}
Let $S$ be the convex hull of the two closed discs of radius 1 with the centres $(-1, 0)$ and $(1, 0)$, the stadium of @sec:cprg-spectrahedra. Show that $\{ (1, 1) \}$ is a face of $S$ that is not exposed. Conclude by @prop:cprg-faces-exposed that $S$ is no spectrahedron.
:::

::: exercise exr:cprg-nuclear {level=2}
The nuclear norm $\lVert X \rVert_*$ of a real $m \times n$ matrix is the sum of its singular values. Show that $\lVert X \rVert_* \le 1$ if and only if there are $W_1 \in \mathbb{S}^m$ and $W_2 \in \mathbb{S}^n$ with
$$ \begin{pmatrix} W_1 & X \\ X^{\mathsf T} & W_2 \end{pmatrix} \succeq 0 \quad \text{and} \quad \operatorname{tr} W_1 + \operatorname{tr} W_2 \le 2 . $$
So the unit ball of the nuclear norm is a spectrahedral shadow.
:::

::: exercise exr:cprg-tower {level=3}
Prove @thm:cprg-ben-tal-nemirovski. Let $L = \lceil \log_2 n \rceil$. On level $\ell = 1, \dots, L$, pair the entries left by level $\ell - 1$ in order; an odd last entry moves up unchanged. Each pair $(a, b)$ gets a new variable $y$ and a copy of @eq:cprg-folds for $(a, b, y)$ with $k_\ell$ folds. Put the last entry equal to $(1 + \varepsilon) t$. (a) Show that $(x, t)$ lies in the shadow if and only if $V(x) \le (1 + \varepsilon) t$, where $V$ applies $G_{k_\ell}$ to each pair, level by level. (b) Show that $\lVert x \rVert \le V(x) \le \prod_\ell (1 + \delta(k_\ell)) \lVert x \rVert$. (c) Choose $k_\ell$ with $\delta(k_\ell) \le \varepsilon/2^{\ell+1}$, and finish. (d) Count the variables and the inequalities.
:::

::: exercise exr:cprg-rank-sharp {level=3}
Let $F$ be as in @thm:cprg-barvinok-pataki. (a) Show that every extreme point of $F$ has a rank $r$ with $r (r + 1)/2 \le m$. (b) For each $r \ge 1$ and $n \ge r$, give a system with $m = r (r + 1)/2$ equations in $\mathbb{S}^n$ for which $F$ is not empty and has no element of rank less than $r$. (c) For $n = r$, make $F$ a single point.
:::

::: exercise exr:cprg-three-forms {level=3}
Let $q(x) = (x_1^2 - x_2^2, \ 2 x_1 x_2, \ x_1^2 + x_2^2)$ on $\mathbb{R}^2$. Show that $q(\mathbb{R}^2)$ is the boundary $\{ (u, v, w) : w = (u^2 + v^2)^{1/2} \}$ of $\mathbb{L}^3$, and that it is not convex. So @thm:cprg-dines fails for three forms, even though the third form is positive definite. More generally, show that three linearly independent quadratic forms on $\mathbb{R}^2$ never have a convex image.
:::

::: exercise exr:cprg-lorentz-transitive {level=3}
For $\varphi \in \mathbb{R}$ let $B_\varphi$ act on $(u, t) \in \mathbb{R}^n \times \mathbb{R}$ by $u_1 \mapsto u_1 \cosh \varphi - t \sinh \varphi$ and $t \mapsto t \cosh \varphi - u_1 \sinh \varphi$, with $u_2, \dots, u_n$ fixed. Show that $B_\varphi \in \operatorname{Aut}(\mathbb{L}^{n+1})$. Combine such maps with orthogonal maps of $u$ and with scalings to send each interior point of $\mathbb{L}^{n+1}$ to $(0, 1)$, without @thm:cprg-cone-of-squares.
:::

::: exercise exr:cprg-polyhedral-symmetric {level=3}
Let $K \subseteq \mathbb{R}^n$ be a proper cone that is polyhedral. Show that if $K$ is homogeneous, then $K = M \mathbb{R}^n_+$ for an invertible $n \times n$ matrix $M$. Conclude that a polyhedral proper cone is symmetric only if it is $\mathbb{R}^n_+$ up to a linear bijection.
:::

::: exercise exr:cprg-lean {level=2 lean=true}
In Lean with Mathlib, let `E` be a real inner product space. The Lorentz cone in `E × ℝ` is the set of the `(x, t)` with `‖x‖ ≤ t`. Prove that `(y, s)` lies in its dual cone exactly when it lies in the cone:
```lean
theorem lorentz_self_dual (y : E) (s : ℝ) :
    (∀ (x : E) (t : ℝ), ‖x‖ ≤ t → 0 ≤ ⟪x, y⟫_ℝ + t * s) ↔ ‖y‖ ≤ s
```
:::

## Talk about it

- Each section ends with a family of cones. Which problems of your own field have a linear cost and a cone, and which cone do they need?
- The tower of folds replaces one Lorentz cone by many linear inequalities. When would you prefer the linear program, even though it is larger?
- The S-lemma holds for two quadratic functions and fails for three. Where exactly does the proof use the number two?
- Symmetric cones come from algebras. Why do the exponential and the power cone, which are not symmetric, still allow interior point methods?
