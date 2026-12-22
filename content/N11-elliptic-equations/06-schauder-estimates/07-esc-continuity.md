---
title: From estimates to solutions
---

## Walking from one operator to another

@thm:esc-global speaks about a solution that somebody gives us. Such a bound is called an ***a priori* estimate**: it is proved before we know that a solution exists. We now show that the estimate itself produces the solution. The idea is to join the operator $L$ to an operator that we can solve, and to walk along the segment between them in steps of a fixed length. The estimate says that no step has to be shorter than the one before.

::: theorem thm:esc-continuity (Method of continuity)
Let $X$ be a Banach space, $Y$ a normed space, and $L_0, L_1 \colon X \to Y$ bounded linear maps. For $t \in [0, 1]$ let $L_t = (1 - t) L_0 + t L_1$. Suppose that there is a constant $K$ with
$$ \lVert x \rVert_X \le K \lVert L_t x \rVert_Y \qquad \text{for all } x \in X \text{ and all } t \in [0, 1] . $$ {#eq:esc-uniform}
If $L_0$ maps $X$ onto $Y$, then every $L_t$ is a bijection from $X$ to $Y$, and $\lVert L_t^{-1} \rVert \le K$.
:::

::: proof
By @eq:esc-uniform each $L_t$ is injective. Suppose that $L_s$ is onto for some $s$. Then $T = L_s^{-1}$ exists, and $\lVert T \rVert \le K$. Since $L_t = L_s + (t - s)(L_1 - L_0)$, the equation $L_t x = y$ is equivalent to
$$ x - (t - s) \, T (L_0 - L_1) \, x = T y . $$ {#eq:esc-step}
Let $\delta = \frac{1}{2K (\lVert L_0 \rVert + \lVert L_1 \rVert)}$. For $|t - s| \le \delta$ the operator $(t - s) \, T (L_0 - L_1)$ on $X$ has a norm of at most $\frac12$. By @prop:cmap-neumann there is a solution $x \in X$ for each $y$. So $L_t$ is onto too. The number $\delta$ does not depend on $s$. Starting at $s = 0$ we reach $t = 1$ after at most $\frac1\delta + 1$ steps.
:::

This is the **method of continuity**. The proof is also an algorithm, and @sec:esc-computing runs it. @fig:esc-continuity shows a family for which the walk arrives and one for which it does not.

::: figure fig:esc-continuity {fig=n11-esc-continuity width=0.9}
The norm of $L_t^{-1}$ for two families on $(0, 1)$ with zero boundary values, in the maximum norm. (a) $L_t u = -(1 - t) u'' - t (1 + x) u''$: the norm stays bounded, and steps of the length $\frac16$ lead from $0$ to $1$ (dots on the axis). (b) $L_t u = -u'' - 20 t u$: the norm goes to infinity at $t = \pi^2 / 20$, and the steps that the proof allows become shorter and shorter.
:::

::: example ex:esc-walk-stops (A walk that does not arrive)
On $(0, 1)$ with zero boundary values let $L_0 u = -u''$ and $L_1 u = -u'' - 20 u$. Both are bijections, because $20$ is not one of the numbers $k^2 \pi^2$. But $L_t u = -u'' - 20 t u$, and for $t = \frac{\pi^2}{20} \approx 0.4935$ the function $\sin \pi x$ is a solution of $L_t u = 0$. So no constant $K$ exists, and the method cannot cross this point. The end point is fine, but the road is not. We need the estimate for the whole family.
:::

## The Dirichlet problem in Hölder spaces

::: theorem thm:esc-solvability (Solvability in Hölder spaces)
Let $U$ be bounded with a boundary of class $C^\infty$, and let $L$ have the bounds $a_0$, $\Lambda$ on $U$ with $c \ge 0$. For all $f \in C^{0,\gamma}(\bar U)$ and $G \in C^{2,\gamma}(\bar U)$ there is exactly one $u \in C^{2,\gamma}(\bar U)$ with $Lu = f$ in $U$ and $u = G$ on $\partial U$. It satisfies
$$ \lVert u \rVert_{C^{2,\gamma}(\bar U)} \le C \big( \lVert f \rVert_{C^{0,\gamma}(\bar U)} + \lVert G \rVert_{C^{2,\gamma}(\bar U)} \big) , $$ {#eq:esc-solvability}
where $C$ depends only on $U$, $\gamma$, $a_0$ and $\Lambda$.
:::

::: proof
The estimate is @thm:esc-global, and it gives uniqueness. For the existence we look for $u - G$, so let $G = 0$. Let $X$ be the set of $u \in C^{2,\gamma}(\bar U)$ with $u = 0$ on $\partial U$. It is a closed subspace, and so a Banach space by @prop:esc-rules. Let $Y = C^{0,\gamma}(\bar U)$, $L_0 = -\Delta$ and $L_1 = L$.

*The estimate.* The operator $L_t$ has the bounds $\min(a_0, 1)$ and $\max(\Lambda, 1)$ on $U$, and its last coefficient is $tc \ge 0$. By @thm:esc-global with $G = 0$ the condition @eq:esc-uniform holds with one constant $K$ for all $t$. The maps $L_0$ and $L_1$ from $X$ to $Y$ are bounded by @prop:esc-rules.

*The Laplacian is onto.* Let $f \in Y$. The function $\inf_{y \in U} \big( f(y) + [f]_\gamma |x - y|^\gamma \big)$, cut off at the heights $\pm \sup |f|$, extends $f$ to $\mathbb{R}^n$ with the same supremum and the same seminorm. Let $f_j$ be mollifications of the extension. A mean of translates does not enlarge the supremum or the seminorm, so $\lVert f_j \rVert_Y \le \lVert f \rVert_Y$, and $f_j \to f$ uniformly. By @cor:edq-classical there are $u_j \in C^\infty(\bar U)$ with $-\Delta u_j = f_j$ in $U$ and $u_j = 0$ on $\partial U$. The estimate gives $\lVert u_j \rVert_X \le K \lVert f \rVert_Y$. By @prop:esc-compact a subsequence converges in $C^2(\bar U)$ to a function $u$. Then $-\Delta u = f$ and $u = 0$ on $\partial U$, and $u \in C^{2,\gamma}(\bar U)$ by part 4 of @prop:esc-rules.

Now @thm:esc-continuity says that $L$ maps $X$ onto $Y$.
:::

Here the two parts of the book meet. The energy method solved the Laplace equation with smooth data, the estimate carried the solution to Hölder continuous data, and the walk carried it to variable coefficients. The operator $L$ is not in divergence form, and its coefficients need not have derivatives, so the energy method could not solve this problem directly.

A boundary of class $C^{2,\gamma}$ is enough. One approximates $U$ by smooth domains with the same constants in the charts and goes to the limit with @prop:esc-compact; Gilbarg and Trudinger [@gilbargtrudinger2001, Chapter 6] give the details. Without the sign of $c$ uniqueness can fail. Then the same alternative holds as in Chapter 3.

::: corollary cor:esc-fredholm (Fredholm alternative in Hölder spaces)
Let $U$ and $L$ be as in @thm:esc-solvability, but without the condition $c \ge 0$. Either the problem $Lu = f$ in $U$, $u = G$ on $\partial U$ has exactly one solution $u \in C^{2,\gamma}(\bar U)$ for all $f \in C^{0,\gamma}(\bar U)$ and $G \in C^{2,\gamma}(\bar U)$, or the problem with $f = 0$ and $G = 0$ has a solution that is not $0$. The solutions of the problem with zero data form a space of finite dimension.
:::

The proof is @exr:esc-fredholm. It adds a constant to $c$ and uses that the inverse is compact.

::: check chk:esc-continuity
1. Where does the proof of @thm:esc-continuity use that $X$ is complete?
2. Must we assume that $Y$ is complete? Show that it follows from the hypotheses.
3. In @ex:esc-walk-stops choose another family from $L_0$ to $L_1$, for example through complex numbers. Can the walk succeed?
4. The condition $c \ge 0$ holds for $L$. Why does it hold for every $L_t$?
:::
