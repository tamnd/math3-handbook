---
title: Operators and weak solutions
---

## Operators in divergence form

::: definition def:ewk-elliptic (Uniformly elliptic operators in divergence form)
Let $A \colon U \to \mathbb{R}^{n \times n}$, $b \colon U \to \mathbb{R}^n$ and $c \colon U \to \mathbb{R}$ be measurable and bounded. The operator
$$ Lu = -\operatorname{div}(A \nabla u) + b \cdot \nabla u + c u $$ {#eq:ewk-operator}
is in **divergence form** with the coefficients $A$, $b$, $c$. It is **uniformly elliptic** if there are constants $0 < a_0 \le a_1$ such that for almost all $x \in U$ and all $\xi \in \mathbb{R}^n$
$$ A(x) \xi \cdot \xi \ge a_0 |\xi|^2 , \qquad |A(x) \xi| \le a_1 |\xi| . $$ {#eq:ewk-elliptic}
:::

The matrix $A$ need not be symmetric. For $A = I$, $b = 0$, $c = 0$ we get $L = -\Delta$. The operators $L$ in this chapter are uniformly elliptic in divergence form, and the bounds $a_0$, $a_1$ belong to $A$.

In a wooden beam heat runs along the fibers more easily than across them. Then $A(x)$ is a symmetric matrix, and its eigenvectors are the directions along and across. For symmetric $A$ the condition @eq:ewk-elliptic says that all eigenvalues lie in $[a_0, a_1]$. In a picture: the set $\{ \xi : A(x) \xi \cdot \xi = 1 \}$ is an ellipse or ellipsoid between two spheres that do not depend on $x$ (@fig:ewk-ellipse).

::: figure fig:ewk-ellipse {fig=n11-ewk-ellipse width=0.95}
The ellipses $A(x) \xi \cdot \xi = 1$ at several points $x$, for a symmetric $A$ with eigenvalues between $a_0 = 1$ and $a_1 = 4$. Each lies between the circles with the radii $a_1^{-1/2} = \frac12$ and $a_0^{-1/2} = 1$, dashed. (a) $A$ changes slowly. (b) $A$ takes two values, as in a composite material.
:::

For test functions the integral of $Lu \cdot v$ becomes the bilinear form
$$ a(u, v) = \int_U \big( A \nabla u \cdot \nabla v + (b \cdot \nabla u) \, v + c \, u v \big) \, dx , \qquad u, v \in H^1(U) . $$ {#eq:ewk-form}
It is bounded: by the Cauchy-Schwarz inequality
$$ |a(u, v)| \le M \, \lVert u \rVert_{H^1(U)} \lVert v \rVert_{H^1(U)} , \qquad M = a_1 + \lVert b \rVert_{L^\infty(U)} + \lVert c \rVert_{L^\infty(U)} . $$ {#eq:ewk-bounded}

::: definition def:ewk-weak-solution (Weak solution)
Let $\ell$ be a bounded linear functional on $H_0^1(U)$, for example $\ell(v) = \int_U f v \, dx$ with $f \in L^2(U)$. A function $u \in H^1(U)$ is a **weak solution** of $Lu = \ell$ in $U$ if
$$ a(u, v) = \ell(v) \qquad \text{for all } v \in H_0^1(U) . $$ {#eq:ewk-weak}
If $u$ is also in $H_0^1(U)$, it is a weak solution of the *Dirichlet problem* $Lu = \ell$ in $U$, $u = 0$ on $\partial U$.
:::

It is enough to test with $v \in C_c^\infty(U)$, because both sides are continuous in $v$. For $\ell(v) = \int_U fv \, dx$ we write $Lu = f$.

::: proposition prop:ewk-classical (Classical solutions are weak solutions)
Let $A$ be of class $C^1$, and let $f \in L^2(U)$ be continuous. If $u \in H^1(U)$ is of class $C^2$ and satisfies $Lu = f$ at each point of $U$, then $u$ is a weak solution of $Lu = f$.
:::

::: proof
Let $v \in C_c^\infty(U)$. The field $v A \nabla u$, extended by $0$, is of class $C^1$ with compact support, so the integral of its divergence is $0$. That is, $\int_U A \nabla u \cdot \nabla v \, dx = -\int_U \operatorname{div}(A \nabla u) \, v \, dx$. Add the terms with $b$ and $c$.
:::

The converse for $u$ of class $C^2$ is @exr:ewk-classical. So the new word changes nothing for smooth functions.

## What happens at a surface

The weak equation knows what must happen at a surface where $A$ jumps.

::: proposition prop:ewk-transmission (The condition at an interface)
Let $U_1$ and $U_2$ be disjoint Lipschitz domains in $U$ such that $\Gamma = U \setminus (U_1 \cup U_2)$ has the measure $0$. Let $A = A_i$ on $U_i$ with $A_i$ of class $C^1$ on $\bar U_i$. Let $u = u_i$ on $U_i$ with $u_i$ of class $C^2$ on $\bar U_i$, and let $f \in L^2(U)$. Then $u$ is in $H^1(U)$ and is a weak solution of $-\operatorname{div}(A \nabla u) = f$ in $U$ if and only if the following three conditions hold.

1. $-\operatorname{div}(A_i \nabla u_i) = f$ almost everywhere in $U_i$, for $i = 1, 2$.
2. $u_1 = u_2$ on $\Gamma$.
3. $A_1 \nabla u_1 \cdot \nu = A_2 \nabla u_2 \cdot \nu$ almost everywhere on $\Gamma$, where $\nu$ is the outward normal of $U_1$.
:::

::: proof
Near a point of $\Gamma$ the domain $U_1$, say, lies above a Lipschitz graph. The open set below the graph belongs to $U_2$ up to a null set. A Lipschitz domain lies on one side of its boundary, so $U_2$ is equal to this set there. Hence $\Gamma = U \cap \partial U_1 = U \cap \partial U_2$, and the outward normal of $U_2$ on $\Gamma$ is $-\nu$.

*The function.* Let $\varphi \in C_c^\infty(U)$. By @eq:esb-divergence in $U_1$ and in $U_2$
$$ \int_U u \, \partial_j \varphi \, dx = -\sum_i \int_{U_i} \varphi \, \partial_j u_i \, dx + \int_\Gamma (u_1 - u_2) \, \varphi \, \nu_j \, dS . $$
If condition 2 holds, then the function that is $\partial_j u_i$ on $U_i$ is the weak derivative $\partial_j u$. It is bounded, so $u \in H^1(U)$. Conversely, let $u \in H^1(U)$. Test functions in $U_i$ show that $\partial_j u = \partial_j u_i$ there. So the integral over $\Gamma$ is $0$ for all $\varphi$ and $j$. Hence $(u_1 - u_2) \nu = 0$ almost everywhere on $\Gamma$, and $u_1 = u_2$ on $\Gamma$ by continuity.

*The equation.* In the same way
$$ \int_U A \nabla u \cdot \nabla \varphi \, dx = -\sum_i \int_{U_i} \operatorname{div}(A_i \nabla u_i) \, \varphi \, dx + \int_\Gamma (A_1 \nabla u_1 - A_2 \nabla u_2) \cdot \nu \, \varphi \, dS . $$ {#eq:ewk-jump}
If conditions 1 and 3 hold, the right side is $\int_U f \varphi \, dx$. Conversely, let $u$ be a weak solution. Test functions in $U_i$ give condition 1. Then the integral over $\Gamma$ is $0$ for all $\varphi \in C_c^\infty(U)$, and this gives condition 3.
:::

Conditions 2 and 3 are the **transmission condition**: the function and the flux through the surface are continuous. The gradient is not continuous.

::: example ex:ewk-angles (A law of refraction)
Let $A = k_1 I$ on one side and $A = k_2 I$ on the other. By condition 2 the parts of $\nabla u_1$ and $\nabla u_2$ along $\Gamma$ are equal. Call their length $t$. By condition 3 the parts along $\nu$ are $\frac{q}{k_1}$ and $\frac{q}{k_2}$ with the same $q$. So the angles $\theta_i$ between the flux and the normal satisfy
$$ \frac{\tan \theta_1}{\tan \theta_2} = \frac{k_1 t / q}{k_2 t / q} = \frac{k_1}{k_2} . $$ {#eq:ewk-angles}
In the better conductor the flux makes the larger angle with the normal. @fig:ewk-interface shows it for a disc in a uniform field.
:::

::: figure fig:ewk-interface {fig=n11-ewk-interface width=0.85}
Lines of the heat flux near a disc whose conductivity differs from the conductivity $1$ of the plane around it. (a) In the disc it is $4$. The lines run into the disc. (b) In the disc it is $\frac14$. The lines avoid it. In both cases the flux in the disc is constant, and the lines break by @eq:ewk-angles.
:::

::: pitfall pit:ewk-nondivergence (Do not carry out the divergence)
For smooth $A$ we can write $\operatorname{div}(A \nabla u) = \sum a_{ij} \, \partial_{ij} u + \sum (\partial_i a_{ij}) \, \partial_j u$. For a jumping $A$ the right side has no meaning: the first term is a jump times a point mass for $n = 1$, and a jump times a measure on the interface for $n \ge 2$. The equations $-\operatorname{div}(A \nabla u) = f$ and $-\sum a_{ij} \, \partial_{ij} u = f$ are different problems. The first has the theory of this chapter. Chapters 5 to 8 treat the second, mostly for better coefficients, and Chapter 10 treats it for coefficients that are only measurable.
:::

::: check chk:ewk-definition
1. Find the best constants $a_0$ and $a_1$ for $A = \begin{pmatrix} 1 & -3 \\ 3 & 1 \end{pmatrix}$.
2. Is $Lu = -(|x| \, u')'$ uniformly elliptic on $(-1, 1)$?
3. Let $b = 0$ and $c = 0$. Is a constant function a weak solution of $Lu = 0$ in $U$? Is it a solution of the Dirichlet problem for a bounded $U$?
4. Where in the proof of @prop:ewk-transmission does the argument need that $\varphi = 0$ near $\partial U$?
:::
