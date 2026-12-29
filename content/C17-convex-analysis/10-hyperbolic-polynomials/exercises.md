---
title: Exercises
---

::: exercise exr:hpbl-quadratic {level=1}
Let $Q \in \mathbb{S}^n$, $q(x) = x^{\mathsf T} Q x$ and $q(e) > 0$. Show that $q$ is hyperbolic in the direction $e$ if and only if $(x^{\mathsf T} Q e)^2 \ge q(x) \, q(e)$ for all $x \in \mathbb{R}^n$. Find the two eigenvalues of $x$.
:::

::: exercise exr:hpbl-eigen {level=1}
Let $x = (3, 1, 0)$. Find the eigenvalues of $x$ for $e_3$, $e_2$ and $e_1$ on $\mathbb{R}^3$ in the direction $\mathbf{1}$, and check the interlacing of @prop:hpbl-derivative.
:::

::: exercise exr:hpbl-intersection {level=1}
Let $p$ and $q$ be hyperbolic in the direction $e$ on $\mathbb{R}^n$, both of degree $\ge 1$. Show that $p q$ is hyperbolic in the direction $e$, and that $\Lambda_+(p q, e) = \Lambda_+(p, e) \cap \Lambda_+(q, e)$.
:::

::: exercise exr:hpbl-curves {level=1}
Which of these polynomials on $\mathbb{R}^3$ are hyperbolic in the given direction? Draw the zero set in the plane $x = 1$ for the first two and in the plane $y + z = 2$ for the third.

1. $x (x^2 - y^2 - z^2)$ in the direction $(1, 0, 0)$.
2. $x^2 - 2 y^2 + z^2$ in the direction $(1, 0, 0)$.
3. $y z - x^2$ in the direction $(0, 1, 1)$.
:::

::: exercise exr:hpbl-signature {level=2}
Let $Q \in \mathbb{S}^n$, $q(x) = x^{\mathsf T} Q x$ and $q(e) > 0$. Show that $q$ is hyperbolic in the direction $e$ if and only if $Q$ has exactly one positive eigenvalue. Hint: use @exr:hpbl-quadratic, and compare dimensions of subspaces on which $q > 0$ and $q \le 0$.
:::

::: exercise exr:hpbl-product {level=2}
Let $p$ be hyperbolic in the direction $e$ on $\mathbb{R}^n$ and $q$ hyperbolic in the direction $f$ on $\mathbb{R}^k$. Show that $r(x, y) = p(x) q(y)$ is hyperbolic in the direction $(e, f)$ on $\mathbb{R}^{n+k}$, that $\lambda(x, y)$ lists the entries of $\lambda(x)$ and $\lambda(y)$, and that $\Lambda_+(r, (e, f)) = \Lambda_+(p, e) \times \Lambda_+(q, f)$.
:::

::: exercise exr:hpbl-monotone {level=2}
Let $p$ be hyperbolic in the direction $e$, of degree $m$, and let $y \in \Lambda_+$. Show that $\sigma_k(x + y) \ge \sigma_k(x)$ for every $x$ and $1 \le k \le m$. Hint: a convex function $g$ with $g(s x) = s g(x)$ for $s \ge 0$ satisfies $g(x) \le g(x + y) + g(-y)$.
:::

::: exercise exr:hpbl-newton {level=2}
Let $u \in \mathbb{R}^m$ and $\varepsilon_k = E_k(u) / \binom{m}{k}$. Prove Newton's inequalities $\varepsilon_k^2 \ge \varepsilon_{k-1} \varepsilon_{k+1}$ for $1 \le k \le m - 1$. Hint: the polynomial $g(t) = \prod_i (t + u_i)$ has only real roots; take $m - k - 1$ derivatives, reverse the order of the coefficients, and take $k - 1$ more derivatives.
:::

::: exercise exr:hpbl-sturm {level=2 compute=true}
For a real polynomial $f$, the *Sturm sequence* is $f_0 = f$, $f_1 = f'$ and $f_{i+1} = -(\text{remainder of } f_{i-1} \text{ divided by } f_i)$, until the remainder is zero. Sturm's theorem says that the number of distinct real roots of $f$ is $V(-\infty) - V(+\infty)$, where $V$ counts the changes of sign in the sequence.

