---
title: An inequality for many projections
---

## A determinant inequality

In this section $u_1, \dots, u_m$ are unit vectors and $c_1, \dots, c_m > 0$ with $\sum_i c_i u_i u_i^T = I$. We do not need $\sum_i c_i u_i = 0$. For a set $I = \{ i_1 < \dots < i_n \}$ of $n$ indices let $c_I = \prod_{i \in I} c_i$, and let $\det(u_I)$ be the determinant of the matrix with the columns $u_{i_1}, \dots, u_{i_n}$. In the same way $s_I = \prod_{i \in I} s_i$ and $t_I = \prod_{i \in I} t_i$.

::: lemma lem:jhne-determinant (Two inequalities for the weights) {lean="none: Mathlib has Matrix.det and Real.geom_mean_le_arith_mean_weighted, and no formula of Cauchy and Binet in this form"}
Let $t_1, \dots, t_m$ be real numbers.

1. If all $t_i > 0$, then $\det\big( \sum_i c_i t_i u_i u_i^T \big) \ge \prod_i t_i^{c_i}$.
2. $\big| \sum_i c_i t_i u_i \big|^2 \le \sum_i c_i t_i^2$.
:::

::: proof
First we prove the formula of Cauchy and Binet: for vectors $a_1, \dots, a_m \in \mathbb{R}^n$ and numbers $s_i$,
$$ \det\Big( \sum_{i=1}^m s_i a_i a_i^T \Big) = \sum_{|I| = n} s_I \det(a_I)^2 . $$ {#eq:jhne-cauchy-binet}
Let $a_{kj}$ be the $j$-th coordinate of $a_k$. The $j$-th column of the matrix on the left is $\sum_k s_k a_{kj} a_k$. The determinant is linear in each column, so it is the sum over all lists $(k_1, \dots, k_n)$ of $\prod_j s_{k_j} a_{k_j j}$ times $\det(a_{k_1}, \dots, a_{k_n})$. A list with a repeated index gives $0$. The lists without repetition are the orderings $k_j = l_{\sigma(j)}$ of the sets $I = \{ l_1 < \dots < l_n \}$, with $\sigma$ a permutation, and then $\det(a_{k_1}, \dots, a_{k_n}) = \operatorname{sgn}(\sigma) \det(a_I)$. The number $a_{l_r j}$ stands in row $j$ and column $r$ of the matrix $a_I$. So $\sum_\sigma \operatorname{sgn}(\sigma) \prod_j a_{l_{\sigma(j)} j} = \det(a_I)$ by @thm:det-formula, and the lists for the set $I$ give $s_I \det(a_I)^2$. This proves @eq:jhne-cauchy-binet.

Let $w_I = c_I \det(u_I)^2 \ge 0$. By @eq:jhne-cauchy-binet with $s_i = c_i$, $\sum_I w_I = \det I = 1$. Fix $i$ and put $s_i = 0$ and $s_k = c_k$ for $k \ne i$. Then @eq:jhne-cauchy-binet gives $\sum_{I \not\ni i} w_I = \det(I - c_i u_i u_i^T) = 1 - c_i$, since this matrix has the eigenvalue $1 - c_i$ on $u_i$ and $1$ on the vectors orthogonal to $u_i$. Hence
$$ \sum_{I \ni i} w_I = c_i . $$ {#eq:jhne-exponent}
Now let $s_i = c_i t_i$. Then $\det(\sum_i c_i t_i u_i u_i^T) = \sum_I w_I t_I$. For weights $w_I \ge 0$ with the sum $1$ and numbers $y_I > 0$, the weighted inequality of the means says $\sum_I w_I y_I \ge \prod_I y_I^{w_I} = G$. Indeed, $\log x \le x - 1$ for $x > 0$, with equality only at $x = 1$, so
$$ 0 = \sum_I w_I \log \frac{y_I}{G} \le \sum_I w_I \Big( \frac{y_I}{G} - 1 \Big) = \frac{1}{G} \sum_I w_I y_I - 1 , $$
with equality only if $y_I = G$ for all $I$ with $w_I > 0$. With $y_I = t_I$ and @eq:jhne-exponent, $\prod_I t_I^{w_I} = \prod_i t_i^{\sum_{I \ni i} w_I} = \prod_i t_i^{c_i}$. This proves part 1.

For part 2 let $z = \sum_i c_i t_i u_i$. By the inequality of Cauchy and Schwarz for the weights $c_i$,
$$ |z|^2 = \sum_i c_i t_i \langle z, u_i \rangle \le \Big( \sum_i c_i t_i^2 \Big)^{1/2} \Big( \sum_i c_i \langle z, u_i \rangle^2 \Big)^{1/2} = \Big( \sum_i c_i t_i^2 \Big)^{1/2} |z| . $$
:::

## The inequality

For a Lebesgue measurable function $f$ on $\mathbb{R}$ and a unit vector $u$, the function $x \mapsto f(\langle x, u \rangle)$ is constant on the hyperplanes orthogonal to $u$. Let $g$ be a Borel function with $f = g$ outside a null set $Z$ (@prop:mfn-borel-version). Then $x \mapsto g(\langle x, u \rangle)$ is Borel. The next lemma shows that the set of $x$ with $\langle x, u \rangle \in Z$ is null. So $x \mapsto f(\langle x, u \rangle)$ is measurable too, and the integrals below do not depend on the version.

::: lemma lem:jhne-slab (Null slabs) {lean="none: a small lemma about Lebesgue measure that only this proof uses"}
Let $Z \subseteq \mathbb{R}$ be a null set and let $u$ be a unit vector. Then $\{ x \in \mathbb{R}^n : \langle x, u \rangle \in Z \}$ is a null set.
:::

::: proof
First let $u = e_1$. Let $\varepsilon > 0$ and $N \ge 1$. By @thm:omeas-regularity there is an open set $U \supseteq Z$ with $m(U) < \varepsilon$, and $U$ is the union of disjoint open intervals with the total length $m(U)$. The boxes $I \times [-N, N]^{n-1}$, with $I$ one of these intervals, cover the set $Z_N = \{ x : x_1 \in Z, \ |x_j| \le N \text{ for } j \ge 2 \}$, and their volumes add up to less than $\varepsilon (2N)^{n-1}$. So $Z_N$ is null, and the union $Z \times \mathbb{R}^{n-1}$ of the sets $Z_N$ is null. For a general $u$, let $R$ be an orthogonal matrix with $Re_1 = u$. Since $\langle Ry, u \rangle = \langle y, R^T u \rangle = y_1$, our set is $R(Z \times \mathbb{R}^{n-1})$, and it is null by @prop:cvar-rotation.
:::

::: theorem thm:jhne-brascamp-lieb (Geometric Brascamp-Lieb inequality) {lean="none: Mathlib has ENNReal.lintegral_mul_le_Lp_mul_Lq, the case of Hölder, and not this inequality"}
Let $u_1, \dots, u_m \in \mathbb{R}^n$ be unit vectors and $c_1, \dots, c_m > 0$ with $\sum_i c_i u_i u_i^T = I$. Then for all integrable functions $f_i : \mathbb{R} \to [0, \infty)$,
$$ \int_{\mathbb{R}^n} \prod_{i=1}^m f_i(\langle x, u_i \rangle)^{c_i} \, dx \le \prod_{i=1}^m \Big( \int_{\mathbb{R}} f_i \Big)^{c_i} . $$ {#eq:jhne-bl}
:::

The inequality @eq:jhne-bl is the **geometric Brascamp-Lieb inequality**. For $f_i(t) = e^{-\pi t^2}$ both sides equal $1$.

The plan of the proof:

1. For $f_i$ that are positive and continuous on an open interval and $0$ outside, with $\int f_i = 1$, a map $\Phi$ moves the left side into the integral of a Gaussian function.
2. For general $f_i$, functions of step 1 approach $f_i$ from above, and monotone convergence ends the proof.

::: proof
*The Gaussian case.* Since $\sum_i c_i \langle x, u_i \rangle^2 = |x|^2$, the left side is $\int e^{-\pi |x|^2} \, dx = \pi^{-n/2} \int e^{-|y|^2} \, dy = 1$ (@thm:cvar-linear, @prop:cvar-gaussian). The same computation for $n = 1$ gives $\int e^{-\pi t^2} \, dt = 1$, so the right side is $1$.

*Step 1.* Let $G(s) = \int_{-\infty}^s e^{-\pi r^2} \, dr$, a strictly increasing $C^1$ bijection from $\mathbb{R}$ onto $(0, 1)$ with $G'(s) = e^{-\pi s^2}$. Let each $f_i$ be positive and continuous on an open interval $J_i$, $0$ outside $J_i$, with $\int f_i = 1$. Then $F_i(t) = \int_{-\infty}^t f_i$ is a strictly increasing $C^1$ bijection from $J_i$ onto $(0, 1)$ with $F_i' = f_i$. So $T_i = G^{-1} \circ F_i$ is a $C^1$ bijection from $J_i$ onto $\mathbb{R}$ with $T_i' > 0$, and differentiating $G(T_i(t)) = F_i(t)$ gives
$$ f_i(t) = T_i'(t) \, e^{-\pi T_i(t)^2} \qquad (t \in J_i) . $$ {#eq:jhne-transport}
@fig:jhne-transport shows such a map. The set $\Omega = \{ x : \langle x, u_i \rangle \in J_i \text{ for all } i \}$ is open and convex, and the left side of @eq:jhne-bl is $0$ outside $\Omega$. For $x \in \Omega$ let
$$ \Phi(x) = \sum_i c_i T_i(\langle x, u_i \rangle) u_i , \qquad D\Phi(x) = \sum_i c_i T_i'(\langle x, u_i \rangle) u_i u_i^T . $$
For $y \ne 0$, $\langle D\Phi(x) y, y \rangle = \sum_i c_i T_i'(\langle x, u_i \rangle) \langle y, u_i \rangle^2 > 0$, since $\sum_i c_i \langle y, u_i \rangle^2 = |y|^2 > 0$. So $D\Phi(x)$ is positive definite. The map $\Phi$ is injective: for $x \ne y$ in $\Omega$ let $z = y - x$ and $g(s) = \langle \Phi(x + sz), z \rangle$ on $[0, 1]$. Then $g'(s) = \langle D\Phi(x + sz) z, z \rangle > 0$, so $\langle \Phi(y) - \Phi(x), z \rangle = g(1) - g(0) > 0$. At each point of $\Omega$, @thm:inverse-function gives an open set around the point that $\Phi$ maps onto an open set, with a $C^1$ inverse. So $V = \Phi(\Omega)$ is open, and since $\Phi$ is injective, $\Phi$ is a $C^1$ diffeomorphism from $\Omega$ onto $V$. Part 2 of @thm:cvar-change-of-variables gives
$$ \int_\Omega e^{-\pi |\Phi(x)|^2} \det D\Phi(x) \, dx = \int_V e^{-\pi |y|^2} \, dy \le 1 . $$
By @lem:jhne-determinant with $t_i = T_i'(\langle x, u_i \rangle)$ and with $t_i = T_i(\langle x, u_i \rangle)$, the integrand on the left is at least
$$ \prod_i e^{-\pi c_i T_i(\langle x, u_i \rangle)^2} \prod_i T_i'(\langle x, u_i \rangle)^{c_i} = \prod_i f_i(\langle x, u_i \rangle)^{c_i} , $$
by @eq:jhne-transport. So the left side of @eq:jhne-bl is at most $1$, the right side.

*Step 2.* Both sides of @eq:jhne-bl are multiplied by $\prod_i \lambda_i^{c_i}$ when each $f_i$ is multiplied by $\lambda_i > 0$. If $\int f_j = 0$ for some $j$, then $f_j = 0$ outside a null set $Z$, and the left integrand is $0$ outside the null set of @lem:jhne-slab, so the left side is $0$. So we may assume $\int f_i = 1$ for all $i$, and by @prop:mfn-borel-version and @lem:jhne-slab that each $f_i$ is a Borel function.

Fix $i$ and write $f = f_i$. By @thm:mfn-simple-approx there are simple functions $0 \le \varphi_1 \le \varphi_2 \le \dots$ with the limit $f$. Each difference $\varphi_k - \varphi_{k-1}$ is a sum of terms $t \mathbf{1}_E$ with $t > 0$, so $f = \sum_{k \ge 1} t_k \mathbf{1}_{E_k}$ with $t_k > 0$ and measurable sets $E_k$, and $\sum_k t_k m(E_k) = 1$ (@prop:mct-series). Let $\varepsilon > 0$. By @thm:omeas-regularity there are open sets $U_k \supseteq E_k$ with $t_k m(U_k \setminus E_k) < 2^{-k} \varepsilon$. For an open set $U \ne \mathbb{R}$ and $N \ge 1$ let $\psi_{U, N}(t) = \min\{ 1, N \operatorname{dist}(t, \mathbb{R} \setminus U) \}$, and let $\psi_{\mathbb{R}, N} = 1$. These functions are continuous, and they increase with $N$ to $\mathbf{1}_U$. Let
$$ h_N = \sum_{k=1}^N t_k \psi_{U_k, N} + \varepsilon e^{-\pi t^2} . $$
Then $h_N$ is positive and continuous on $J = \mathbb{R}$, it increases with $N$, and its limit is $g + \varepsilon e^{-\pi t^2} \ge f$ with $g = \sum_k t_k \mathbf{1}_{U_k}$. Also $\int h_N \le \int g + \varepsilon \le 1 + 2\varepsilon$.

Do this for each $i$. Step 1, applied to $h_{i, N} / \int h_{i, N}$, gives
$$ \int_{\mathbb{R}^n} \prod_i h_{i, N}(\langle x, u_i \rangle)^{c_i} \, dx \le \prod_i \Big( \int h_{i, N} \Big)^{c_i} \le (1 + 2\varepsilon)^{\sum_i c_i} = (1 + 2\varepsilon)^n . $$
The integrands increase with $N$, and their limit is at least $\prod_i f_i(\langle x, u_i \rangle)^{c_i}$. By @thm:mct-monotone the left side of @eq:jhne-bl is at most $(1 + 2\varepsilon)^n$. Let $\varepsilon \to 0$.
:::

::: figure fig:jhne-transport {fig=g26-jhne-transport width=0.85}
The map $T$ of step 1 for $f(t) = e^{-t}$ on $J = (0, \infty)$. Top: the density $f$. Bottom: the Gaussian density $e^{-\pi s^2}$. The point $t$ goes to the point $T(t)$ with the same area to its left, shown for $t = 0.5$ and $t = 1.5$.
:::

For $n = 1$ and all $u_i = 1$ the condition reads $\sum_i c_i = 1$, and the theorem is Hölder's inequality (@exr:jhne-holder). In the plane, the three unit vectors $u_i$ at the angles $2\pi/3$ apart with $c_i = 2/3$ satisfy the condition, as in Section 9.1. For $f_i = e^{-\pi t^2}$ the theorem holds with equality, so the constant $1$ in @eq:jhne-bl is the best one. @exr:jhne-three-directions turns this case into a sharp inequality for convolutions.

::: check chk:jhne-brascamp-lieb

1. Check @eq:jhne-cauchy-binet for $n = 1$.
2. Compute $\sum_{I \ni 1} w_I$ for the cube decomposition with $n = 2$: $u = \pm e_1, \pm e_2$, all $c_i = 1/2$.
3. Why does @thm:jhne-brascamp-lieb for an orthonormal basis $u_i = e_i$, $c_i = 1$, follow from Tonelli's theorem?
:::
