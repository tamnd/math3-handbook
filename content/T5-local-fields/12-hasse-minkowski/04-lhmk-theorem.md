---
title: The theorem
---

::: theorem thm:lhmk-hasse-minkowski (Hasse and Minkowski) {lean="none: Mathlib has no Hasse-Minkowski theorem"}
Let $Q$ be a quadratic form in $n \geq 1$ variables over $\mathbb{Q}$. There is an $x \in \mathbb{Q}^n$ with $x \neq 0$ and $Q(x) = 0$ if and only if for each place $v$ of $\mathbb{Q}$ there is an $x_v \in \mathbb{Q}_v^n$ with $x_v \neq 0$ and $Q(x_v) = 0$.
:::

This is the full [[hasse-minkowski-theorem|Hasse-Minkowski theorem]]. T2 stated it and proved the case $n = 3$ (@thm:padl-hasse-minkowski). The theorem does not ask for any relation between the local zeros $x_v$. They can be found one by one.

::: proof
A zero over $\mathbb{Q}$ is a zero over each $\mathbb{Q}_v$. This is one direction. For the other direction let $Q$ have a zero over each $\mathbb{Q}_v$.

*Plan.* We go up with the rank. Ranks $2$ and $3$ are known arithmetic. In rank $4$ we split $Q$ into two binary forms and look for a rational number that both represent. The last section finds a number with the right symbols, and rank $3$ shows that both forms represent it. From rank $5$ on we split off a binary form again and choose one value of it. The value must be good at finitely many places only, because a unit form of rank $3$ has a zero.

*Reduction.* By @thm:form-orthogonal-basis we may take $Q = a_1x_1^2 + \dots + a_nx_n^2$ with $a_i \in \mathbb{Q}$. If some $a_i$ is $0$, then the $i$-th unit vector is a zero over $\mathbb{Q}$. So let all $a_i \neq 0$. We may multiply $Q$ by an element of $\mathbb{Q}^\times$. For $n = 1$ there is no local zero, and nothing is to prove.

*Rank $2$.* Let $Q = x_1^2 - ax_2^2$. The zero over $\mathbb{R}$ shows $a > 0$, and the zero over $\mathbb{Q}_p$ shows that $a$ is a square in $\mathbb{Q}_p$. So $v_p(a)$ is even for each prime $p$. Hence $a = \prod_p p^{v_p(a)}$ is the square of a rational number, and $Q$ has a zero.

*Rank $3$.* This is @thm:padl-ternary. @sec:lhmk-computing gives a second proof that also finds the zero.

*Common values.* We will use the following remark twice. Let $f$ and $g$ be nondegenerate forms over a field, and let $f \perp (-g)$ have a zero $(y, z)$. Then $f$ and $g$ represent a common number that is not $0$. This is so if $f(y) = g(z) \neq 0$. If $f(y) = g(z) = 0$, then $y \neq 0$ or $z \neq 0$. So one of the forms is isotropic, and it represents every number by @prop:lqfm-isotropic, also the values of the other form.

