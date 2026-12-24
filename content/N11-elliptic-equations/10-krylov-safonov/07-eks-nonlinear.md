---
title: Fully nonlinear equations
---

## Why measurable coefficients matter

Where does a matrix $A(x)$ come from about which we know only two bounds? Often from a nonlinear equation with smooth data. We then know $A$ only through the solution, and about the solution we know nothing yet.

Let $\mathcal{S}$ be the space of symmetric $n \times n$ matrices and $F \colon \mathcal{S} \to \mathbb{R}$. An equation
$$ F(D^2 u) = 0 $$ {#eq:eks-nonlinear}
is a **fully nonlinear elliptic equation** if $F$ is not affine and increases when a positive matrix is added to its argument, at least on the set of matrices that one admits. The second derivatives themselves stand inside of a nonlinear function. In contrast to this, $-\Delta u = f(u)$ and the minimal surface equation are linear in the second derivatives. We write $F_{ij} = \frac{\partial F}{\partial N_{ij}}$ for $F \in C^1(\mathcal{S})$, with $dF(N) H = \sum_{i,j} F_{ij}(N) H_{ij}$ for symmetric $H$ and $F_{ij} = F_{ji}$. We call $F$ *uniformly elliptic* with the bounds $a_0$ and $a_1$ if
$$ a_0 |\xi|^2 \le \sum_{i,j} F_{ij}(N) \, \xi_i \xi_j \le a_1 |\xi|^2 \qquad \text{for all } N \in \mathcal{S}, \ \xi \in \mathbb{R}^n . $$ {#eq:eks-f-elliptic}

::: example ex:eks-operators (Three operators)
1. *Control.* A player chooses at each point one of the symmetric matrices $A_1, \dots, A_m$ with eigenvalues between $a_0$ and $a_1$ to make the result large. This leads to the Bellman operator $F(N) = \max_k A_k : N$. It is convex, as a maximum of linear functions.
2. *The extreme case.* Pucci's operator is the maximum of $A : N$ over all symmetric matrices with eigenvalues between $a_0$ and $a_1$. It is $a_1$ times the sum of the positive eigenvalues of $N$ plus $a_0$ times the sum of the negative ones.
3. *Curvature.* The Monge-Ampère equation $\det D^2 u = f$ with $f > 0$ prescribes the curvature of a graph. Here $F_{ij}$ is the cofactor of $N_{ij}$. Among the $N$ with $\det N > 0$ it is a positive matrix only for $N > 0$, so the equation is elliptic only for convex functions, and @eq:eks-f-elliptic fails without a bound of $D^2 u$.

The first two are not of class $C^1$, because two matrices can give the same maximum. The estimate below holds for them too. For symmetric $H$ with the parts $H_+, H_- \ge 0$, $H = H_+ - H_-$ and $H_+ H_- = 0$, the number $F(N + H) - F(N)$ lies between $a_0 \operatorname{tr} H_+ - a_1 \operatorname{tr} H_-$ and $a_1 \operatorname{tr} H_+ - a_0 \operatorname{tr} H_-$. So it is $A : H$ for a matrix $A$ with the bounds $a_0$ and $a_1$, and this is all that we use.
:::

*Differences.* Let $u$ and $v$ be of class $C^2$ with $F(D^2 u) = F(D^2 v) = 0$. By the fundamental theorem of calculus $w = u - v$ satisfies
$$ 0 = F(D^2 u) - F(D^2 v) = \sum_{i,j} a_{ij}(x) \, \partial_{ij} w , \qquad a_{ij}(x) = \int_0^1 F_{ij} \big( D^2 v + \tau (D^2 u - D^2 v) \big) \, d\tau . $$ {#eq:eks-difference}
The matrix $(a_{ij}(x))$ has the bounds $a_0$ and $a_1$. It is continuous here, but its modulus of continuity depends on $D^2 u$ and $D^2 v$, about which we have no estimate. So @thm:eks-solvability and Chapter 6 give no uniform bounds, but the Krylov-Safonov theorem does. With $v(x) = u(x + he)$ this gives information about one solution.

::: proposition prop:eks-c1-estimate (Estimate in $C^{1,\gamma}$)
Let $F \in C^1(\mathcal{S})$ satisfy @eq:eks-f-elliptic, and let $u \in C^2(B_1)$ be bounded with $F(D^2 u) = 0$ in $B_1$. Then
$$ \sup_{B_{1/2}} |\nabla u| + \sup_{x \ne y \in B_{1/2}} \frac{|\nabla u(x) - \nabla u(y)|}{|x - y|^\gamma} \le C \, \sup_{B_1} |u| $$ {#eq:eks-c1-estimate}
with universal constants $\gamma \in (0, 1)$ and $C$.
:::

The exponent is the one of @thm:eks-holder. The proof applies this theorem to the difference quotients $\frac1h (u(x + he) - u(x))$, which solve @eq:eks-difference. Then $h \to 0$ gives a bound of the Hölder norm of $\nabla u$ by the supremum of $|\nabla u|$ on a larger ball. Interpolation and @lem:esc-absorb remove the supremum. The steps are @exr:eks-c1-proof. The bound does not contain the size of $D^2 u$, although we assumed that $D^2 u$ is continuous.

## The second derivatives

Can one repeat the trick for $\nabla u$ and reach $D^2 u$? If $F$ is smooth and $u$ has three derivatives, then $w = \partial_k u$ satisfies $\sum F_{ij}(D^2 u) \, \partial_{ij} w = 0$. This gives again only an estimate of $\nabla u$. For $\partial_{kk} u$ one differentiates twice:
$$ \sum_{i,j} F_{ij} \, \partial_{ij} (\partial_{kk} u) = - \sum_{i,j,r,s} F_{ij,rs} \, \partial_{ijk} u \, \partial_{rsk} u . $$ {#eq:eks-second}
The right side contains third derivatives without any control. But if $F$ is concave, it is $\ge 0$, and if $F$ is convex, it is $\le 0$. So each $\partial_{kk} u$, and each second derivative in a direction, is a subsolution or a supersolution of an equation with bounds $a_0$ and $a_1$. @thm:eks-weak-harnack is made for such functions.

Evans and Krylov used this in 1982. Their theorem says: if $F$ is convex or concave with the bounds @eq:eks-f-elliptic, then a solution $u \in C^2(B_1)$ satisfies
$$ \sup_{B_{1/2}} |D^2 u| + \sup_{x \ne y \in B_{1/2}} \frac{|D^2 u(x) - D^2 u(y)|}{|x - y|^\gamma} \le C \big( \sup_{B_1} |u| + |F(0)| \big) , $$ {#eq:eks-evans-krylov}
where $\gamma$ and $C$ depend only on $n$, $a_0$ and $a_1$ [@evans1982; @krylov1983]. With it, and with smooth approximations of $F$, the method of continuity gives solutions of Bellman's equation that are of class $C^{2,\gamma}$ inside the domain. N32 proves this theorem. We use it nowhere in this volume.

Without convexity the answer depends on the dimension. For $n = 2$ the estimate of $D^2 u$ is true for all $F$ with @eq:eks-f-elliptic, as Nirenberg's work of 1953 shows [@nirenberg1953b]. For $n = 5$ it is false. Nadirashvili and Vlăduţ found for each $\delta \in [0, 1)$ a uniformly elliptic $F$ on the $5 \times 5$ matrices and a solution of $F(D^2 u) = 0$ that is homogeneous of degree $2 - \delta$ and analytic outside $0$ [@nadirashvilivladut2013]. For $\delta > 0$ its second derivatives are unbounded near $0$. More variables on which $u$ does not depend give examples in all dimensions $n \ge 5$. For $n = 4$ a preprint of December 2026 announces solutions in $\mathbb{R}^4$ for a smooth $F$ that are not twice differentiable at $0$ [@kim2026]. It is not refereed yet. For $n = 3$ the question is open, as far as we know at the time of writing.

Such a $u$ is not of class $C^2$, so what does it mean that it is a solution? The integral of @eq:eks-nonlinear against a test function does not help. One tests with functions: if a smooth function touches $u$ from above at a point, then $F$ of its Hessian must be $\ge 0$ there, and from below it must be $\le 0$. This is a *viscosity solution*, and N17 studies this notion. The contact set of @sec:eks-abp already has this idea, with planes in the place of smooth functions.

::: check chk:eks-nonlinear
1. Which of these are uniformly elliptic on all of $\mathcal{S}$: $F(N) = \operatorname{tr} N$, $F(N) = \operatorname{tr} N + \frac12 \sin(\operatorname{tr} N)$, $F(N) = \det N$?
2. Compute Pucci's operator for the diagonal matrix with the entries $3$ and $-1$ with $a_0 = 1$ and $a_1 = 5$.
3. Let $F$ satisfy @eq:eks-f-elliptic, and let $u, v \in C^2(U) \cap C(\bar U)$ solve $F(D^2 u) = F(D^2 v)$ in a bounded $U$, with $u = v$ on $\partial U$. Show that $u = v$.
:::
