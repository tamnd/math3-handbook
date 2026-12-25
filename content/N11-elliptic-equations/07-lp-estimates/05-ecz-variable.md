---
title: Variable coefficients
---

## Strong solutions

Let $U \subseteq \mathbb{R}^n$ be open and let
$$ Lu = -\sum_{i,j} a_{ij} \, \partial_{ij} u + b \cdot \nabla u + cu $$ {#eq:ecz-operator}
be an operator in nondivergence form. In this section the matrix $A = (a_{ij})$ is symmetric, satisfies @eq:ewk-elliptic and is uniformly continuous. Let $\omega$ be its [[modulus-of-continuity|modulus of continuity]]: $|A(x) - A(y)| \le \omega(|x - y|)$ with $\omega(s) \to 0$ as $s \to 0$, where $|A|$ is the root of the sum of the squares of the entries. The functions $b$ and $c$ are only measurable, with $|b| + |c| \le \Lambda$.

A **strong solution** of $Lu = f$ is a function $u$ that is in $W^{2,p}(V)$ for every open $V \Subset U$, with $Lu = f$ almost everywhere in $U$. It lies between the classical solutions, which are in $C^2$, and the weak solutions of Chapter 3, which need the divergence form.

The estimates of this section say that $\lVert D^2 u \rVert_p$ is bounded by the norms of $f$ and of $u$. As in Chapter 6 we freeze $A$ at a point. There is one difference. For the Schauder estimate the coefficients had to be Hölder continuous, because their error had to be smaller than a power of the radius. Here the error only has to be small. So continuity is enough.

::: lemma lem:ecz-small-support (Functions with small support)
Let $1 < p < \infty$. There is a radius $r_0 > 0$ that depends only on $n$, $p$, $a_0$, $a_1$ and $\omega$ with the following property. Let $Q$ be a cube of a side of at most $2 r_0$. Let $v \in W^{2,p}(\mathbb{R}^n)$ be $0$ outside $Q$, with $Q \subset U$. Or let $v \in W^{2,p}(\mathbb{R}^n_+)$ be $0$ outside $Q$ and have the trace $0$ on $\{ x_n = 0 \}$, with $Q \cap \mathbb{R}^n_+ \subset U$. Then
$$ \lVert D^2 v \rVert_p \le 2 C_0 \, \lVert A : D^2 v \rVert_p , $$ {#eq:ecz-small-support}
with the constant $C_0$ of @eq:ecz-constant and @eq:ecz-half-space.
:::

::: proof
Let $x_0$ be a point of $Q$ in $U$, and $A_0 = A(x_0)$. On $Q \cap U$ we have $|A - A_0| \le \omega(2 r_0 \sqrt n)$. From $A_0 : D^2 v = A : D^2 v + (A_0 - A) : D^2 v$ and @eq:ecz-constant or @eq:ecz-half-space
$$ \lVert D^2 v \rVert_p \le C_0 \lVert A : D^2 v \rVert_p + C_0 \, \omega(2 r_0 \sqrt n) \, \lVert D^2 v \rVert_p . $$
Choose $r_0$ with $C_0 \, \omega(2 r_0 \sqrt n) \le \frac12$. The norm on the right is finite, so it can be absorbed.
:::

We also need @lem:esm-interpolation with an explicit constant. A tiling gives it. Cut a cube or a box into small cubes and use the lemma on each of them.

::: lemma lem:ecz-tiling (Interpolation on cubes)
Let $1 \le p < \infty$. Let $E$ be a cube of side $2r$, or the half of it where $x_n > 0$ if its center is on $\{ x_n = 0 \}$. For $0 < \varepsilon \le r$ and $u \in W^{2,p}(E)$
$$ \lVert \nabla u \rVert_{L^p(E)} \le \varepsilon \, \lVert D^2 u \rVert_{L^p(E)} + \frac C\varepsilon \, \lVert u \rVert_{L^p(E)} , $$ {#eq:ecz-tiling}
where $C$ depends only on $n$ and $p$.
:::

::: proof
Take an integer $m$ with $\frac\varepsilon2 \le \frac rm \le \varepsilon$. Then $E$ is a union of cubes $E_k$ of the side $\delta = \frac rm$ without common interior points. By @lem:esm-interpolation for the unit cube with $\varepsilon = 1$ and a change of scale
$$ \lVert \nabla u \rVert_{L^p(E_k)} \le \delta \lVert D^2 u \rVert_{L^p(E_k)} + \frac C\delta \lVert u \rVert_{L^p(E_k)} . $$
Take the $p$-th powers, sum over $k$ and use Minkowski's inequality for the sum.
:::

## Inside

::: theorem thm:ecz-interior (Interior estimate)
Let $1 < p < \infty$, let $V$ and $U$ be open with a distance $d > 0$ from $V$ to the complement of $U$, and let $u \in L^p(U)$ be a strong solution of $Lu = f$ in $U$ with $f \in L^p(U)$. Then
$$ \lVert u \rVert_{W^{2,p}(V)} \le C \big( \lVert u \rVert_{L^p(U)} + \lVert f \rVert_{L^p(U)} \big) , $$ {#eq:ecz-interior}
where $C$ depends only on $n$, $p$, $a_0$, $a_1$, $\Lambda$, $\omega$ and $d$.
:::

::: proof
*One cube.* For a point $x_0$ and $s > 0$ let $Q_s$ be the cube with center $x_0$ and side $2s$. Let $r \le \min(r_0, 1)$ with $\bar Q_r \subset U$, and let $\frac12 \le s < t \le \frac34$. Take $\zeta \in C_c^\infty(Q_{tr})$ with $\zeta = 1$ on $Q_{sr}$, $|\nabla \zeta| \le \frac{C}{(t - s) r}$ and $|D^2 \zeta| \le \frac{C}{(t - s)^2 r^2}$. Then
$$ A : D^2 (\zeta u) = \zeta \, A : D^2 u + 2 A \nabla \zeta \cdot \nabla u + u \, A : D^2 \zeta , \qquad A : D^2 u = b \cdot \nabla u + cu - f . $$ {#eq:ecz-cutoff}
With @lem:ecz-small-support for $v = \zeta u$ and $(t - s) r \le 1$
$$ \lVert D^2 u \rVert_{L^p(Q_{sr})} \le C \lVert f \rVert_{L^p(Q_r)} + \frac{C_1}{(t - s) r} \lVert \nabla u \rVert_{L^p(Q_{tr})} + \frac{C}{(t - s)^2 r^2} \lVert u \rVert_{L^p(Q_r)} . $$
Use @lem:ecz-tiling on $Q_{tr}$ with $\varepsilon = \frac{(t - s) r}{2 C_1}$, where we may assume $C_1 \ge 1$. The function $h(s) = \lVert D^2 u \rVert_{L^p(Q_{sr})}$ satisfies
$$ h(s) \le \tfrac12 h(t) + C (t - s)^{-2} \big( \lVert f \rVert_{L^p(Q_r)} + r^{-2} \lVert u \rVert_{L^p(Q_r)} \big) \qquad \text{for } \tfrac12 \le s < t \le \tfrac34 . $$
By @lem:esc-absorb $h(\frac12)$ is bounded by a multiple of the bracket. With @lem:ecz-tiling on $Q_{r/2}$ the gradient is bounded too:
$$ \lVert u \rVert_{W^{2,p}(Q_{r/2})} \le C r^{-2} \big( \lVert u \rVert_{L^p(Q_r)} + \lVert f \rVert_{L^p(Q_r)} \big) . $$ {#eq:ecz-one-cube}

*All cubes.* Let $r = \min \big( r_0, 1, \frac{d}{2\sqrt n} \big)$. Cover $\mathbb{R}^n$ by a grid of closed cubes of side $r$, and let $x_0$ go through the centers of those that meet $V$. Then $\bar Q_r(x_0) \subset U$, and each point is in at most $3^n$ of the larger cubes. Take the $p$-th power of @eq:ecz-one-cube and sum.
:::

## Up to the boundary

A boundary is *of class $C^2$* if the functions $\psi$ in @def:esb-lipschitz-domain can be chosen of class $C^2$.

::: theorem thm:ecz-global (Global estimate)
Let $U$ be bounded with a boundary of class $C^2$, and let $1 < p < \infty$. Let $A$ be continuous on $\bar U$. For all $u \in W^{2,p}(U) \cap W_0^{1,p}(U)$
$$ \lVert u \rVert_{W^{2,p}(U)} \le C \big( \lVert u \rVert_{L^p(U)} + \lVert Lu \rVert_{L^p(U)} \big) , $$ {#eq:ecz-global}
where $C$ depends only on $U$, $p$, $a_0$, $a_1$, $\Lambda$ and $\omega$.
:::

::: proof
Let $f = Lu$. As for @thm:esc-global we need the half-ball, the flat map and a cover.

*A half-cube.* Let the center $x_0$ of $Q_r$ be on $\{ x_n = 0 \}$, let $Q_s^+ = \{ x \in Q_s : x_n > 0 \}$ and let $u \in W^{2,p}(Q_r^+)$ have the trace $0$ on the flat side. The function $\zeta u$ of the last proof has trace $0$ on $\{ x_n = 0 \}$. Now @lem:ecz-small-support, @lem:ecz-tiling and @lem:esc-absorb give @eq:ecz-one-cube for $Q_{r/2}^+$ and $Q_r^+$, with the same proof.

*Flattening.* Let $x_0 \in \partial U$, and let $\Phi$ be the map of @eq:edq-flatten. It is of class $C^2$, and so is $\Psi = \Phi^{-1}$. Let $w = u \circ \Phi$. By @prop:esb-change for $u$ and for its derivatives, $w \in W^{2,p}$, and the formula @eq:esc-chain holds almost everywhere. So $\tilde L w = f \circ \Phi$ with the coefficients @eq:esc-flat-operator. The $\tilde a_{kl}$ are continuous, because only first derivatives of $\Psi$ are in them. The second derivatives of $\Psi$ are in $\tilde b$, and they are bounded. This is all that we need. The trace of $w$ on the flat side is $0$ by @thm:esb-trace-kernel.

*The cover.* By compactness finitely many sets $\Phi(Q_{r/2}^+)$ cover the part of $U$ at a distance of less than some $d > 0$ from $\partial U$. On each of them $u$ is bounded in $W^{2,p}$ by the right side of @eq:ecz-global. The rest of $U$ is a set $V$ as in @thm:ecz-interior.
:::

Both theorems are *a priori* estimates. They say nothing about the existence of $u$. As in Chapter 6 the term $\lVert u \rVert_p$ is needed if the homogeneous problem has a nonzero solution. If it has none, the term can be left out.

::: corollary cor:ecz-uniqueness (No term with $u$)
In @thm:ecz-global let $u = 0$ be the only function in $W^{2,p}(U) \cap W_0^{1,p}(U)$ with $Lu = 0$. Then there is a constant $C$ with
$$ \lVert u \rVert_{W^{2,p}(U)} \le C \, \lVert Lu \rVert_{L^p(U)} \qquad \text{for all } u \in W^{2,p}(U) \cap W_0^{1,p}(U) . $$ {#eq:ecz-uniqueness}
:::

::: proof
If not, there are $u_k$ in this space with $\lVert u_k \rVert_{W^{2,p}} = 1$ and $\lVert L u_k \rVert_p \to 0$. By @thm:esm-rellich-kondrachov for $u_k$ a subsequence converges in $L^p(U)$. By @eq:ecz-global for the differences $u_k - u_l$ it is a Cauchy sequence in $W^{2,p}(U)$. The limit $u$ is in the space, $Lu = 0$ and $\lVert u \rVert_{W^{2,p}} = 1$. This contradicts the hypothesis.
:::

This proof gives no value for $C$. For $c \ge 0$ the hypothesis is true. The proof for general coefficients and $p \ge n$ comes in Chapter 10, with a maximum principle for strong solutions.

::: pitfall pit:ecz-discontinuous (Jumps in the coefficients)
Continuity of $A$ cannot be left out. Let $A(x) = I + \beta \, \frac{x \otimes x}{|x|^2}$ with $\beta > -1$, which has a jump at $0$ only. For $u = |x|^\alpha$ we have $A : D^2 u = \alpha \, |x|^{\alpha - 2} \big( (1 + \beta)(\alpha - 1) + n - 1 \big)$. This is $0$ for $\alpha = 1 - \frac{n-1}{1+\beta}$. If $\beta$ is large, $\alpha$ is in $(0, 1)$ and close to $1$. So $u$ and the constant $1$ are two solutions of $A : D^2 u = 0$ in $B_1$ with the same boundary values, and both are in $W^{2,p}(B_1)$ for $p < \frac{n}{2-\alpha}$. Uniqueness is lost for these $p$, and @eq:ecz-uniqueness too.
:::

::: check chk:ecz-variable
1. Which hypotheses on $A$, $b$ and $c$ does @thm:ecz-interior need, and which does @thm:esc-interior need?
2. Verify the formula for $A : D^2 u$ in @pit:ecz-discontinuous.
3. Let $n = 3$ and $\beta = 7$ in @pit:ecz-discontinuous. For which $p$ is $u \in W^{2,p}(B_1)$?
4. Where does the proof of @thm:ecz-global use that $u$ has trace $0$?
:::
