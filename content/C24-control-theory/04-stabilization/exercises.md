---
title: Exercises
---

::: exercise exr:stbz-double-gains {level=1}
For the double integrator $x_1' = x_2$, $x_2' = u$, find $K$ such that $A + bK$ has the roots $-1 \pm i$. Solve the closed loop from $x(0) = (1, 0)$, and show that the largest value of $|u(t)|$ is $2$, at $t = 0$.
:::

::: exercise exr:stbz-observer-double {level=1}
For the double integrator with $y = x_1$, find $L$ such that $A - LC$ has the roots $-2 \pm 2i$. Find the error $e(t) = x(t) - \hat x(t)$ of @eq:stbz-observer from $e(0) = (1, 0)$.
:::

::: exercise exr:stbz-which-stabilizable {level=1}
Let $A = \operatorname{diag}(1, 2, -1)$, $b_1 = (1, 0, 1)$ and $b_2 = (1, 1, 0)$. Which of the pairs $(A, b_1)$ and $(A, b_2)$ is stabilizable? For that pair, find $K$ with $\det(sI - A - bK) = (s + 1)^2 (s + 2)$.
:::

::: exercise exr:stbz-free-mode {level=1}
Let $x_1' = x_1$ and $x_2' = x_1 - x_2 + u$. Show that no admissible control brings $x(t)$ to $0$ from a start with $x_1(0) \ne 0$, even a control that is computed in advance from the start. Which starts can the control bring to $0$?
:::

::: exercise exr:stbz-ackermann-three {level=2}
Let $A$ have the rows $(1, 1, 0)$, $(0, 1, 1)$, $(0, 0, 1)$, and let $b = e_3$. Find $K$ with $\det(sI - A - bK) = (s + 1)^3$ by @eq:stbz-ackermann, and check the result with the characteristic polynomial of $A + bK$.
:::

::: exercise exr:stbz-many-gains {level=2}
Let $A = 0$ and $B = I$ in $\mathbb{R}^{2 \times 2}$. Describe all $K$ with $\det(sI - A - BK) = (s + 1)^2$. Show that $K = -I$ and $K = \begin{bmatrix} -1 & 1 \\ 0 & -1 \end{bmatrix}$ are among them, and that the two closed loops are not similar.
:::

::: exercise exr:stbz-fixed-eigenvalues {level=2}
Show that $\operatorname{rank} [\lambda I - A - BK, B] = \operatorname{rank} [\lambda I - A, B]$ for each $K$ and each complex $\lambda$. Conclude that $(A, B)$ and $(A + BK, B)$ have the same uncontrollable eigenvalues.
:::

::: exercise exr:stbz-double-root {level=2}
Let $(A, b)$ be controllable with one input, and let $p$ have a double root $\mu$. Show that @eq:stbz-ackermann still gives $\det(sI - A - bK) = p$, and that $A + bK$ is then not diagonalizable. Hint: $\mu I - A_c$ has rank $n - 1$ for the companion matrix $A_c$.
:::

::: exercise exr:stbz-heated-room {level=2}
A room obeys $x' = -\tfrac12 x + 2 u + d$, with an unknown constant $d$. Use the integral law $u = k_1 x + k_2 z$ with $z' = x - r$. Find $k_1$ and $k_2$ such that the closed loop has the double root $-1$, and find the limits $x^*$, $z^*$ and $u^*$.
:::

::: exercise exr:stbz-wrong-start {level=2}
Take the double integrator with $y = x_1$, $K = (-1, -2)$ and $L = (4, 4)$, as in @ex:stbz-separation-double. The cart starts at rest at $x(0) = 0$, but the observer starts at $\hat x(0) = (1, 0)$. Find $x_1(t)$, and explain why the cart moves.
:::

::: exercise exr:stbz-broom-force {level=2 compute=true}
For the broom of @eq:stbz-cart, choose $K$ such that $\det(sI - A - bK) = (s + a)^4$, for $a = 1, 2, 3, 4, 5$. Compute the largest value of $|u(t)|$ on the solution from $x(0) = (0, 0, 0.1, 0)$. How does it grow with $a$?
:::

::: exercise exr:stbz-cubic-input {level=2}
Let $x' = x^2 + u^3$. Find the linear part at the origin. Show that no law $u = k(x)$ with $k$ in $C^1$ and $k(0) = 0$ makes the origin asymptotically stable, and that the continuous law $u = -(x^2 + x^3)^{1/3}$ does.
:::

::: exercise exr:stbz-mean-gain {level=3}
Find $A$, $B$, $K_1$ and $K_2$ with $n = 2$ such that $A + BK_1$ and $A + BK_2$ are Hurwitz matrices, but $A + \tfrac12 B (K_1 + K_2)$ is not. Why must $B$ have more than one column?
:::

::: exercise exr:stbz-discrete {level=3}
Let $x_{k+1} = A x_k + b u_k$ with $(A, b)$ controllable.

1. Show that $x_k \to 0$ for each start under $u_k = K x_k$ if and only if all eigenvalues of $A + bK$ lie in the open unit disc, and that such a $K$ exists.
2. Show that the $K$ of @eq:stbz-ackermann for $p(s) = s^n$ brings each state to $0$ in $n$ steps.
3. Find this $K$ for $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ and $b = (\tfrac12, 1)$.
:::

::: exercise exr:stbz-varying-gain {level=3}
Let $(A, B)$ be in the form @eq:ctrb-decomposition, and let $A_{22}$ have an eigenvalue $\lambda$ with $\operatorname{Re} \lambda \ge 0$. Let $G(t)$ be measurable and bounded on each bounded interval. Show that the closed loop $x' = (A + B G(t)) x$ has a solution that does not tend to $0$.
:::

::: exercise exr:stbz-reduced-observer {level=3}
Let $C \in \mathbb{R}^{p \times n}$ have rank $p$, and let $(C, A)$ be observable.

1. Find coordinates $x = (y, w)$ with $C x = y$, and write $w' = A_{21} y + A_{22} w + B_2 u$ and $y' = A_{11} y + A_{12} w + B_1 u$.
2. Show that $(A_{12}, A_{22})$ is observable.
3. Choose $M$ with $A_{22} - M A_{12}$ Hurwitz, and put $\hat w = z + M y$ with $z' = (A_{22} - M A_{12}) z + F y + (B_2 - M B_1) u$. Find $F$ such that $w - \hat w \to 0$. This observer has dimension $n - p$ and uses no derivative of $y$.
4. Write it out for the double integrator with $y = x_1$.
:::

::: exercise exr:stbz-lean-double {level=2 lean=true}
In Lean with Mathlib, prove that for the double integrator the closed loop has the characteristic polynomial $s^2 - k_2 s - k_1$: for $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, $b = e_2$ and $K = (k_1, k_2)$, the matrix $A + bK$ has `charpoly` equal to `X ^ 2 - C k₂ * X - C k₁`. Use `Matrix.charpoly` and `Matrix.det_fin_two`.
:::

## Talk about it

- The gains of the broom grow like $a^4$ when the roots move to $-a$. Which limits of a real cart decide how far to the left the roots may go?
- An observer that starts wrong pushes the cart although the cart is at rest. When would you wait for the observer before you close the loop?
- For one input and one output, the stabilizing static gains form finitely many intervals. Why does the problem become hard with many inputs and outputs?
