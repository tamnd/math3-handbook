---
title: "Solutions in W²ᵖ"
---

## Existence and uniqueness

The estimate of @sec:ecz-variable and the smooth theory of Chapter 4 give solutions for every right side in $L^p(U)$. The right side need not be bounded, and for $p < 2$ it need not be in $L^2$. Then there may be no energy to minimize. The solution comes as a limit of smooth solutions.

::: theorem thm:ecz-solvability (The Dirichlet problem in $W^{2,p}$)
Let $U$ be bounded with a boundary of class $C^\infty$, and let $1 < p < \infty$.

1. For each $f \in L^p(U)$ there is exactly one $u \in W^{2,p}(U) \cap W_0^{1,p}(U)$ with $-\Delta u = f$ almost everywhere in $U$. It satisfies
$$ \lVert u \rVert_{W^{2,p}(U)} \le C \, \lVert f \rVert_{L^p(U)} , $$ {#eq:ecz-solvability}
where $C$ depends only on $U$ and $p$.
2. If $w \in H_0^1(U)$ satisfies $\int_U \nabla w \cdot \nabla \varphi \, dx = \int_U f \varphi \, dx$ for all $\varphi \in C_c^\infty(U)$, then $w$ is this function $u$.
:::

::: proof
*Test functions.* Let $\varphi \in C_c^\infty(U)$. By @cor:edq-classical there is $\eta \in C^\infty(\bar U)$ with $-\Delta \eta = \varphi$ in $U$ and $\eta = 0$ on $\partial U$. We show that for $u$ and $w$ as in the theorem
$$ \int_U u \, \varphi \, dx = \int_U f \eta \, dx = \int_U w \, \varphi \, dx . $$ {#eq:ecz-duality}
For $u$ use @cor:esb-green twice. The integrals over $\partial U$ are $0$, because $u$ and $\eta$ have trace $0$. For $w$ we have $\int_U w \varphi \, dx = \int_U \nabla w \cdot \nabla \eta \, dx$. The functions $(\eta - \frac1k)_+ - (\eta + \frac1k)_-$ have compact support. They converge to $\eta$ in $H^1(U)$ and uniformly. After a mollification they are in $C_c^\infty(U)$, so the equation for $w$ holds with $\eta$ as a test function.

*Uniqueness and Part 2.* By @eq:ecz-duality the integrals $\int_U u \varphi \, dx$ depend only on $f$. So two solutions are equal, and $w = u$ if $u$ exists.

*Existence.* By uniqueness for $f = 0$ and @cor:ecz-uniqueness we have @eq:ecz-solvability for all $u$ in the space. Take $f_k \in C_c^\infty(U)$ with $f_k \to f$ in $L^p(U)$, and let $u_k \in C^\infty(\bar U)$ be the solutions for $f_k$ by @cor:edq-classical. By @eq:ecz-solvability for $u_k - u_l$ they are a Cauchy sequence in $W^{2,p}(U)$. The limit $u$ is in $W^{2,p}(U) \cap W_0^{1,p}(U)$ and satisfies $-\Delta u = f$.
:::

So $-\Delta$ is an isomorphism of $W^{2,p}(U) \cap W_0^{1,p}(U)$ onto $L^p(U)$. For boundary values $G \in W^{2,p}(U)$ solve for $u - G$ with the right side $f + \Delta G$.

Uniqueness for $p < 2$ is not an empty remark. A solution that is not in $H_0^1(U)$ could escape the energy argument.

## Climbing up

Together with the embeddings of Chapter 2 the theorem turns integrability of $f$ into regularity of $u$. For $p < \frac n2$ the solution is in $L^q$ with $\frac1q = \frac1p - \frac2n$. For $p > n$ it is of class $C^{1,\gamma}$ on $\bar U$ with $\gamma = 1 - \frac np$, by @thm:esm-embedding (@exr:ecz-gradient-continuous).

::: example ex:ecz-climb (A cubic equation in dimension three)
Let $U \subset \mathbb{R}^3$ be as in the theorem, and let $u \in H_0^1(U)$ be a weak solution of $-\Delta u = u^3$. By @thm:esm-sobolev $u \in L^6(U)$, so the right side is in $L^2$ and $u \in W^{2,2}(U)$. This space is in $C(\bar U)$, since $2 > \frac n2$. So $u^3$ is bounded and $u \in W^{2,p}(U)$ for all $p < \infty$. Then $u \in C^{1,\gamma}(\bar U)$ for all $\gamma < 1$, and $u^3$ is of this class too. By @thm:esc-solvability there is $v \in C^{2,\gamma}(\bar U)$ with $-\Delta v = u^3$ in $U$ and $v = 0$ on $\partial U$. By the uniqueness in @thm:ecz-solvability $v = u$. Now we can use @thm:esc-higher again and again, so $u \in C^\infty(\bar U)$.

For $-\Delta u = |u|^{q-1} u$ the same steps gain regularity as long as $q < 5$. At $q = 5$ the first step gives $u^5 \in L^{6/5}$ and $u \in W^{2,6/5}(U) \subset L^6(U)$, and we have gained nothing.
:::

::: example ex:ecz-corner (A corner is not smooth)
Let $U$ be the sector $\{ 0 < r < 1, \ 0 < \theta < \beta \}$ in the plane, with $\pi < \beta < 2\pi$. The function $u = r^{\pi/\beta} \sin \frac{\pi\theta}{\beta}$ is harmonic, it is $0$ on both straight sides, and $|D^2 u|$ has the size $r^{\pi/\beta - 2}$. So $D^2 u \in L^p$ near $0$ exactly for $p < \frac{2}{2 - \pi/\beta}$. This number is less than $2$. For $\beta = \frac{3\pi}{2}$ it is $\frac32$. After multiplication with a cutoff function we have a right side in $C^\infty$ and a solution that is not in $W^{2,3/2}(U)$. The theorem needs a boundary with some smoothness.
:::

::: check chk:ecz-solvability
1. Let $U = B_1 \subset \mathbb{R}^3$ and $f = |x|^{-2}$. For which $p$ is $f \in L^p(U)$? Find $u$.
2. Why can the second derivatives in @ex:ecz-corner be estimated by @thm:ecz-interior away from $0$ and from the sides?
3. In @ex:ecz-climb let $-\Delta u = |u|^{q-1}u$ with $q = 4$. Which space contains $u$ after the first step?
:::