*Rank $4$.* We write $Q = \langle a, b, -c, -d \rangle$. Let $v$ be a place. By the remark there is an $x_v \in \mathbb{Q}_v^\times$ that both $\langle a, b \rangle$ and $\langle c, d \rangle$ represent over $\mathbb{Q}_v$. By @lem:lqfm-binary-values
$$ (x_v, -ab)_v = (a, b)_v \quad \text{and} \quad (x_v, -cd)_v = (c, d)_v . $$ {#eq:lhmk-common-value}
The lemma is stated for local fields, but its proof uses only that the symbol is multiplicative. So it is true for $\mathbb{R}$ too.

We use @thm:lhmk-given-symbols with the two numbers $-ab$ and $-cd$ and with the signs $(a, b)_v$ and $(c, d)_v$. Conditions 1 and 2 hold by the product formula, and condition 3 is @eq:lhmk-common-value. So there is an $x \in \mathbb{Q}^\times$ with
$$ (x, -ab)_v = (a, b)_v \quad \text{and} \quad (x, -cd)_v = (c, d)_v \quad \text{for all } v . $$
By the same lemma $\langle a, b \rangle$ represents $x$ over each $\mathbb{Q}_v$. So the form $\langle a, b, -x \rangle$ has a zero over each $\mathbb{Q}_v$. It has rank $3$, and we already know the theorem for this rank. So it has a zero over $\mathbb{Q}$, and $\langle a, b \rangle$ represents $x$ over $\mathbb{Q}$ by @cor:lqfm-represents. In the same way $\langle c, d \rangle$ represents $x$ over $\mathbb{Q}$. From $au_1^2 + bu_2^2 = x = cu_3^2 + du_4^2$ we get the zero $(u_1, u_2, u_3, u_4)$ of $Q$. It is not $0$, because $x \neq 0$.

*Rank $n \geq 5$.* We use induction and suppose the theorem for rank $n - 1$. We write $Q = h \perp (-g)$ with
$$ h = \langle a_1, a_2 \rangle , \qquad g = \langle -a_3, \dots, -a_n \rangle . $$
The rank of $g$ is $n - 2 \geq 3$. Let $S$ be the finite set of places that contains $\infty$, $2$ and all primes $p$ with $v_p(a_i) \neq 0$ for some $i \geq 3$.

Let $v \in S$. By the remark on common values there is a $c_v \in \mathbb{Q}_v^\times$ that both $h$ and $g$ represent, $h(y_v) = c_v = g(z_v)$ with $y_v \in \mathbb{Q}_v^2$. The polynomial map $h$ is continuous, and the class $c_v\mathbb{Q}_v^{\times 2}$ is open. So $h(y) \in c_v\mathbb{Q}_v^{\times 2}$ for each $y$ close to $y_v$. By weak approximation, used for the two coordinates, there is one $y \in \mathbb{Q}^2$ that is close to $y_v$ for all $v \in S$. Let $c = h(y)$. Then
$$ c \in c_v\mathbb{Q}_v^{\times 2} \quad \text{for all } v \in S . $$ {#eq:lhmk-choice}

Now look at the form $Q_1 = \langle c \rangle \perp (-g)$ of rank $n - 1$. We show that it has a zero over each $\mathbb{Q}_v$.

- For $v \in S$ the form $g$ represents $c_v$, and so it represents $c$ by @eq:lhmk-choice. So $Q_1$ has a zero.
- For $v \notin S$ the form $g$ is a unit form of rank at least $3$, and $v$ is an odd prime. By @prop:lqfm-unimodular $g$ has a zero, and so has $Q_1$.

By the induction hypothesis $Q_1$ has a zero over $\mathbb{Q}$. So there are $t \in \mathbb{Q}$ and $z \in \mathbb{Q}^{n - 2}$, not both $0$, with $ct^2 = g(z)$. Then $h(ty) = t^2c = g(z)$, and $(ty, z)$ is a zero of $Q$. It is not $0$: if $z = 0$, then $t \neq 0$, and $y \neq 0$ because $h(y) = c \neq 0$.
:::

@fig:lhmk-common-value shows the step for rank $4$, and @fig:lhmk-induction shows the step from rank $n - 1$ to rank $n$.

::: figure fig:lhmk-common-value {fig=t5-lhmk-common-value width=0.95}
The forms $x^2 + 3y^2$ and $5z^2 + 7w^2$. At each place there is one box for each square class. A filled box is a class that the form represents. The thick frame marks the class of $3$. The number $3$ is in a class that both forms represent, at every place. For $p \neq 2, 3, 5, 7$ both forms represent all units, so $3$ is no problem there.
:::

::: example ex:lhmk-rank-four (A common value)
Let $Q = x^2 + 3y^2 - 5z^2 - 7w^2$. We look for a rational number $c$ with
$$ (c, -3)_v = (1, 3)_v = 1 \quad \text{and} \quad (c, -35)_v = (5, 7)_v \quad \text{for all } v . $$
The signs $(5, 7)_v$ are $-1$ for $v = 5$ and $v = 7$, and $1$ at the other places. We try $c = 3$. As $(3, -3)_v = 1$ always, the first condition holds. For the second we compute $(3, -35)_5 = \left(\frac35\right) = -1$, $(3, -35)_7 = \left(\frac37\right) = -1$, $(3, -35)_3 = \left(\frac{-35}3\right) = \left(\frac13\right) = 1$ and $(3, -35)_2 = (-1)^{e(3)e(-35)} = 1$, because $-35 \equiv 5 \pmod 8$. So $c = 3$ is right at all places.

Both forms must now represent $3$ over $\mathbb{Q}$, and also $12 = 4 \cdot 3$. We find $12 = 3^2 + 3 \cdot 1^2$ and $12 = 5 \cdot 1^2 + 7 \cdot 1^2$. This gives the zero $(3, 1, 1, 1)$ of $Q$.
:::

::: figure fig:lhmk-induction {fig=t5-lhmk-induction width=0.95}
The step from rank $n - 1$ to rank $n$. The binary part $h$ is replaced by one of its values $c$. In the finite set $S$ the number $c$ is chosen so that $g$ represents it. At all other places $g$ has a zero, and any $c$ is good.
:::

::: example ex:lhmk-rank-five (One value for all places)
Let $Q = x_1^2 + x_2^2 + x_3^2 - 7x_4^2 - 15x_5^2$. We write it as $h \perp (-g)$ with $h = \langle -7, -15 \rangle$ and $g = \langle -1, -1, -1 \rangle$. Here $S = \{\infty, 2\}$. We need a value $c = -(7s^2 + 15t^2)$ such that $-c$ is a sum of three squares in $\mathbb{R}$ and in $\mathbb{Q}_2$. The value $7$ is bad at $2$, and so is $15$. But $7 + 15 = 22$ is good: $22 = 2 \cdot 11$ has odd valuation, so it is not $-1$ times a square in $\mathbb{Q}_2$. In fact $22 = 9 + 9 + 4$, and $(3, 3, 2, 1, 1)$ is a zero.

By @ex:lhmk-one-bad-place the form without $x_5$ has no zero at $2$. One more variable was enough.
:::

::: pitfall pit:lhmk-one-variable-more (Zeros, and no more than zeros)
The theorem speaks about homogeneous equations and about one zero. It does not say that a system of two quadratic equations has a solution if it has one at each place. This is false in general. The equation of @sec:lhmk-failure gives an example, because it is the same as the system $2y^2 = u^2 - 17w^2$, $uw = t^2$. It also says nothing about solutions in $\mathbb{Z}$ of $Q(x) = a$. There the condition at each prime is a condition in $\mathbb{Z}_p$, and @sec:lhmk-integral shows that all of them together are not enough.
:::

::: check chk:lhmk-theorem
1. Where does the proof for rank $4$ use Dirichlet's theorem? Does the proof for rank $5$ use it?
2. Find a number that both $\langle 1, 1 \rangle$ and $\langle 3, 7 \rangle$ represent over $\mathbb{Q}$, or show that there is none.
3. Why does the argument for rank $5$ not work for rank $4$? Look at the places outside of $S$.
:::
