---
title: A body under load
---

## Forces inside a body

An elastic body fills the open set $U \subset \mathbb{R}^3$. Under a load the point $x$ moves to $x + u(x)$. The *displacement* $u = (u^1, u^2, u^3)$ is small, and so are its derivatives.

A shift of the whole body needs no force, and neither does a rotation. What costs energy is a change of lengths. To the first order the squared distance between $x$ and $x + tq$ changes by $2t^2 \, (\nabla u \, q) \cdot q$. Only the symmetric part of $\nabla u$ counts in this product. It is the *strain*
$$ e(u) = \tfrac12 \big( \nabla u + (\nabla u)^T \big) , \qquad e(u)_{ij} = \tfrac12 ( \partial_i u^j + \partial_j u^i ) . $$ {#eq:esy-strain}
For a material without a preferred direction the force in the body is described by the *stress*, a symmetric matrix that depends linearly on the strain:
$$ \sigma(u) = \lambda \, (\operatorname{div} u) \, I + 2\mu \, e(u) . $$ {#eq:esy-stress}
The numbers $\lambda$ and $\mu$ are *Lamé's constants* of the material. If a force of the density $f$ acts on the body, then the balance of forces is $-\operatorname{div} \sigma(u) = f$, one equation for each row. These are the equations of **linear elasticity**. For constant $\lambda$ and $\mu$ they are
$$ -\mu \, \Delta u - (\lambda + \mu) \, \nabla \operatorname{div} u = f . $$ {#eq:esy-elasticity}

The first equation is $-\mu \, \Delta u^1 - (\lambda + \mu) \, \partial_1 (\partial_1 u^1 + \partial_2 u^2 + \partial_3 u^3) = f^1$. It contains all three unknown functions. We cannot solve it first and take the others later, unless $\lambda + \mu = 0$.

## Systems in weak form

::: definition def:esy-system (Linear systems in divergence form)
Let $U \subset \mathbb{R}^n$ be open. For $u \colon U \to \mathbb{R}^N$ the gradient $\nabla u$ is the $N \times n$ matrix with the entries $\partial_i u^\alpha$, row $\alpha$ and column $i$. Let $A_{ij}^{\alpha\beta}$, for $1 \le i, j \le n$ and $1 \le \alpha, \beta \le N$, be bounded measurable functions on $U$. For each $x$ they define a linear map $A = A(x)$ of the $N \times n$ matrices,
$$ (A \xi)_i^\alpha = \sum_{j, \beta} A_{ij}^{\alpha\beta} \, \xi_j^\beta , \qquad |A \xi| \le a_1 |\xi| . $$ {#eq:esy-coefficients}
Let $f \in L^2(U; \mathbb{R}^N)$ and let $F \in L^2(U; \mathbb{R}^{N \times n})$. A function $u \in H^1(U; \mathbb{R}^N)$ is a *weak solution* of $-\operatorname{div}(A \nabla u) = f - \operatorname{div} F$ in $U$ if
$$ \int_U A \nabla u : \nabla \varphi \, dx = \int_U (f \cdot \varphi + F : \nabla \varphi) \, dx \qquad \text{for all } \varphi \in H_0^1(U; \mathbb{R}^N) . $$ {#eq:esy-weak}
In components this is $-\sum_{i, j, \beta} \partial_i \big( A_{ij}^{\alpha\beta} \, \partial_j u^\beta \big) = f^\alpha - \sum_i \partial_i F_i^\alpha$ for $\alpha = 1, \dots, N$.
:::

We speak of an **elliptic system** if $A$ satisfies one of the two conditions of @sec:esy-ellipticity. For $N = 1$ the map $A$ is the matrix of @def:ewk-elliptic, and we have one equation. The space $H^1(U; \mathbb{R}^N)$ consists of the functions with all components in $H^1(U)$. All theorems about Sobolev spaces hold for it, component by component. By @prop:ewk-dual the right side of @eq:esy-weak is a bounded functional of $\varphi$.

::: example ex:esy-elastic-coefficients (The coefficients of elasticity)
For a matrix $\xi$ with $N = n$ let $\operatorname{sym} \xi = \frac12 (\xi + \xi^T)$ and $\operatorname{tr} \xi = \sum_i \xi_i^i$. The equations of elasticity have
$$ A \xi = \lambda (\operatorname{tr} \xi) I + 2\mu \operatorname{sym} \xi , \qquad A_{ij}^{\alpha\beta} = \lambda \, \delta_{i\alpha} \delta_{j\beta} + \mu \, ( \delta_{ij} \delta_{\alpha\beta} + \delta_{i\beta} \delta_{j\alpha} ) , $$ {#eq:esy-lame-coefficients}
where $\delta_{ij}$ is $1$ for $i = j$ and $0$ otherwise. The form is $A \xi : \xi = \lambda (\operatorname{tr} \xi)^2 + 2\mu |\operatorname{sym} \xi|^2$. If $u$ and $\varphi$ are displacements, then $A \nabla u : \nabla \varphi = \sigma(u) : e(\varphi)$.
:::

Which tools of this book still work if we write $\mathbb{R}^N$ in place of $\mathbb{R}$? The table is the plan of the chapter.

| Tool | One equation | For systems |
| --- | --- | --- |
| Energy and Lax-Milgram | Chapter 3 | yes, if the form is coercive (@sec:esy-ellipticity, @sec:esy-elasticity) |
| Caccioppoli, difference quotients | Chapter 4 | yes (@sec:esy-linear) |
| Maximum principle | Chapter 5 | no (@exr:esy-no-maximum) |
| Freezing the coefficients | Chapter 6 | yes (@sec:esy-linear) |
| Gehring and Meyers | Chapter 7 | yes (@sec:esy-partial) |
| De Giorgi, Nash and Moser | Chapter 9 | no, for $n \ge 3$ (@sec:esy-counterexample) |

::: check chk:esy-opening
1. Write @eq:esy-elasticity for the plane, $n = N = 2$, as two equations.
2. What are the strain and the stress of a shift $u(x) = b$? What are they for $u(x) = \varepsilon x$?
3. For $N = 2$ let $A \xi = \xi$. Which two equations does the system consist of?
4. Which $\varphi$ in @eq:esy-weak gives the equation number $\alpha$ alone?
:::
