---
title: Uniform dimension
---

A vector space has a dimension because all its bases have the same size. A module with no infinite direct sum has a dimension of a weaker kind: all essential direct sums of uniform submodules have the same number of terms.

## Direct sums

A family $(V_i)_{i \in I}$ of submodules of $M$ is independent, and its sum is direct, when an equation $v_{i_1} + \cdots + v_{i_k} = 0$ with $v_{i_j} \in V_{i_j}$ and distinct indices forces each $v_{i_j} = 0$. For a finite family this means $V_j \cap \sum_{i \neq j} V_i = 0$ for each $j$. If $V_1 \oplus \cdots \oplus V_k$ is direct and $V \cap (V_1 \oplus \cdots \oplus V_k) = 0$, then $V_1 \oplus \cdots \oplus V_k \oplus V$ is direct. We say that $M$ contains an infinite direct sum when it has an independent family of nonzero submodules indexed by $\mathbb{N}$.

## The theorem

::: theorem thm:gold-uniform-dimension (Uniform dimension) {lean="none: Mathlib has no uniform dimension"}
Let $M$ be a module that contains no infinite direct sum of nonzero submodules.

1. If $M \neq 0$, then $M$ has a uniform submodule.
2. There are uniform submodules $U_1, \ldots, U_n$ of $M$, for some $n \geq 0$, such that $U_1 \oplus \cdots \oplus U_n \subseteq_e M$.
3. Let $U_1 \oplus \cdots \oplus U_n \subseteq_e M$ with each $U_i$ uniform. If $V_1 \oplus \cdots \oplus V_m$ is a direct sum of nonzero submodules of $M$, then $m \leq n$.

So the number $n$ in part 2 is the same for all choices of the $U_i$.
:::

The proof of part 3 trades the $V_j$ one at a time for some of the $U_i$, and @fig:gold-uniform draws one trade.

::: proof
1. Suppose that $M \neq 0$ has no uniform submodule. Then no nonzero submodule $B$ of $M$ is uniform, so $B$ has nonzero submodules $A'$ and $B'$ with $A' \cap B' = 0$. Put $B_0 = M$. Choose nonzero submodules $A_1, B_1$ of $B_0$ with $A_1 \cap B_1 = 0$. Then choose nonzero submodules $A_2, B_2$ of $B_1$ with $A_2 \cap B_2 = 0$, and go on: for each $k \geq 1$ we choose nonzero $A_{k+1}, B_{k+1} \subseteq B_k$ with $A_{k+1} \cap B_{k+1} = 0$. These are infinitely many choices, each one depending on the one before. For $j > k$ we have $A_j \subseteq B_{j-1} \subseteq B_k$.

We show that the family $(A_k)$ is independent. Let $a_k + a_{k+1} + \cdots + a_j = 0$ with $a_i \in A_i$. Then $a_k = -(a_{k+1} + \cdots + a_j)$ lies in $A_k \cap B_k = 0$. By induction on the number of terms all the $a_i$ are $0$. So $M$ contains the infinite direct sum $A_1 \oplus A_2 \oplus \cdots$, a contradiction.

2. If $M = 0$, take $n = 0$: the empty sum $0$ is essential in $0$. Let $M \neq 0$. By part 1, $M$ has a uniform submodule $U_1$. Suppose that uniform $U_1, \ldots, U_k$ with a direct sum $S_k$ are chosen. If $S_k \subseteq_e M$, we stop with $n = k$. If not, there is a nonzero submodule $N$ with $N \cap S_k = 0$. The module $N$ contains no infinite direct sum, since $M$ does not, so part 1 gives a uniform submodule $U_{k+1}$ of $N$. Then $U_{k+1} \cap S_k = 0$, and $S_{k+1} = S_k \oplus U_{k+1}$ is direct. If we never stopped, the chosen $U_k$ would form an infinite direct sum in $M$. So the process stops. It makes a choice of $N$ and of $U_{k+1}$ at each step.

