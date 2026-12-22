---
title: Exercises
---

The matrix $A$ is measurable and satisfies @eq:ewk-elliptic with $a_0$ and $a_1$, and $n \ge 2$, if nothing else is said. "Solution" means weak solution of $\operatorname{div}(A \nabla u) = 0$.

::: exercise exr:edg-hundred {level=1}
Let $a_0 = 1$ and $a_1 = 100$.

1. Which exponent does the solution of @prop:edg-sharp-exponent have? In which ball around $0$ is $|u| \le \frac12$?
2. Which exponent does @eq:edg-quadrant-exponent give for four quadrants with the conductivities $100$ and $1$?
:::

::: exercise exr:edg-threshold {level=1}
Let $C > 0$, $b > 1$ and $y_{k+1} = C b^k y_k^2$ for $k \ge 0$. Find the threshold of @lem:edg-fast-convergence. What does the sequence do if $y_0$ is equal to it, and what if $y_0$ is twice as large?
:::

::: exercise exr:edg-means {level=1}
A plate consists of two materials with the conductivities $1$ and $9$, half and half. Find the conductivity of the mixture for layers in both directions and for a checkerboard. The material is now mixed in any periodic pattern. Between which numbers does $\bar A e \cdot e$ lie for $|e| = 1$?
:::

::: exercise exr:edg-liouville-bounded {level=1}
Let $u$ be a solution in $\mathbb{R}^n$.

1. Show with @eq:edg-holder that $u$ is constant if it is bounded.
2. Let $\gamma$ be the exponent of @thm:edg-holder. Show that $|u(x)| \le K (1 + |x|)^\beta$ with $\beta < \gamma$ is enough.
3. Show that $\beta < 1$ is not enough.
:::

::: exercise exr:edg-sequence-proof {level=2}
Prove @lem:edg-fast-convergence. Then show that $y_j \le b^{-j/\beta} y_0$ is an equality for all $j$ if $y_{j+1} = K b^j y_j^{1 + \beta}$ and $y_0$ is the threshold.
:::

::: exercise exr:edg-positive-subsolution {level=2}
Let $u \in H^1(B_R)$ satisfy $u \ge 0$ and $-\operatorname{div}(A \nabla u) \le 0$ in $B_R$, and let $\eta \in C_c^\infty(B_R)$.

1. Show $\int \eta^2 |\nabla u|^2 \, dx \le \frac{4 a_1^2}{a_0^2} \int u^2 |\nabla \eta|^2 \, dx$.
2. Show that $u \ge 0$ is needed: take $n \ge 3$, $A = I$ and $u_k = -\min(|x|^{2-n}, k)$, and let $k \to \infty$.
:::

::: exercise exr:edg-positive-part {level=2}
Let $u \in H^1(U)$ with $-\operatorname{div}(A \nabla u) \le 0$ in $U$.

1. Show that $u_+$ satisfies the same inequality. Test with $\varphi \, h_\varepsilon(u)$, where $h_\varepsilon(s) = \min(\frac{s_+}{\varepsilon}, 1)$ and $\varphi \in C_c^\infty(U)$, $\varphi \ge 0$.
2. Show that $|u|$ satisfies it if $u$ is a solution.
3. Is the minimum of two solutions a subsolution or a supersolution?
:::

