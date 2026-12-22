---
title: Classical solutions at last
---

## The circle closes

N9 asked for a function of class $C^2$ with $-\Delta u = f$ in $U$ and $u = g$ on $\partial U$. For most domains it could not say if there is one that is smooth up to the boundary. We gave up the derivatives in Chapter 3, and existence became easy. Now we have the derivatives back. Let $C^\infty(\bar U)$ be the set of the functions in $C^\infty(U)$ whose derivatives of all orders extend continuously to $\bar U$.

::: corollary cor:edq-classical (The Dirichlet problem with smooth data)
Let $U$ be bounded with a boundary of class $C^\infty$. Let the coefficients of $L$ be in $C^\infty(\bar U)$, and let $u = 0$ be the only weak solution of $Lu = 0$ in $H_0^1(U)$. For all $f, G \in C^\infty(\bar U)$ there is exactly one $u \in C^\infty(\bar U)$ with
$$ Lu = f \ \text{ in } U , \qquad u = G \ \text{ on } \partial U . $$ {#eq:edq-classical}
For $L = -\Delta$ and $f = 0$ it is Perron's solution for the boundary values $G$.
:::

::: proof
*Existence.* By @prop:ewk-dirichlet-data there is a weak solution $u \in H^1(U)$ of $Lu = f$ with $z = u - G \in H_0^1(U)$. Then $z$ is a weak solution of $Lz = f - LG$, and the right side is in $C^\infty(\bar U)$. So $z \in C^\infty(\bar U)$ by @cor:edq-smooth, and $z = 0$ on $\partial U$ by @thm:esb-trace-kernel. Hence $u = z + G$ solves @eq:edq-classical, because for smooth functions the weak equation is the equation.

*Uniqueness.* The difference of two solutions is in $H_0^1(U)$ by @prop:esb-zero-boundary, and it is a weak solution of $Lz = 0$ by @prop:ewk-classical. So it is $0$. In the case $L = -\Delta$, $f = 0$ the function $u$ is harmonic, continuous on $\bar U$ and equal to $G$ on $\partial U$. So it is Perron's solution by @thm:pgn-perron.
:::

The condition of uniqueness holds for $b = 0$, $c \ge 0$ (@thm:ewk-existence). Chapter 5 removes the condition on $b$. If only finitely many derivatives of the data exist, finitely many exist for $u$. With $\partial U$ of class $C^{k+2}$, $f \in H^k(U)$ and $k > \frac n2$ the solution is of class $C^2$ up to the boundary, by @thm:esm-embedding. This count is wasteful. Chapter 6 gets $u \in C^{2,\alpha}(\bar U)$ from $f \in C^{0,\alpha}(\bar U)$ and a boundary of class $C^{2,\alpha}$.

## The Green's function of a smooth domain

N9 derived the formula @eq:pgn-green-solution,
$$ u(x) = \int_U G(x, y) f(y) \, dy - \int_{\partial U} g(y) \, \partial_\nu G(x, y) \, dS(y) , $$
under a hypothesis: the solution $u$ and the correction $h_x$ in the Green's function had to be of class $C^2$ beyond the boundary. For a smooth domain we can remove this hypothesis.

The correction $h_x$ is the harmonic function in $U$ with the values $\Phi(y - x)$ on $\partial U$, where $\Phi$ is the fundamental solution. For fixed $x \in U$ let $\eta \in C_c^\infty(U)$ be $1$ near $x$. Then $G(y) = (1 - \eta(y)) \, \Phi(y - x)$ is in $C^\infty(\bar U)$ and has the same boundary values. So $h_x \in C^\infty(\bar U)$ by @cor:edq-classical, and the same is true for $u$ if $f$ and $g$ are smooth. The proof in N9 uses only Green's second identity. That identity holds for functions of class $C^2$ on $\bar U$, by @cor:esb-green. So the formula is true for every bounded domain with a smooth boundary and all smooth data.

::: example ex:edq-square (A square is not smooth)
Let $U = (0, 1)^2$, and let $u$ be the weak solution of $-\Delta u = 1$ with $u = 0$ on $\partial U$. All data are as smooth as possible, except the boundary. Suppose that $u$ is of class $C^2$ on $\bar U$. On the lower side $u(x_1, 0) = 0$, so $\partial_{11} u = 0$ there, and on the left side $\partial_{22} u = 0$ for the same reason. At the corner both are $0$, so $-\Delta u = 0$ there. But $-\Delta u = 1$ in $U$. So $u$ is not of class $C^2$ on $\bar U$.

Inside $U$ the function is smooth. It is smooth also up to each open side, because our proofs are local. The next section shows that $u \in H^2(U)$. The corner spoils the bounds for $C^2$, but not those for $H^2$.
:::

::: check chk:edq-classical
1. In @ex:edq-square replace $f = 1$ by $f = \sin \pi x_1 \sin \pi x_2$. Is $u$ of class $C^\infty$ on $\bar U$?
2. Let $U$ be the unit disc and $f = 1$, with zero boundary values. Find $u$ and confirm the corollary.
3. Why is the boundary value $G$ given as a function on $\bar U$ and not only on $\partial U$?
:::
