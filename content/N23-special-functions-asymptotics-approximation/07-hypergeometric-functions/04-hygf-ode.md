---
title: The differential equation and the neighbors
---

## The equation

The quotient of neighboring coefficients is a rational function of $n$. For the function this means a linear differential equation with polynomial coefficients. The operator $\theta = z \frac{d}{dz}$ makes this visible, because $\theta z^n = n z^n$.

::: proposition prop:hygf-ode (The hypergeometric equation) {lean="none: Mathlib has no differential equation for the hypergeometric function"}
Consider the equation
$$ z (1 - z) \, w'' + \big( c - (a + b + 1) z \big) \, w' - ab \, w = 0 . $$ {#eq:hygf-ode}

1. If $c \notin \{0, -1, -2, \dots\}$, then $F(a, b; c; z)$ is a solution on $\mathbb{C} \setminus [1, \infty)$. Each solution that is holomorphic near $0$ is a constant multiple of it.
2. If $c \notin \{2, 3, 4, \dots\}$, then $z^{1-c} F(a - c + 1, b - c + 1; 2 - c; z)$ is a solution on $D = \mathbb{C} \setminus \big( (-\infty, 0] \cup [1, \infty) \big)$.
3. On a connected open set $G \subseteq \mathbb{C} \setminus \{0, 1\}$ the holomorphic solutions form a vector space of dimension at most 2. On $D$ the solutions in 1 and 2 form a basis if $c \notin \mathbb{Z}$.
:::