::: exercise exr:edg-harnack-line {level=2}
Let $a$ be measurable on $(-1, 1)$ with $a_0 \le a \le a_1$, and let $u \ge 0$ be a weak solution of $(a u')' = 0$ in $(-1, 1)$. Show
$$ \max_{[-1/2, 1/2]} u \le \Big( 1 + \frac{2 a_1}{a_0} \Big) \min_{[-1/2, 1/2]} u . $$
Find $a$ and $u \ne 0$ with equality.
:::

::: exercise exr:edg-layers {level=2}
Let $A(y) = k(y_1) I$, where $k$ has the period $1$ and $a_0 \le k \le a_1$. Solve @eq:edg-cell for $e = e_1$ and for $e = e_2, \dots, e_n$. Show that $\bar A$ is a diagonal matrix, and that the harmonic and the arithmetic mean of $k$ are its entries.
:::

::: exercise exr:edg-loglog {level=3}
Let $u = \log L$ with $L = 1 - \log |x|$ on $B_1$.

1. Compute $f = -\Delta u$ for $x \ne 0$. Show that $f \in L^{n/2}(B_1)$, and that $f \notin L^s(B_1)$ for $s > \frac n2$.
2. Show that $u \in H_0^1(B_1)$ is a weak solution of $-\Delta u = f$ in $B_1$ if $n \ge 3$.
3. Which condition in @thm:edg-bounded is therefore sharp? In which step does the proof break down for $q = n$?
:::

::: exercise exr:edg-turn {level=3}
Prove @prop:edg-checkerboard. Let $J$ be the rotation of the plane by $90$ degrees, let $k$ be the scalar conductivity of the checkerboard, and let $\sigma = k (e + \nabla \chi_e)$.

1. Show that $J \sigma = J \bar A e + \nabla \psi$ with $\psi \in H_{\mathrm{per}}^1$. For this solve $\Delta \psi = \operatorname{div} J\sigma$ in $H_{\mathrm{per}}^1$, and show that the rest is constant.
2. Let $\bar B$ be the homogenized coefficient for $\frac1k$. Show $\bar B = J \bar A^{-1} J^{-1}$.
3. Show $\bar B = \frac{1}{ab} \bar A$.
4. Show that $\bar A = cI$ with $c > 0$, because the pattern has a symmetry. Find $c$.
:::

::: exercise exr:edg-hole-filling {level=3}
Let $n = 2$, and let $u$ be a solution in $B_R$. Use only @exr:edq-hole and @thm:esc-campanato to show that $u$ is Hölder continuous in $B_{R/2}$ with an exponent that depends only on $a_0$ and $a_1$. Why does this proof fail for $n \ge 3$?
:::

::: exercise exr:edg-removable {level=3}
Let $u$ be bounded in $B_1 \setminus \{0\}$, let $u \in H^1(B_1 \setminus \bar B_\varepsilon)$ for each $\varepsilon \in (0, 1)$, and let $u$ be a solution in $B_1 \setminus \{0\}$.

1. Show that $u \in H^1(B_{1/2})$. Use a function that is $0$ near the point $0$ and has a small energy (@exr:esb-point-capacity).
2. Show that $u$ is a solution in $B_1$.
3. Find a matrix $A$ and an unbounded solution $u$ in $B_1 \setminus \{0\}$ in the plane with $|u| \le |x|^{-1/10}$.
:::

::: exercise exr:edg-half-space {level=3}
Let $H = \{ x_n > 0 \}$. Let $u \ge 0$ be continuous on $\bar H$ with $u = 0$ on $\partial H$ and $u \in H^1(H \cap B_R)$ for each $R$, and let $u$ be a solution in $H$. Let $M(r) = \max_{\bar H \cap \bar B_r} u$.

1. Show that there is $\eta \in (0, 1)$ that depends only on $n$, $a_0$ and $a_1$ with $M(\frac r4) \le (1 - \eta) M(r)$ for all $r > 0$.
2. Conclude that $u = 0$, or $M(r) \ge c \, r^\gamma$ for $r \ge 1$ with $c, \gamma > 0$.
3. Find for each $\alpha \in (0, 1)$ an example in the plane with $M(r) = r^\alpha$.
:::

::: exercise exr:edg-degiorgi {level=4 source=degiorgi1957}
Let $g \colon U \times \mathbb{R}^n \to \mathbb{R}$ be measurable in $x$ and continuous in $p$ with $a_0 |p|^2 \le g(x, p) \le a_1 |p|^2$. It need not be convex. Let $u \in H^1(U)$ satisfy $\int_U g(x, \nabla u) \, dx \le \int_U g(x, \nabla v) \, dx$ for all $v \in u + H_0^1(U)$.

1. Let $B_r \Subset U$, $\rho < r$, and let $\eta \in C_c^\infty(B_r)$ be $1$ on $B_\rho$, with $0 \le \eta \le 1$ and $|\nabla \eta| \le \frac{C}{r - \rho}$. Compare $u$ with $u - \eta (u - k)_+$. Show for $w = (u - k)_+$
$$ \int_{B_\rho} |\nabla w|^2 \, dx \le C \int_{B_r \setminus B_\rho} |\nabla w|^2 \, dx + \frac{C}{(r - \rho)^2} \int_{B_r} w^2 \, dx . $$
2. Remove the first integral on the right side for the radii $\rho < r$.
3. Conclude that $u$ is Hölder continuous in $U$.
4. Read De Giorgi's paper. For which class of functions does he prove Hölder continuity? Where does he use the inequality of @lem:edg-isoperimetric?
:::

::: exercise exr:edg-nash {level=4 source=nash1958}
Let $A$ be symmetric and smooth on $\mathbb{R}^n$, constant outside a ball. Let $u(x, t) \ge 0$ be a solution of $\partial_t u = \operatorname{div}(A \nabla u)$ for $t > 0$ that decays fast at infinity with its derivatives.

1. Prove Nash's inequality $\lVert v \rVert^{2 + 4/n} \le C \lVert \nabla v \rVert^2 \, \lVert v \rVert_{L^1}^{4/n}$ for $v \in C_c^\infty(\mathbb{R}^n)$. Split $\int |\hat v|^2 \, d\xi$ at $|\xi| = \rho$.
2. Show $\lVert u(\cdot, t) \rVert \le C t^{-n/4} \lVert u(\cdot, 0) \rVert_{L^1}$, where $C$ depends only on $n$ and $a_0$.
3. Show $\sup u(\cdot, t) \le C t^{-n/2} \lVert u(\cdot, 0) \rVert_{L^1}$. Use that the map $S_t \colon u(\cdot, 0) \mapsto u(\cdot, t)$ is symmetric in $L^2(\mathbb{R}^n)$.
4. Read Nash's paper. Which quantities does he use to show how far the heat goes in the time $t$, and which one for the lower bound?
:::

::: exercise exr:edg-random {level=2 compute=true}
Fill a square of $m \times m$ grains with the conductivities $1$ and $4$, each by the toss of a coin, and use the square as the cell of a periodic pattern. Compute $\bar A_{11}$ with @alg:edg-cell for many patterns and for $m = 16$, $32$ and $64$. How do the mean and the spread (the standard deviation) depend on $m$? Explain the power of $m$ in the spread. Which value do you expect for $m \to \infty$?
:::

::: exercise exr:edg-lean-sequence {level=2 lean=true}
Prove in Lean the case $K = b = 2$ and $\beta = 1$ of @lem:edg-fast-convergence: if $y_k \ge 0$, $y_{k+1} \le 2 \cdot 2^k y_k^2$ and $y_0 \le \frac14$, then $y_k \le 2^{-k} y_0$ for all $k$.
:::

## Talk about it

1. Moser's proof takes powers and De Giorgi's proof cuts at heights. Which of the two do you find easier to remember, and which one would you use for a function that solves no equation?
2. All proofs of this chapter use only two numbers of the material. Which questions of an engineer do they answer, and which not?
3. The exponent of @thm:edg-holder cannot be computed from the proof in a useful way. Is the theorem less valuable for this reason?

Project: add a second equation solver to the program of @sec:edg-computing that takes cells of two sizes, small ones near the corners of the grains. Compare the errors of the measured exponent for the same number of unknowns.
