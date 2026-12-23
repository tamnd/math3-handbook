---
title: Repartitions
---

## Prescribing the poles

We want to find the missing term in Riemann's theorem. We ask a question on the poles of functions. At finitely many points $p$ of $C$ we prescribe the polar part of a function. Is there a function in $k(C)$ with exactly these polar parts and no other poles?

On the line the answer is always yes. Choose the polar parts $\sum_{j \ge 1} c_{a,j}(t - a)^{-j}$ at finitely many points $a$, and a polynomial without constant term as the polar part at $\infty$. The sum of all these expressions is the function (@fig:cdiv-repartition). This is the partial fraction decomposition.

::: figure fig:cdiv-repartition {fig=g7-cdiv-repartition width=0.95}
Polar parts at the four points $0$, $1$, $3$ and $4$ of the line, and one function that has all of them. It is the sum $\frac{1}{t} - \frac{1}{t - 1} + \frac{1}{(t - 3)^2} - \frac{1}{t - 4}$. On a curve of positive genus such a function need not exist.
:::

On the cubic the answer can be no. No function has the polar part $1/w$ at $O$ and no other pole, where $w = x/y$ is the uniformizer.

::: definition def:cdiv-repartition (Repartition)
A **repartition** on $C$ is a family $r = (r_p)_{p \in C}$ of functions $r_p \in k(C)$ such that $r_p \in \mathcal{O}_{C,p}$ for all but finitely many $p$. The set of the repartitions is $\mathcal{R}$. For a divisor $D$ let
$$ \mathcal{R}(D) = \{ r \in \mathcal{R} : \operatorname{ord}_p r_p \ge -n_p(D) \ \text{for all } p \in C \} . $$ {#eq:cdiv-repartition-space}
:::

::: lean def:cdiv-repartition
:::

We add repartitions and multiply them point by point. A function $f \in k(C)$ has only finitely many poles, so the constant family $r_p = f$ is a repartition. In this way $k(C) \subseteq \mathcal{R}$, and $\mathcal{R}$ is a vector space over $k(C)$. We have $\mathcal{R}(D) \cap k(C) = L(D)$.

Take $D = 0$. Two repartitions have the same polar parts if they differ by an element of $\mathcal{R}(0)$. So the polar parts of $r$ belong to a function if and only if $r \in \mathcal{R}(0) + k(C)$. The quotient $\mathcal{R}/(\mathcal{R}(0) + k(C))$ measures how far the answer to our question is from yes.

::: definition def:cdiv-index (Index of speciality)
Let $C$ have genus $g$. The **index of speciality** of a divisor $D$ is $i(D) = l(D) - \deg D - 1 + g$.
:::

::: lean def:cdiv-index
:::

By Riemann's theorem $i(D) \ge 0$ for all $D$, and $i(D) = 0$ if $\deg D$ is large. A divisor with $i(D) > 0$ is called *special*.

::: lemma lem:cdiv-index-step (Two divisors) {lean="none: Mathlib has no finiteness of the quotients of repartitions, so the dimension formula for two divisors has no statement there"}
If $D \le E$, then
$$ \dim_k \frac{\mathcal{R}(E) + k(C)}{\mathcal{R}(D) + k(C)} = i(D) - i(E) . $$ {#eq:cdiv-index-step}
:::

::: proof
First, $\dim_k \mathcal{R}(E)/\mathcal{R}(D) = \deg E - \deg D$. Only the finitely many points with $n_p(D) < n_p(E)$ matter. At such a point the functions $t^{-j}$ with $n_p(D) < j \le n_p(E)$ and a uniformizer $t$ give a basis.

The map from $\mathcal{R}(E)/\mathcal{R}(D)$ to the quotient in @eq:cdiv-index-step is surjective. Its kernel consists of the classes of the $r \in \mathcal{R}(E)$ of the form $r = r' + f$ with $r' \in \mathcal{R}(D)$ and $f \in k(C)$. Then $f = r - r'$ lies in $\mathcal{R}(E) \cap k(C) = L(E)$. So the kernel is $(\mathcal{R}(D) + L(E))/\mathcal{R}(D) \cong L(E)/L(D)$. The dimension in question is
$$ (\deg E - \deg D) - (l(E) - l(D)) = i(D) - i(E) . $$
:::

::: proposition prop:cdiv-index (The index is a dimension) {lean="none: Mathlib has no finiteness of l(D) and of the quotients of repartitions, so the index as a dimension has no statement there"}
For every divisor $D$ on $C$
$$ \dim_k \mathcal{R}/(\mathcal{R}(D) + k(C)) = i(D) . $$ {#eq:cdiv-index}
:::

::: proof
Choose $E \ge D$ of so large a degree that $i(E') = 0$ for all $E' \ge E$ (@thm:cdiv-riemann). By the lemma $\mathcal{R}(E') + k(C) = \mathcal{R}(E) + k(C)$ for all $E' \ge E$. Each repartition lies in $\mathcal{R}(E')$ for some $E' \ge E$. So $\mathcal{R} = \mathcal{R}(E) + k(C)$. Now the lemma for $D \le E$ gives the dimension $i(D) - i(E) = i(D)$.
:::

For $D = 0$ we have $i(0) = 1 - 0 - 1 + g = g$. *The genus is the number of independent conditions on the polar parts of a function.* On the line there is no condition.

::: example ex:cdiv-cubic-condition (The condition on the cubic)
On $y^2 = x^3 - x$ there is one condition. No function has the polar part $1/w$ at $O$ and no other pole. So the repartition $r^O$ with the entry $1/w$ at $O$ and $0$ elsewhere spans the space $\mathcal{R}/(\mathcal{R}(0) + k(C))$. Take the point $p = (0, 0)$ with the uniformizer $y$. The function $y/x = 1/w$ has a pole of order $1$ at $O$ and a pole of order $1$ at $p$. Near $p$ it is $(x^2 - 1)/y$, so its polar part is $-1/y$. Hence the polar parts $a/w$ at $O$ and $b/y$ at $p$ belong to a function if and only if $a + b = 0$. Section 8.8 explains this rule: $a$ and $b$ are, up to one common factor, the residues of a differential.
:::

## Linear forms on repartitions

A condition on the polar parts is a linear form on $\mathcal{R}$ that is $0$ on $\mathcal{R}(D) + k(C)$. Let $\Omega(D)$ be the space of the $k$-linear maps $\omega : \mathcal{R} \to k$ with $\omega = 0$ on $\mathcal{R}(D) + k(C)$. By @prop:cdiv-index
$$ \dim_k \Omega(D) = i(D) . $$ {#eq:cdiv-omega-dimension}
If $D \le E$, then $\Omega(E) \subseteq \Omega(D)$. Let $\Omega$ be the union of all $\Omega(D)$. The sum of a form in $\Omega(D)$ and one in $\Omega(E)$ lies in $\Omega(\min(D, E))$, where the minimum is taken at each point. So $\Omega$ is a vector space over $k$. For $f \in k(C)$ and $\omega \in \Omega$ we put
$$ (f\omega)(r) = \omega(fr) . $$ {#eq:cdiv-omega-product}
If $\omega \in \Omega(D)$ and $f \ne 0$, then $f\omega \in \Omega(D + \operatorname{div} f)$. For let $r \in \mathcal{R}(D + \operatorname{div} f)$. Then $\operatorname{ord}_p(fr_p) \ge -n_p(D)$, so $fr \in \mathcal{R}(D)$ and $\omega(fr) = 0$. And $f \cdot k(C) = k(C)$. So $\Omega$ is a vector space over $k(C)$.

::: example ex:cdiv-line-form (A form on the line)
Let $C = \mathbb{P}^1$ and $u = 1/t$. For a repartition $r$ there is $f \in k(t)$ such that $r_a - f$ is regular at every $a \ne \infty$. It is unique up to adding a polynomial. Write $r_\infty - f = \sum_j c_ju^j$ up to terms of high order in $u$, and put $\omega(r) = c_1$. A polynomial in $t = u^{-1}$ does not change $c_1$, so $\omega$ is well defined. It is $0$ on $k(t)$ and on $\mathcal{R}(-2[\infty])$. It is not $0$, since the repartition with the entry $u$ at $\infty$ and $0$ elsewhere has $\omega(r) = 1$. So $\omega \in \Omega(-2[\infty])$.
:::

::: proposition prop:cdiv-dual (Dimension one) {lean="none: Mathlib has no space of the linear forms on repartitions that vanish on some R(D) + k(C), so its dimension over k(C) has no statement there"}
The vector space $\Omega$ over $k(C)$ has dimension $1$.
:::

::: proof
*The space is not $0$.* For a divisor $D$ of degree $-2$ we have $l(D) = 0$ and $i(D) = 0 + 2 - 1 + g = g + 1 \ge 1$. So $\Omega(D) \ne 0$.

*The dimension is not larger.* Suppose that $\omega_1, \omega_2 \in \Omega$ are linearly independent over $k(C)$. There is a divisor $D$ with $\omega_1, \omega_2 \in \Omega(D)$. Let $q \in C$ and $n \ge 1$. For nonzero $f \in L(nq)$ we have $D + \operatorname{div} f \ge D - nq$, so $f\omega_j \in \Omega(D - nq)$. The map
$$ L(nq) \times L(nq) \to \Omega(D - nq) , \qquad (f_1, f_2) \mapsto f_1\omega_1 + f_2\omega_2 $$ {#eq:cdiv-dual-map}
is injective. Hence $2 \, l(nq) \le i(D - nq)$. On the left we use Riemann's theorem. On the right $l(D - nq) = 0$ if $n > \deg D$. So for all large $n$
$$ 2(n + 1 - g) \le n - \deg D - 1 + g . $$ {#eq:cdiv-dual-count}
This is false if $n$ is large.
:::

## The canonical class

::: lemma lem:cdiv-form-divisor (The largest divisor of a form) {lean="none: Mathlib has no divisors of the linear forms on repartitions, so the largest divisor of a form has no statement there"}
Let $\omega \in \Omega$ with $\omega \ne 0$. Among the divisors $D$ with $\omega \in \Omega(D)$ there is a largest one. We call it $\operatorname{div} \omega$. For $f \in k(C)$ with $f \ne 0$ we have $\operatorname{div}(f\omega) = \operatorname{div} f + \operatorname{div} \omega$.
:::

::: proof
If $\omega \in \Omega(D)$, then $i(D) \ge 1$, so $\deg D$ is bounded above by @thm:cdiv-riemann. Choose $D$ of the largest degree with $\omega \in \Omega(D)$. Let $\omega \in \Omega(E)$ too, and let $M = \max(D, E)$ be the maximum at each point. Then $\mathcal{R}(M) = \mathcal{R}(D) + \mathcal{R}(E)$, since at each point one of the two conditions is the weaker one. So $\omega \in \Omega(M)$. By the choice of $D$, $\deg M \le \deg D$. Since $M \ge D$, we have $M = D$ and $E \le D$.

We saw above that $f\omega \in \Omega(\operatorname{div}\omega + \operatorname{div} f)$. So $\operatorname{div}(f\omega) \ge \operatorname{div} f + \operatorname{div}\omega$. The same inequality for $1/f$ and the form $f\omega$ gives the other direction.
:::

::: definition def:cdiv-canonical (Canonical divisor) {lean="none: Mathlib has no divisors of the linear forms on repartitions, so canonical divisors have no statement there"}
A divisor $K = \operatorname{div}\omega$ with a nonzero $\omega \in \Omega$ is a *canonical divisor* of $C$. By @prop:cdiv-dual and @lem:cdiv-form-divisor the canonical divisors form exactly one class in $\operatorname{Cl}(C)$. This is the **canonical class of a curve**.
:::

For the form in @ex:cdiv-line-form we have $\operatorname{div}\omega = -2[\infty]$. It is at least this divisor. It cannot be larger, since on the line $i(D) = l(D) - \deg D - 1 = 0$ if $\deg D \ge -1$. So on $\mathbb{P}^1$ the canonical divisors are the divisors of degree $-2$.

::: check chk:cdiv-repartitions
1. On $\mathbb{P}^1$ find a function with the polar part $t^2$ at $\infty$, the polar part $3/t$ at $0$, and no other pole. How many such functions are there?
2. On the cubic of @ex:cdiv-cubic-condition, can a function have the polar part $1/w^2$ at $O$ up to a multiple of $1/w$, and no other pole?
3. Let $\omega \in \Omega(D)$ and $\omega \in \Omega(E)$ with $\omega \ne 0$. Why is $i(\max(D, E)) \ge 1$?
:::