::: proof
*A second form of the equation.* Since $\theta^2 w = z^2 w'' + z w'$, a computation shows that $z$ times the left side of @eq:hygf-ode is $\theta (\theta + c - 1) w - z (\theta + a)(\theta + b) w$. So for $z \ne 0$ the equation is
$$ \theta (\theta + c - 1) \, w = z \, (\theta + a)(\theta + b) \, w . $$ {#eq:hygf-ode-theta}

*Part 1.* Let $w = \sum_n u_n z^n$ near 0. We compare the coefficients of $z^{n+1}$ in @eq:hygf-ode-theta. The coefficient of $z^0$ is 0 on both sides, and for $n \ge 0$
$$ (n + 1)(n + c) \, u_{n+1} = (n + a)(n + b) \, u_n . $$ {#eq:hygf-coefficient-recurrence}
The coefficients of $F$ satisfy this. If $c \notin \{0, -1, -2, \dots\}$, then $u_0$ determines all $u_n$, so $w = u_0 F$. The equation holds for $F$ near 0, and by the identity theorem it holds on $\mathbb{C} \setminus [1, \infty)$.

*Part 2.* For a number $s$ and a holomorphic $v$ on $D$ we have $\theta (z^s v) = z^s (\theta + s) v$. We put $w = z^{1-c} v$ into @eq:hygf-ode-theta and cancel $z^{1-c}$:
$$ (\theta + 1 - c) \, \theta \, v = z \, (\theta + a - c + 1)(\theta + b - c + 1) \, v . $$
This is again @eq:hygf-ode-theta, with $a - c + 1$, $b - c + 1$ and $2 - c$ in place of $a$, $b$ and $c$. So part 1 gives the solution $v = F(a - c + 1, b - c + 1; 2 - c; z)$ if $2 - c \notin \{0, -1, -2, \dots\}$.

*Part 3.* Let $z_0 \in G$. Near $z_0$ the equation has the form $w'' = p w' + q w$ with holomorphic $p$ and $q$. Repeated differentiation expresses all derivatives of $w$ at $z_0$ by $w(z_0)$ and $w'(z_0)$. If both numbers are 0, then the Taylor series of $w$ is 0, and $w = 0$ on $G$. So the linear map $w \mapsto (w(z_0), w'(z_0))$ is injective, and the dimension is at most 2.

Let $c \notin \mathbb{Z}$, and suppose that $z^{1-c} F(a - c + 1, b - c + 1; 2 - c; z) = \lambda F(a, b; c; z)$ on $D$. Both hypergeometric functions are 1 at 0. So near 0 the function $z^{1-c}$ is equal to a function that is holomorphic at 0. But the limits of $z^{1-c}$ from above and from below at a point of $(-\infty, 0)$ differ by the factor $e^{2 \pi i (1 - c)} \ne 1$. This is a contradiction. So the two solutions are independent, and they form a basis.
:::

If $c = 1$, the two solutions are equal. The second solution then contains $\ln z$, by the method of @sec:frob-method. If $c$ is another integer, one of the two functions is not defined, and in general a logarithm appears again.

The points 0, 1 and $\infty$ are the singular points of the equation. The substitutions $z \to 1 - z$ and $z \to \frac1z$ permute them. The table shows how the solutions behave there. The entries for 1 and $\infty$ come from the next section.

| Point | Exponents | Solutions |
| --- | --- | --- |
| $0$ | $0$ and $1 - c$ | like $1$ and $z^{1-c}$ |
| $1$ | $0$ and $c - a - b$ | like $1$ and $(1 - z)^{c-a-b}$ |
| $\infty$ | $a$ and $b$ | like $z^{-a}$ and $z^{-b}$ |

::: example ex:hygf-second-solution (The equation of the inverse sine)
Let $a = b = \frac12$ and $c = \frac32$. One solution is $F(\frac12, \frac12; \frac32; z) = \frac{\arcsin \sqrt z}{\sqrt z}$. The second one is $z^{-1/2} F(0, 0; \frac12; z) = \frac{1}{\sqrt z}$. So the general solution for $0 < z < 1$ is $\frac{1}{\sqrt z} (C_1 + C_2 \arcsin \sqrt z)$.
:::

## Contiguous relations

Gauss called two functions $F$ contiguous if one parameter differs by 1 and the others are equal. We write only the parameter that changes: $F$ is $F(a, b; c; z)$, and $F(a + 1)$ is $F(a + 1, b; c; z)$. A **contiguous relation** is a linear relation between $F$ and two of its six neighbors, with coefficients that are rational functions of $a$, $b$, $c$ and $z$. Each choice of two neighbors gives a relation, so there are 15 of them. We prove three.

::: proposition prop:hygf-contiguous (Three contiguous relations) {lean="none: Mathlib has no contiguous relations"}
Let $c \notin \{0, -1, -2, \dots\}$ and $z \in \mathbb{C} \setminus [1, \infty)$. Then
$$ (c - a) \, F(a - 1) + \big( 2a - c + (b - a) z \big) \, F + a (z - 1) \, F(a + 1) = 0 , $$ {#eq:hygf-contiguous-a}
$$ (b - a) \, F + a \, F(a + 1) - b \, F(b + 1) = 0 . $$ {#eq:hygf-contiguous-ab}
If also $c \ne 1$, then
$$ c (c - 1)(z - 1) \, F(c - 1) + c \big( c - 1 - (2c - a - b - 1) z \big) \, F + (c - a)(c - b) \, z \, F(c + 1) = 0 . $$ {#eq:hygf-contiguous-c}
:::

::: proof
The plan is to write each neighbor with $F$ and $\theta F$. Two neighbors then give a relation without $\theta F$. By the identity theorem it is enough to take $|z| < 1$. We claim
$$ \begin{aligned} a \, F(a + 1) &= \theta F + a F , \qquad (c - 1) \, F(c - 1) = \theta F + (c - 1) F , \\ (c - a) \, F(a - 1) &= (1 - z) \, \theta F + (c - a - bz) \, F , \\ \tfrac{(c - a)(c - b)}{c} \, z \, F(c + 1) &= (1 - z) \, \theta F + (c - a - b) \, z F . \end{aligned} $$ {#eq:hygf-neighbors}
Let $u_n$ be the coefficients of $F$. The first formula is $a \, (a + 1)_n = (a + n) (a)_n$, and there is the same formula for $b$. The second formula is $(c - 1)(c)_n = (c - 1)_n (c - 1 + n)$.

For the third formula let $n \ge 1$ and $p_n = \frac{(a)_{n-1} (b)_n}{(c)_n \, n!}$. Then $u_n = (n + a - 1) p_n$ and $(n - 1 + b) u_{n-1} = n (n + c - 1) p_n$, and the coefficient of $z^n$ in $F(a - 1)$ is $(a - 1) p_n$. So the coefficient of $z^n$ on the right side is
$$ (n + c - a) \, u_n - (n - 1 + b) \, u_{n-1} = p_n \big( (n + c - a)(n + a - 1) - n (n + c - 1) \big) = (c - a)(a - 1) \, p_n . $$
For $z^0$ both sides have the coefficient $c - a$.

For the fourth formula we use the computation of $n u_n - (n + 1) u_{n+1}$ in the proof of @thm:hygf-gauss. The coefficient of $z^{n+1}$ on the right side is
$$ (n + 1) u_{n+1} - n u_n + (c - a - b) u_n = u_n \, \frac{(c - a)(c - b)}{c + n} , $$
and $\frac{c \, u_n}{c + n}$ is the coefficient of $z^n$ in $F(c + 1)$.

*The relations.* We subtract $(1 - z)$ times the first formula from the third one and get @eq:hygf-contiguous-a. The difference of the first formula and the same formula for $b$ is @eq:hygf-contiguous-ab. We subtract $(1 - z)$ times the second formula from the fourth one and multiply by $c$. This is @eq:hygf-contiguous-c.
:::

The relation @eq:hygf-contiguous-c at $z = 1$ is the step @eq:hygf-gauss-step in the proof of Gauss's theorem. In @eq:hygf-neighbors we also see why any three functions whose parameters differ by integers have a linear relation. Each of them is a combination of $F$ and $\theta F$, and three vectors in a space of dimension 2 are dependent.

::: example ex:hygf-recurrence (Polynomials by a recurrence)
Let $F_n = F(-n, b; c; z)$. The relation @eq:hygf-contiguous-a with $a = -n$ is
$$ (c + n) \, F_{n+1} = \big( c + 2n - (n + b) z \big) \, F_n - n (1 - z) \, F_{n-1} . $$
For $b = \frac12$, $c = 1$ and $z = \frac12$ we start with $F_0 = 1$ and $F_1 = \frac34$. The recurrence gives $F_2 = 0.59375$ and $F_3 = 0.4921875$, and the sums @eq:hygf-gauss give the same numbers. At $z = 1$ the last term disappears, and what remains is $F_{n+1} = \frac{c - b + n}{c + n} F_n$. This is Vandermonde's sum again.
:::

A recurrence of this kind has two independent solutions. If the other solution grows faster than $F$, then rounding errors grow with it, and one must use the recurrence in the other direction.

::: check chk:hygf-ode
1. Write down @eq:hygf-ode for $K$, that is for $a = b = \frac12$, $c = 1$. What do the exponents at 0 say?
2. Compare the coefficients of $z^1$ in @eq:hygf-contiguous-ab.
3. Find a basis of the solutions for $a = 1$, $b = \frac12$, $c = \frac12$ on $0 < z < 1$ in closed form.
:::