3. First the trade. Let $(X_1, \ldots, X_m)$ be an independent family of nonzero submodules, and let $W = X_2 + \cdots + X_m$. We claim that $W \cap U_i = 0$ for some $i$. Suppose not. Then $W \cap U_i$ is a nonzero submodule of the uniform module $U_i$, so $W \cap U_i \subseteq_e U_i$ for each $i$. By @prop:gold-essential-rules[4],
$$ (W \cap U_1) \oplus \cdots \oplus (W \cap U_n) \subseteq_e U_1 \oplus \cdots \oplus U_n , $$
and by @prop:gold-essential-rules[1] the left side is essential in $M$. It lies in $W$, so $W \subseteq_e M$ by the same part 1. But $W \cap X_1 = 0$ and $X_1 \neq 0$, a contradiction. So there is $i$ with $U_i \cap W = 0$, and then $(U_i, X_2, \ldots, X_m)$ is again an independent family of nonzero submodules.

Now start with $(V_1, \ldots, V_m)$. Suppose that after $k - 1$ trades the family
$$ (U_{i_1}, \ldots, U_{i_{k-1}}, V_k, \ldots, V_m) $$
is independent. Apply the trade to it with $V_k$ in the role of $X_1$. It gives an index $i_k$ such that $U_{i_k}$ meets the sum of the other members in $0$. The sum of the other members contains each $U_{i_j}$ with $j < k$, and $U_{i_j} \neq 0$. So $U_{i_k} \neq U_{i_j}$, and $i_k$ differs from $i_1, \ldots, i_{k-1}$. Replace $V_k$ by $U_{i_k}$. After $m$ trades we have $m$ distinct indices $i_1, \ldots, i_m$ in $\{1, \ldots, n\}$, so $m \leq n$.

