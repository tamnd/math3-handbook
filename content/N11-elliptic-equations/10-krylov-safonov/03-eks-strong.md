---
title: Strong solutions
---

## Uniqueness

Let $U \subset \mathbb{R}^n$ be bounded and open, and let $L$ be the operator @eq:ecz-operator,
$$ Lu = -A : D^2 u + b \cdot \nabla u + cu , $$ {#eq:eks-operator}
where $A$ is measurable with the bounds $a_0$ and $a_1$, and $b$ and $c$ are measurable and bounded. The Alexandrov maximum principle compares two functions with rough second derivatives as easily as @cor:emx-comparison compares two functions of class $C^2$.

::: corollary cor:eks-uniqueness (Comparison and uniqueness)
Let $c \ge 0$, and let $u, v \in W^{2,n}_{\mathrm{loc}}(U) \cap C(\bar U)$ with $Lu \le Lv$ almost everywhere in $U$ and $u \le v$ on $\partial U$. Then $u \le v$ in $U$. In particular, for each $f$ and each $g$ there is at most one $u \in W^{2,n}_{\mathrm{loc}}(U) \cap C(\bar U)$ with $Lu = f$ almost everywhere in $U$ and $u = g$ on $\partial U$.
:::

::: proof
The function $w = u - v$ satisfies $Lw \le 0$, and $w \le 0$ on $\partial U$. @prop:eks-abp-drift with $f = 0$ and $m = 0$ gives $\max w \le 0$. For $b = 0$ @thm:eks-abp is enough. Two solutions of the Dirichlet problem are compared in both orders.
:::

No continuity of $A$ is needed. Together with @prop:eks-nonuniqueness this answers the question of @sec:eks-opening: among the spaces $W^{2,p}$ the space $W^{2,n}$ is the largest one that gives uniqueness for all bounded measurable $A$.

If $c$ is negative somewhere, uniqueness can fail, as for $-u'' - u = 0$ on $(0, \pi)$. But it holds if the domain is small enough.

::: proposition prop:eks-small-volume (Small volume)
Let $u \in W^{2,n}_{\mathrm{loc}}(U) \cap C(\bar U)$ with $Lu \le 0$ almost everywhere in $U$ and $u \le 0$ on $\partial U$. Here $c$ may have any sign. Let $d$ be the diameter of $U$ and $C$ the constant of @prop:eks-abp-drift. If
$$ C \, d \, |U|^{1/n} \, \sup_U c_- < 1 , $$ {#eq:eks-small-volume}
then $u \le 0$ in $U$.
:::

The proof is short (@exr:eks-small-volume). Chapter 5 proved the same for $-\Delta$ and weak solutions in @prop:emx-small-volume, with the Poincaré inequality. The new point is that $A$ and $b$ are only measurable, and there is no divergence form.

::: example ex:eks-small (How small?)
Let $A = I$, $b = 0$ and $c = -\kappa$ with a constant $\kappa > 0$. Then we can take $C = C_n$ from @eq:eks-abp. In dimension $1$ on an interval of length $l$ we have $C_1 = \frac12$, and @eq:eks-small-volume says $\kappa \, l^2 < 2$. The exact condition is $\kappa \, l^2 < \pi^2$. For a disc of radius $R$ in the plane $C_2 = \frac{1}{2 \sqrt\pi}$, $d = 2R$ and $|U|^{1/2} = \sqrt\pi \, R$. So @eq:eks-small-volume says $\kappa R^2 < 1$, and the exact condition is $\kappa R^2 < 5.783$, the first eigenvalue of the unit disc. The bound is not sharp, but the same number works for all matrices with $a_0 = 1$ if $b = 0$.
:::

## The Dirichlet problem

In @sec:ecz-solvability we solved $-\Delta u = f$ in $W^{2,p}$, and for general coefficients one step was missing: the uniqueness that @cor:ecz-uniqueness needs. Now we have it for $p \ge n$.

::: theorem thm:eks-solvability (The Dirichlet problem for strong solutions)
Let $U$ be bounded with a boundary of class $C^\infty$, and let $p \ge n$ with $1 < p < \infty$. Let $A$ be symmetric and continuous on $\bar U$ with the bounds $a_0$ and $a_1$. Let $b$ and $c$ be measurable and bounded, with $c \ge 0$. For each $f \in L^p(U)$ there is exactly one $u \in W^{2,p}(U) \cap W_0^{1,p}(U)$ with $Lu = f$ almost everywhere in $U$. It satisfies
$$ \lVert u \rVert_{W^{2,p}(U)} \le C \, \lVert f \rVert_{L^p(U)} , $$ {#eq:eks-solvability}
where $C$ depends only on $U$, $p$, $a_0$, $a_1$, a bound of $|b| + c$ and the modulus of continuity of $A$.
:::

::: proof
The plan is the [[method-of-continuity|method of continuity]]. Let $X = W^{2,p}(U) \cap W_0^{1,p}(U)$ with the norm of $W^{2,p}(U)$, let $Y = L^p(U)$, and for $t \in [0, 1]$ let
$$ L_t = (1 - t)(-\Delta) + tL . $$ {#eq:eks-path}
$X$ is a closed subspace of $W^{2,p}(U)$, so it is a Banach space, and $L_t$ is bounded from $X$ to $Y$.

*One constant for all $t$.* The matrix of $L_t$ is $A_t = (1 - t) I + tA$. Its eigenvalues lie between $\min(1, a_0)$ and $\max(1, a_1)$, and a modulus of continuity of $A$ is one for $A_t$. The lower coefficients $tb$ and $tc$ have the bounds of $b$ and $c$. So @thm:ecz-global gives a constant $C'$ that does not depend on $t$ with
$$ \lVert u \rVert_{W^{2,p}(U)} \le C' \big( \lVert u \rVert_{L^p(U)} + \lVert L_t u \rVert_{L^p(U)} \big) \qquad \text{for all } u \in X . $$ {#eq:eks-uniform-global}

*The term with $u$.* Let $u \in X$. Since $2p > n$, $u$ is continuous on $\bar U$ (@thm:esm-embedding), and $u = 0$ on $\partial U$ (@thm:esb-trace-kernel). Since $p \ge n$, $u \in W^{2,n}(U)$. So @prop:eks-abp-drift holds for $u$ and $-u$ with the operator $L_t$, and
$$ \lVert u \rVert_{L^p(U)} \le |U|^{1/p} \max_{\bar U} |u| \le C'' \, \lVert L_t u \rVert_{L^n(U)} \le C''' \, \lVert L_t u \rVert_{L^p(U)} . $$ {#eq:eks-uniform-sup}
The last step is Hölder's inequality with $p \ge n$. The constant of the proposition depends on $\lVert tb \rVert_{L^n} \le \lVert b \rVert_{L^n}$ and on $\min(1, a_0)$, but not on $t$.

*The end.* By both estimates $\lVert u \rVert_X \le C \, \lVert L_t u \rVert_Y$ for all $u \in X$ and all $t$. The operator $L_0 = -\Delta$ maps $X$ onto $Y$ by @thm:ecz-solvability. So @thm:esc-continuity shows that $L_1 = L$ is a bijection from $X$ to $Y$, and it gives @eq:eks-solvability.
:::

The two estimates have different jobs. @thm:ecz-global controls the second derivatives, and it needs that $A$ is continuous. The maximum principle controls the size of $u$, and it needs $p \ge n$. In dimension $1$ the theorem holds for $p > 1$.

*Boundary values.* Let $G \in W^{2,p}(U)$. The problem $Lu = f$ in $U$ with $u - G \in W_0^{1,p}(U)$ has exactly one solution $u \in W^{2,p}(U)$: apply the theorem to $u - G$ with the right side $f - LG$.

*Smaller exponents.* For continuous $A$ the theorem is true for all $1 < p < \infty$ [@gilbargtrudinger2001, Theorem 9.15]. One shows first that a solution of $Lu = 0$ in $W^{2,p}(U) \cap W_0^{1,p}(U)$ lies in $W^{2,q}(U)$ for all $q < \infty$, and then uses uniqueness for $q \ge n$. We do not use this. Compare it with @prop:eks-nonuniqueness: there $A$ has one jump, and for small $p$ the theorem is false.

::: example ex:eks-three-classes (Three classes of solutions)
Let $U$ have a smooth boundary, and let $f \in C^\infty(\bar U)$. For $-A : D^2 u = f$ with $u = 0$ on $\partial U$ we now have three answers. If $A$ is Hölder continuous on $\bar U$, then $u \in C^{2,\gamma}(\bar U)$ by @thm:esc-solvability. If $A$ is continuous, then $u \in W^{2,p}(U)$ for all $p < \infty$ by @thm:eks-solvability, and so $u \in C^{1,\gamma}(\bar U)$ for all $\gamma < 1$. If $A$ is only measurable, there is at most one solution in $W^{2,n}_{\mathrm{loc}}(U) \cap C(\bar U)$, and no theorem of this chapter gives one. The plane is an exception: there @exr:eks-plane leads to a solution in $W^{2,2}(U)$ for convex $U$.
:::

::: check chk:eks-strong
1. For which $p$ does @thm:eks-solvability hold in dimension $2$, and which step fails for $p = 1.5$?
2. Let $c \ge 0$, $Lu = 0$ in $U$, and let $u \in W^{2,n}_{\mathrm{loc}}(U) \cap C(\bar U)$ have the values $g$ on $\partial U$. Show that $\max_{\bar U} |u| \le \max_{\partial U} |g|$.
3. Why can we not start the path @eq:eks-path at $L_0 = -\operatorname{div}(A \nabla u)$?
:::