1. By hand, count the real roots of $t^4 - 1$ and of $e_2((1, 2, 3) - t \mathbf{1})$ in this way.
2. With the programs in `examples/C17/hyperbolic/`, check that $t \mapsto e_3(x - t \mathbf{1})$ has three real roots, with multiplicity, for 1000 random integer points $x \in \mathbb{Z}^5$.
3. Check that $t \mapsto q(x - t (0, 0, 1))$ has fewer than four real roots at $x = (1, 0, 0)$ for $q = x_3^4 - x_1^4 - x_2^4$.
:::

::: exercise exr:hpbl-minkowski {level=2}
Let $X \succ 0$ and $Y \succeq 0$ in $\mathbb{S}^d$. Show that $\det(X + Y)^{1/d} = \det(X)^{1/d} + \det(Y)^{1/d}$ if and only if $Y = c X$ for some $c \ge 0$.
:::

::: exercise exr:hpbl-rank-one {level=2}
Prove that $\det(D + u v^{\mathsf T}) = \det(D) (1 + v^{\mathsf T} D^{-1} u)$ for an invertible $D$ and vectors $u, v$. Use it to prove @prop:hpbl-elementary-determinant again when all $x_i \ne 0$, and then for all $x$.
:::

::: exercise exr:hpbl-lineality {level=3 source=garding1959}
Let $p$ be hyperbolic in the direction $e$, of degree $m \ge 1$, and let $L = \{ v : \lambda(v) = 0 \}$. Show that $v \in L$ if and only if $p(x + s v) = p(x)$ for all $x \in \mathbb{R}^n$ and $s \in \mathbb{R}$. Deduce that $L$ is a linear subspace and that $\Lambda_+ + L = \Lambda_+$. Hint: for $x \in \Lambda_{++}$ use @eq:hpbl-line and @rem:hpbl-lines in the direction $x$.
:::

::: exercise exr:hpbl-derivative-sdp {level=3}
Let $p = \det$ on $\mathbb{S}^3$ and $e = I$. Show that $\Lambda_+(D_I p, I) = \{ X : \operatorname{tr} X \ge \lVert X \rVert_F \}$, where $\lVert X \rVert_F^2 = \operatorname{tr}(X^2)$. So this derivative cone is a Lorentz cone. Give a point of it outside $\mathbb{S}^3_+$.
:::

::: exercise exr:hpbl-permanent {level=3 source=gurvits2008}
Let $A$ be a doubly stochastic $3 \times 3$ matrix with positive entries, and $p(x) = \prod_{i=1}^3 (a_{i1} x_1 + a_{i2} x_2 + a_{i3} x_3)$. Follow Gurvits's proof of van der Waerden's bound $\operatorname{per} A \ge 3!/3^3 = \frac29$ for this case.

1. Show that $\operatorname{per} A = \partial_1 \partial_2 \partial_3 p$ and that $p(x) \ge x_1 x_2 x_3$ for $x \in \mathbb{R}^3_+$. Hint: $\log$ is concave.
2. Let $b_i > 0$, $a_i \ge 0$ and $R(t) = \prod_{i=1}^3 (b_i + a_i t) \ge c t$ for all $t > 0$. Show that $R'(0) \ge \frac49 c$. Hint: compare $R$ with $R(0) (1 + s t / 3)^3$, where $s = R'(0)/R(0)$.
3. Let $r = \partial_3 p$. Show that $r$ is hyperbolic in the direction $\mathbf{1}$. Hint: $(0, 0, 1) \in \Lambda_{++}(p, \mathbf{1})$; use @prop:hpbl-derivative, @prop:hpbl-nested and @thm:hpbl-garding.
4. Let $q(x_1, x_2) = r(x_1, x_2, 0) = \alpha x_1^2 + \beta x_1 x_2 + \gamma x_2^2$. Show that $\beta = \operatorname{per} A$, $\beta^2 \ge 4 \alpha \gamma$ by @exr:hpbl-signature, and $q(x_1, x_2) \ge \frac49 x_1 x_2$ for $x_1, x_2 > 0$. Conclude.
:::