For the last claim, let $U_1 \oplus \cdots \oplus U_n$ and $U'_1 \oplus \cdots \oplus U'_{n'}$ be two essential direct sums of uniform submodules. Part 3 with $V_j = U'_j$ gives $n' \leq n$, and with the roles exchanged it gives $n \leq n'$.
:::

::: figure fig:gold-uniform {fig=a18-gold-uniform width=0.9}
The trades in part 3 of @thm:gold-uniform-dimension, for $n = 3$ and $m = 2$. The sum $W = V_2$ misses $U_3$, so $V_1$ is traded for $U_3$. Then $U_3$ misses $U_1$, so $V_2$ is traded for $U_1$. The indices of the $U_i$ that come in are distinct.
:::

If $M$ contains no infinite direct sum of nonzero submodules, the **uniform dimension** of $M$ is the number $n$ of @thm:gold-uniform-dimension, written $\operatorname{u.dim} M$. Otherwise we put $\operatorname{u.dim} M = \infty$. So $\operatorname{u.dim} M = 0$ exactly when $M = 0$, and $\operatorname{u.dim} M = 1$ exactly when $M$ is uniform. Part 3 says that $\operatorname{u.dim} M$ bounds the number of terms of every direct sum of nonzero submodules of $M$.

The proof never uses a chain condition on submodules. It uses only that direct sums of nonzero submodules cannot be infinite. Parts 1 and 2 make infinitely many choices, each after the one before; part 3 makes none.

## Examples

::: example ex:gold-udim-examples (Some uniform dimensions)

1. A vector space of dimension $d$ has $\operatorname{u.dim} = d$: a submodule is a subspace, a uniform subspace is a line, and a basis gives an essential direct sum of $d$ lines.
2. For $n \geq 2$ write $n = p_1^{k_1} \cdots p_s^{k_s}$ with distinct primes. By the Chinese remainder theorem $\mathbb{Z}/n \cong \mathbb{Z}/p_1^{k_1} \oplus \cdots \oplus \mathbb{Z}/p_s^{k_s}$, and each summand is uniform. So $\operatorname{u.dim} \mathbb{Z}/n = s$, the number of distinct prime factors of $n$. For example $\operatorname{u.dim} \mathbb{Z}/60 = 3$.
3. $\operatorname{u.dim} M_2(\mathbb{Z}) = 2$, by @ex:gold-columns.
4. The Weyl algebra $A_1(k)$ over a field $k$ is a Noetherian domain (@thm:weya-simple, @thm:weya-noetherian), and it is a left Ore domain by @prop:oreq-noetherian-domain. So with $R = A_1(k)$ we have $Ra \cap Rb \neq 0$ for nonzero $a, b \in R$. Every nonzero left ideal contains some $Ra \neq 0$, so $A_1(k)$ is uniform, and $\operatorname{u.dim} A_1(k) = 1$.
5. In the free algebra $R = k\langle a, b \rangle$ we have $Ra \cap Rb = 0$ (@eq:oreq-free-no-multiple). So its uniform dimension is at least $2$; @exr:gold-free-algebra shows that it is $\infty$.
6. In the triangular ring $T$ of @ex:prsr-triangular, with $(x, y, z)(a, b, c) = (xa, xb + yc, zc)$, the left ideal $L_1 = \{(a, 0, 0)\}$ is a copy of $\mathbb{Z}$ and is uniform. The left ideal $L_2 = \{(0, b, c)\}$ contains $N = \{(0, b, 0)\}$. If $(0, b, c) \neq 0$ lies in a left ideal $K \subseteq L_2$, then $K$ contains $(0, b, 0)$ if $c = 0$, and $(0, 1, 0)(0, b, c) = (0, c, 0)$ if $c \neq 0$. So $N \subseteq_e L_2$. The left ideals inside $N$ are its subgroups, since $(x, y, z)(0, b, 0) = (0, xb, 0)$, so $N$ is uniform and so is $L_2$. Thus $\operatorname{u.dim} T = 2$, with $T = L_1 \oplus L_2$.
:::

## Two rules

::: proposition prop:gold-dimension-rules (Rules for uniform dimension) {lean="none: Mathlib has no uniform dimension"}
Let $M$ be a module with $\operatorname{u.dim} M = n < \infty$.

1. Every submodule $N$ of $M$ has $\operatorname{u.dim} N \leq n$, and $N \subseteq_e M$ exactly when $\operatorname{u.dim} N = n$.
2. If $f \colon M \to M$ is an injective homomorphism, then $f(M) \subseteq_e M$.
:::

::: proof
1. A direct sum of submodules of $N$ is a direct sum in $M$, so $N$ contains no infinite direct sum. Let $U_1 \oplus \cdots \oplus U_k \subseteq_e N$ with uniform $U_i$, by @thm:gold-uniform-dimension[2]. These are $k$ nonzero submodules of $M$ with a direct sum, so $k \leq n$ by @thm:gold-uniform-dimension[3]. If $N \subseteq_e M$, then $U_1 \oplus \cdots \oplus U_k \subseteq_e M$ by @prop:gold-essential-rules[1], and the last claim of @thm:gold-uniform-dimension gives $k = n$. If $N$ is not essential, there is a nonzero $X$ with $X \cap N = 0$. It has a uniform submodule $U$, and $U_1 \oplus \cdots \oplus U_k \oplus U$ is a direct sum of $k + 1$ nonzero submodules of $M$. So $k + 1 \leq n$, and $k < n$.
2. The map $f$ is an isomorphism from $M$ onto $f(M)$. It carries an essential direct sum of $n$ uniform submodules of $M$ to one of $f(M)$, since an isomorphism keeps submodules, intersections and sums. So $\operatorname{u.dim} f(M) = n$, and $f(M) \subseteq_e M$ by part 1.
:::

Both parts need $\operatorname{u.dim} M < \infty$. Let $M = \bigoplus_{k \geq 0} \mathbb{Z} e_k$, and let $f(e_k) = e_{k+1}$. Then $f$ is injective, and its image $\bigoplus_{k \geq 1} \mathbb{Z} e_k$ meets $\mathbb{Z} e_0$ in $0$. So the image is not essential, although it contains an infinite direct sum, as $M$ does.

::: check chk:gold-uniform-dimension

1. Find $\operatorname{u.dim}$ of $\mathbb{Z}/12 \oplus \mathbb{Z}$ as a $\mathbb{Z}$-module.
2. Give a submodule of $\mathbb{Z}^2$ with uniform dimension $2$ that is not $\mathbb{Z}^2$. Why is it essential?
3. Is $\mathbb{Q}$ uniform as a $\mathbb{Z}$-module? Is $\mathbb{Q}^2$?
:::
