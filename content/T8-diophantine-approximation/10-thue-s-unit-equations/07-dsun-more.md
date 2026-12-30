---
title: More summands
---

For $n \geq 3$ the equation $x_1 + \dots + x_n = 1$ can have infinitely many solutions for a cheap reason: $x + (-x) + 1 = 1$ for every $S$-unit $x$. So we exclude sums with a part that is zero.

::: definition def:dsun-nondegenerate (Nondegenerate solution)
A solution $(x_1, \dots, x_n)$ of $a_1x_1 + \dots + a_nx_n = 1$ in $S$-units is a **nondegenerate solution** if $\sum_{i\in I}a_ix_i \neq 0$ for every nonempty $I \subseteq \{1, \dots, n\}$.
:::

::: theorem thm:dsun-many (Sums of S-units) {lean="none: rests on the p-adic subspace theorem, which is not in Mathlib"}
Assume @thm:dsub-p-adic. Let $K$ be a number field, $S$ a finite set of nonzero primes of $\mathcal{O}_K$, $n \geq 1$ and $a_1, \dots, a_n \in K^\times$. Then $a_1x_1 + \dots + a_nx_n = 1$ has only finitely many nondegenerate solutions in $S$-units of $K$.
:::

The plan of the proof: at each place we replace the largest term by the sum, which is $1$. This makes a product of linear forms small, and the subspace theorem gives a linear relation, which removes one variable.

::: proof
We use induction on $n$, for all $S$ and all $a_i$ at once. For $n = 1$ there is at most one solution. Let $n \geq 2$. We may enlarge $S$ until all $a_i$ are $S$-units, and then replace $a_ix_i$ by $x_i$. So let all $a_i = 1$.

*A relation.* Let $x = (x_1, \dots, x_n)$ be a solution. For each $v \in M_S$ choose an index $i(v)$ with $\lvert x_{i(v)}\rvert_v = \max_i\lvert x_i\rvert_v$. There are finitely many functions $v \mapsto i(v)$, so we fix one. Take the forms $L_{iv} = X_i$ for $i \neq i(v)$ and $L_{i(v)v} = X_1 + \dots + X_n$. They are linearly independent for each $v$, and the last one has the value $1$ at $x$. By the product formula $\prod_{v\in M_S}\lvert x_i\rvert_v = 1$ for each $i$, and so
$$ \prod_{v\in M_S}\prod_{i=1}^n\lvert L_{iv}(x)\rvert_v = \prod_{v\in M_S}\frac{1}{\max_i\lvert x_i\rvert_v} = H(x)^{-1} , $$
since $\lvert x_i\rvert_v = 1$ outside $M_S$. A bound for $H(x)$ bounds the heights of all $x_i/x_1$, so by @thm:dbak-northcott it leaves finitely many points $(x_1 : \dots : x_n)$, and the sum $1$ then determines $x$. Hence $H(x) > 1$ for all but finitely many solutions. For these $H(x)^{-1} < H(x)^{-1/2}$, and @thm:dsub-p-adic with $n \geq 2$ and $\delta = \frac12$ applies. So all solutions, up to finitely many, lie in finitely many proper subspaces of $K^n$.

*One variable takes finitely many values.* Consider the solutions with a fixed relation $\sum_{i\in J}c_ix_i = 0$, all $c_i \neq 0$ and $J \neq \emptyset$. Choose $k \in J$ and eliminate $x_k$. This gives $\sum_{i\neq k}b_ix_i = 1$ with fixed $b_i \in K$. For each solution, remove from this sum the terms with $b_i = 0$ and then a largest set of terms with the sum $0$. What remains is a nondegenerate solution of an equation with the index set $I \neq \emptyset$ and at most $n - 1$ terms. There are finitely many sets $I$, and by induction finitely many values of $(x_i)_{i\in I}$. So for each of the solutions some coordinate $x_j$ lies in a finite set $\Phi$.

*The end.* Fix $j$ and the value $x_j = \varphi \in \Phi$. The sum of the other terms is $1 - \varphi$, and it is not $0$ because the solution is nondegenerate. So $\sum_{i\neq j}\frac{1}{1-\varphi}x_i = 1$ is a nondegenerate solution with $n - 1$ terms, and by induction there are finitely many.
:::

The theorem is not effective for $n \geq 3$, since the subspace theorem is not. The number of nondegenerate solutions has a bound that depends only on $n$ and the rank of the group [@evertseschlickeweischmidt2002].

*Zero partial sums.* Every solution of $x_1 + \dots + x_n = 1$ splits into a nondegenerate part with the sum $1$ and minimal blocks with the sum $0$. In a block the quotients of the terms take finitely many values, again by the theorem. So the solutions lie in finitely many families, each with one free $S$-unit for each block.

## Zeros of recurrences

::: corollary cor:dsun-recurrence (Zeros of a linear recurrence) {lean="none: rests on the p-adic subspace theorem, which is not in Mathlib"}
Assume @thm:dsub-p-adic. Let $u_m = c_1\alpha_1^m + \dots + c_k\alpha_k^m$ for $m \geq 0$, with $k \geq 1$, nonzero algebraic numbers $c_i$, and nonzero algebraic numbers $\alpha_i$ such that no quotient $\alpha_i/\alpha_j$ with $i \neq j$ is a root of unity. Then $u_m = 0$ for only finitely many $m$.
:::

::: proof
For $k = 1$, $u_m = c_1\alpha_1^m$ is never $0$. Let $k \geq 2$, and let $K$ contain all $c_i$ and $\alpha_i$. Choose $S$ so that all of them are $S$-units. If $u_m = 0$, then $\sum_{i<k}(-c_i/c_k)(\alpha_i/\alpha_k)^m = 1$. Remove a largest set of terms with the sum $0$. By @thm:dsun-many the powers $(\alpha_i/\alpha_k)^m$ of the remaining terms take finitely many values. At least one term remains, and as $\alpha_i/\alpha_k$ is not a root of unity, each value occurs for at most one $m$.
:::

A recurrence $u_{m+k} = s_1u_{m+k-1} + \dots + s_ku_m$ with $s_k \neq 0$, whose characteristic polynomial has simple roots, has this form after we drop the roots with $c_i = 0$ (@prop:eig-recurrence). For $u_{m+2} = u_{m+1} - 2u_m$ with $u_0 = 0$ and $u_1 = 1$ the zeros are finitely many, because the quotient $\frac{1 + \sqrt{-7}}{1 - \sqrt{-7}} = \frac{-3 + \sqrt{-7}}{4}$ of the roots is not an algebraic integer. The hypothesis on the quotients is needed: $1^m + (-1)^m$ is $0$ for every odd $m$. By the theorem of Skolem, Mahler and Lech the zeros of a linear recurrence always form a finite set together with finitely many arithmetic progressions. Skolem proved this over $\mathbb{Q}$ with $p$-adic series [@skolem1934].

::: check chk:dsun-more
1. Is $(2, -1, 3, -3)$ a nondegenerate solution of $x_1 + x_2 + x_3 + x_4 = 1$?
2. Which coordinate forms does the proof of @thm:dsun-many use at a place $v$ with $i(v) = 1$ for $n = 3$?
3. The Fibonacci numbers have $\alpha_1/\alpha_2 = -\frac{3 + \sqrt5}{2}$. Why is this not a root of unity?
:::