::: exercise exr:hpbl-mixed {level=3 source=garding1959}
Let $p$ be hyperbolic in the direction $e$, of degree $m \ge 1$. Its *polarization* is $P(x^1, \dots, x^m) = \frac{1}{m!} \partial_{s_1} \cdots \partial_{s_m} p(s_1 x^1 + \dots + s_m x^m)$. Prove Gårding's inequality: for $x^1, \dots, x^m \in \Lambda_{++}$,
$$ P(x^1, \dots, x^m) \ge p(x^1)^{1/m} \cdots p(x^m)^{1/m} . $$
Hint: show $\frac1m D_a p(y) \ge p(a)^{1/m} p(y)^{(m-1)/m}$ for $a, y \in \Lambda_{++}$, and use induction on $m$ with $q = \frac1m D_{x^1} p$.
:::

::: exercise exr:hpbl-branden {level=4 source=branden2011}
This exercise proves the second claim of @thm:hpbl-branden. Let $M$ be a matroid of rank $r$ on $\{ 1, \dots, n \}$ with rank function $r_M$ and basis generating polynomial $h_M(x) = \sum_B \prod_{i \in B} x_i$. Write $\mathbf{1}_S = \sum_{i \in S} \delta_i$ and $\mathbf{1} = (1, \dots, 1)$.

1. For hermitian $d \times d$ matrices $G \succ 0$ and $B \succeq 0$, show that $t \mapsto \det(G + t B)$ has degree $\operatorname{rank} B$.
2. Show that $t \mapsto h_M(\mathbf{1} + t \mathbf{1}_S)$ has degree $r_M(S)$.
3. Suppose $h_M^N = \det(\sum_i x_i B_i)$ with hermitian $B_i \succeq 0$ and $\sum_i B_i \succ 0$. Show that $N r_M(S) = \dim \sum_{i \in S} \operatorname{range} B_i$ for all $S$.
4. Prove Ingleton's inequality for subspaces $A, B, C, D$ of a vector space, with $\dim(A + B)$ written $d(AB)$ and so on:
$$ d(A) + d(B) + d(ABC) + d(ABD) + d(CD) \le d(AB) + d(AC) + d(AD) + d(BC) + d(BD) . $$
5. Let $f^N = \det(I + \sum_i x_i A_i)$ with hermitian $A_i$, for the $f$ of @thm:hpbl-branden. Show that $A_i \succeq 0$, that $\sum_i A_i$ is an orthogonal projection of rank $4 N$, and that $h_{V_8}^N$ has a representation as in part 3. Hint: put $x = t \delta_i$ and $x = t \mathbf{1}$.
6. In the Vámos matroid $V_8$ of rank 4, the pairs $S_1 = \{ 5, 6 \}$, $S_2 = \{ 7, 8 \}$, $S_3 = \{ 1, 4 \}$, $S_4 = \{ 2, 3 \}$ have rank 2. The unions $S_1 \cup S_2$ and $S_i \cup S_j \cup S_k$ have rank 4, and the other unions of two pairs have rank 3. Conclude. Hint: in part 4 let $A, B, C, D$ belong to $S_3, S_4, S_1, S_2$, in this order.
:::

::: exercise exr:hpbl-lean {level=2 lean=true}
In Lean with Mathlib, a real symmetric matrix is `X : Matrix n n ℝ` with `X.IsHermitian`, and `X.charpoly` is $\det(t I - X)$. Prove that every complex root of the characteristic polynomial is real, so $\det$ is hyperbolic in the direction $I$. Hint: `Matrix.IsHermitian.charpoly_eq`.
```lean
theorem hpbl_det_hyperbolic {n : Type*} [Fintype n] [DecidableEq n]
    (X : Matrix n n ℝ) (hX : X.IsHermitian) (z : ℂ)
    (hz : (X.charpoly.map (algebraMap ℝ ℂ)).IsRoot z) : z.im = 0
```
:::

## Talk about it

- A polynomial is hyperbolic when every line in one direction meets its zero set in the full number of points. Which other facts in this chapter are statements about lines?
- Gårding's theorem gets convexity from a count of roots. Where else does counting roots in a half-plane give geometry?
- The barrier $-\log p$ has parameter $m$, the degree. Why might a polynomial of smaller degree for the same cone give a faster method?
- The generalized Lax conjecture asks whether hyperbolic programs are semidefinite programs in disguise. What would change in practice if the answer were yes, and what if it were no?
