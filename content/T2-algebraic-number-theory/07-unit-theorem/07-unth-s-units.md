---
title: Units with finitely many primes in the denominator
---

In $\mathbb{Z}$ the only units are $1$ and $-1$. If we allow the prime $2$ in denominators, then $2, \frac12, 4, \frac14, \dots$ become units too. The new units are found with the class group, and then the unit theorem holds again with a larger rank.

## The group of S-units

Let $S$ be a finite set of nonzero primes of $\mathcal{O}_K$. Chapter 6 defines the ring $\mathcal{O}_{K,S}$ of the [[s-integers|S-integers]] (@def:fcls-s-integers): the elements $\alpha \in K$ with $\alpha = 0$ or $v_{\mathfrak{p}}(\alpha) \geq 0$ for all primes $\mathfrak{p} \notin S$.

::: definition def:unth-s-unit (S-unit)
An **S-unit** of $K$ is a unit of the ring $\mathcal{O}_{K,S}$. That is an element $u \in K^{\times}$ with $v_{\mathfrak{p}}(u) = 0$ for every prime $\mathfrak{p} \notin S$. The group of the $S$-units is written $\mathcal{O}_{K,S}^{\times}$.
:::

::: lean def:unth-s-unit
:::

In other words, the ideal $(u)$ is a product of powers of the primes in $S$, with exponents in $\mathbb{Z}$. For $K = \mathbb{Q}$ and $S = \{2, 3\}$ the $S$-units are the numbers $\pm2^a3^b$. For $S = \emptyset$ they are the units of $K$.

::: theorem thm:unth-s-units (The unit theorem for S-units) {lean="none: Mathlib does not have the theorem on S-units, whose proof extends the unit theorem by the primes in S"}
Let $K$ be a number field of signature $(r_1, r_2)$ and $S$ a finite set of nonzero primes of $\mathcal{O}_K$. Then
$$ \mathcal{O}_{K,S}^{\times} \cong \mu_K \times \mathbb{Z}^{r_1+r_2-1+\lvert S\rvert} . $$
:::

::: proof
Let $S = \{\mathfrak{p}_1, \dots, \mathfrak{p}_s\}$. The map
$$ v \colon \mathcal{O}_{K,S}^{\times} \to \mathbb{Z}^s, \qquad v(u) = (v_{\mathfrak{p}_1}(u), \dots, v_{\mathfrak{p}_s}(u)) $$
is a homomorphism. If $v(u) = 0$, then all valuations of $u$ are $0$, so $(u) = (1)$ and $u$ is a unit of $\mathcal{O}_K$. So the kernel is $\mathcal{O}_K^{\times}$. For the image let $h = h_K$ be the class number (@def:fcls-class-number). It is finite by @thm:fcls-finite. The class of $\mathfrak{p}_i$ has an order that divides $h$, so $\mathfrak{p}_i^h = (\pi_i)$ is principal. Hence $\pi_i$ is an $S$-unit, and $v(\pi_i)$ is $h$ times the $i$-th standard vector. So $h\mathbb{Z}^s \subseteq v(\mathcal{O}_{K,S}^{\times}) \subseteq \mathbb{Z}^s$. By A3, @thm:fab-subgroup-free, the image is free, and its rank is $s$.

Choose $S$-units $\eta_1, \dots, \eta_s$ whose images are a basis of $v(\mathcal{O}_{K,S}^{\times})$. For each $S$-unit $u$ there are unique integers $l_i$ with $v(u) = \sum_il_iv(\eta_i)$. Then $u\eta_1^{-l_1}\cdots\eta_s^{-l_s}$ is in the kernel $\mathcal{O}_K^{\times}$. So $\mathcal{O}_{K,S}^{\times} \cong \mathcal{O}_K^{\times} \times \mathbb{Z}^s$, and @thm:unth-dirichlet gives the first factor.
:::

The proof shows how to find generators: fundamental units, and one $S$-unit for each vector of a basis of the image. The image is all of $\mathbb{Z}^s$ exactly when every prime in $S$ is principal.

::: example ex:unth-s-units (Two groups of S-units)
1. Let $K = \mathbb{Q}(\sqrt2)$ and let $S$ consist of $(\sqrt2)$ and the two primes $(3 + \sqrt2)$, $(3 - \sqrt2)$ over $7$. All are principal. So the $S$-units are $\pm(1 + \sqrt2)^a(\sqrt2)^b(3 + \sqrt2)^c(3 - \sqrt2)^d$, and the rank is $4$.
2. Let $K = \mathbb{Q}(\sqrt{-5})$ and $S = \{\mathfrak{p}_2\}$ with $\mathfrak{p}_2 = (2, 1 + \sqrt{-5})$. The rank is $0 + 1$. The ideal $\mathfrak{p}_2$ is not principal, because $x^2 + 5y^2 = 2$ has no solution in integers. But $\mathfrak{p}_2^2 = (2)$. So the image is $2\mathbb{Z}$, and the $S$-units are $\pm2^a$.
:::

For $K = \mathbb{Q}$ we can draw the group, as in @fig:unth-s-units. The vector $(\log\lvert u\rvert, v_2(u), v_3(u))$ is determined by its last two coordinates. So the positive $S$-units for $S = \{2, 3\}$ are the points of $\mathbb{Z}^2$.

::: figure fig:unth-s-units {fig=t2-unth-s-units width=0.72}
The positive $S$-units $2^a3^b$ of $\mathbb{Q}$ for $S = \{2, 3\}$ as the points $(a, b)$ of a lattice of rank $2$. On the line $a\log2 + b\log3 = 0$ the number $2^a3^b$ would be $1$. No point but the origin lies on it. The marked points $(3, 0)$ and $(0, 2)$ are $8$ and $9$, on two parallels of the line that are close together.
:::

## The equation $x + y = 1$

The points $8$ and $9$ of the figure are $S$-units with the difference $1$. How often does this happen? We divide $8 + 1 = 9$ by $9$ and get a solution of $x + y = 1$. The **S-unit equation** is the equation
$$ x + y = 1, \qquad x, y \in \mathcal{O}_{K,S}^{\times} . $$ {#eq:unth-s-unit-equation}
Many questions lead to it, because a sum of units that is $0$ can be divided by one of them.

::: example ex:unth-two (The case $K = \mathbb{Q}$, $S = \{2\}$)
Let $x = \pm2^a$ and $y = \pm2^b$ with $x + y = 1$. If both are positive, then both are less than $1$. So both are at most $\frac12$, and $x = y = \frac12$. If one is negative, say $y$, then $x = 1 + \lvert y\rvert$ and $2^a = 1 + 2^b$. So $2^a > 1$ is an even integer, $2^b$ is odd, and $b = 0$, $a = 1$. The solutions are
$$ (\tfrac12, \tfrac12), \quad (2, -1), \quad (-1, 2) . $$
:::

::: proposition prop:unth-two-three (The case $S = \{2, 3\}$) {lean="none: the 21 solutions for the primes 2 and 3 need a full case analysis that Mathlib does not have"}
The equation $x + y = 1$ has exactly $21$ solutions $(x, y)$ in $S$-units of $\mathbb{Q}$ for $S = \{2, 3\}$. They come from the four equations
$$ 1 + 1 = 2, \qquad 1 + 2 = 3, \qquad 1 + 3 = 4, \qquad 1 + 8 = 9 $$
when we divide by one of the terms and change signs.
:::

The proof is @exr:unth-two-three. After removing common factors, one must solve $2^a - 3^b = \pm1$, and this needs only congruences and a factorization. For example, $1 + 8 = 9$ gives the six solutions $(\frac19, \frac89)$, $(\frac89, \frac19)$, $(9, -8)$, $(-8, 9)$, $(\frac98, -\frac18)$ and $(-\frac18, \frac98)$.

For larger fields and sets $S$ such elementary arguments do not suffice. But the finiteness is general.

::: theorem thm:unth-s-unit-equation (Finiteness, stated without proof) {lean="none: the finiteness of the S-unit equations needs the theory of Baker or of Schmidt, which Mathlib does not have"}
Let $K$ be a number field and $S$ a finite set of nonzero primes of $\mathcal{O}_K$. The equation $x + y = 1$ has only finitely many solutions in $S$-units of $K$.
:::

Siegel's work of 1921 gives the case of the units of $K$ [@siegel1921a], and Mahler treated $K = \mathbb{Q}$ with any $S$ in 1933 [@mahler1933]. The general case follows from a theorem of Parry of 1950 [@parry1950], as the introduction of [@evertsegyory2013] explains. We do not use it. The early proofs do not give a bound for the size of the solutions, so they do not give a method to find them all. Later proofs do. The set $S$ must be fixed. Each rational number $x \neq 0, 1$ gives a solution $x + (1 - x) = 1$ for some finite set $S$.

::: check chk:unth-s-units
1. Find the rank of the group of $S$-units for $K = \mathbb{Q}(\sqrt[3]2)$ when $S$ consists of all primes over $2$ and $5$.
2. Let $K = \mathbb{Q}(\sqrt{-5})$ and let $S$ consist of the two primes over $3$. Find generators of the $S$-units.
3. Which solutions of $x + y = 1$ for $S = \{2, 3\}$ come from $1 + 1 = 2$ and $1 + 2 = 3$?
:::
