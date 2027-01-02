---
title: Weyl's inequalities
---

The bound of @cor:man-weyl uses only the extreme eigenvalues of $B$. H. Weyl's inequalities of 1912 [@weyl1912] use each eigenvalue of $B$: an index $i$ for $A$ and an index $j$ for $B$ give a bound for the index $i + j - 1$ of the sum.

::: theorem thm:wmin-weyl (Weyl's inequalities) {lean="none: Mathlib has no theorem of Courant and Fischer for all eigenvalues, and so none of these inequalities"}
Let $A, B \in H_n$ and $C = A + B$.

1. If $i + j - 1 \le n$, then $\lambda_{i + j - 1}(C) \le \lambda_i(A) + \lambda_j(B)$.
2. If $i + j \ge n + 1$, then $\lambda_{i + j - n}(C) \ge \lambda_i(A) + \lambda_j(B)$.
3. Equality holds in part 1 if and only if there is a unit vector $x$ with
$$ Ax = \lambda_i(A)x, \qquad Bx = \lambda_j(B)x, \qquad Cx = \lambda_{i + j - 1}(C)x . $$ {#eq:wmin-weyl-equality}
:::

::: proof
Let $u_1, \dots, u_n$, $v_1, \dots, v_n$ and $w_1, \dots, w_n$ be eigenbases of $A$, $B$ and $C$, and put $k = i + j - 1$. Consider the three subspaces
$$ S_A = \operatorname{span}(u_i, \dots, u_n), \qquad S_B = \operatorname{span}(v_j, \dots, v_n), \qquad S_C = \operatorname{span}(w_1, \dots, w_k) . $$
Their dimensions are $n - i + 1$, $n - j + 1$ and $i + j - 1$, with the sum $2n + 1$. By @lem:wmin-meet with $r = 3$, the intersection has dimension at least $1$, so it has a unit vector $x$. By @lem:wmin-rayleigh,
$$ \lambda_k(C) \le x^*Cx = x^*Ax + x^*Bx \le \lambda_i(A) + \lambda_j(B) . $$ {#eq:wmin-weyl-chain}
This proves part 1.

For part 2, apply part 1 to $-A$ and $-B$. The eigenvalues of $-A$ in decreasing order are $\lambda_p(-A) = -\lambda_{n - p + 1}(A)$. Put $i' = n - i + 1$ and $j' = n - j + 1$. Then $i' + j' - 1 = 2n + 1 - i - j \le n$, because $i + j \ge n + 1$. Part 1 gives
$$ -\lambda_{n - (i' + j' - 1) + 1}(C) \le -\lambda_i(A) - \lambda_j(B), $$
and $n - (i' + j' - 1) + 1 = i + j - n$.

For part 3, suppose first that equality holds in part 1. Then the two inequalities of @eq:wmin-weyl-chain are equalities for the vector $x$ found above. Since $x^*Ax \le \lambda_i(A)$ and $x^*Bx \le \lambda_j(B)$, equality in the sum gives $x^*Ax = \lambda_i(A)$ and $x^*Bx = \lambda_j(B)$. Now $x \in S_A$, so @lem:wmin-rayleigh gives $Ax = \lambda_i(A)x$. In the same way $Bx = \lambda_j(B)x$, and $x \in S_C$ with $x^*Cx = \lambda_k(C)$ gives $Cx = \lambda_k(C)x$. Conversely, if a unit vector satisfies @eq:wmin-weyl-equality, then $\lambda_k(C)x = Cx = Ax + Bx = (\lambda_i(A) + \lambda_j(B))x$, and $x \ne 0$.
:::

For $j = 1$ and $i = k$, part 1 is the upper bound of @cor:man-weyl. For $j = n$ and $i = k$, part 2 is the lower bound.

Each pair $(i, j)$ with $i + j - 1 \le n$ gives one upper bound, and each pair with $i + j \ge n + 1$ gives one lower bound. @fig:wmin-weyl shows the pairs for $n = 4$. On one diagonal $i + j = \text{const}$, the upper bounds are for the same eigenvalue of $C$, and the best one is the least. The lower bounds on it are for one eigenvalue too, and the best one is the greatest.

::: figure fig:wmin-weyl {fig=a17-wmin-weyl width=0.9}
The pairs $(i, j)$ of Weyl's inequalities for $n = 4$. A filled dot at $(i, j)$ gives the upper bound $\lambda_{i + j - 1}(C) \le \lambda_i(A) + \lambda_j(B)$, and its number is $i + j - 1$. A ring gives the lower bound $\lambda_{i + j - 4}(C) \ge \lambda_i(A) + \lambda_j(B)$, and its number is $i + j - 4$. The dots on the diagonal $i + j = 5$ give both bounds, for $\lambda_4(C)$ and for $\lambda_1(C)$.
:::

::: example
Let $\lambda(A) = (4, 2, 0)$ and $\lambda(B) = (3, 1, 0)$. The six pairs with $i + j \le 4$ give upper bounds:
$$ \begin{aligned} \lambda_1(C) &\le 4 + 3 = 7, \\ \lambda_2(C) &\le \min(4 + 1, \ 2 + 3) = 5, \\ \lambda_3(C) &\le \min(4 + 0, \ 2 + 1, \ 0 + 3) = 3 . \end{aligned} $$
The six pairs with $i + j \ge 4$ give lower bounds:
$$ \begin{aligned} \lambda_1(C) &\ge \max(4 + 0, \ 2 + 1, \ 0 + 3) = 4, \\ \lambda_2(C) &\ge \max(2 + 0, \ 0 + 1) = 2, \\ \lambda_3(C) &\ge 0 + 0 = 0 . \end{aligned} $$
So $\lambda_1(C) \in [4, 7]$, $\lambda_2(C) \in [2, 5]$ and $\lambda_3(C) \in [0, 3]$, and the trace gives $\lambda_1(C) + \lambda_2(C) + \lambda_3(C) = 10$. Diagonal matrices reach some of the ends. With $A = \operatorname{diag}(4, 2, 0)$, the choice $B = \operatorname{diag}(3, 1, 0)$ gives $\lambda(C) = (7, 3, 0)$, and $B = \operatorname{diag}(0, 3, 1)$ gives $\lambda(C) = (5, 4, 1)$.

@cor:wmin-fan-sum gives $\lambda_1(C) + \lambda_2(C) \le 10$, which is the bound $\lambda_3(C) \ge 0$ again here. Chapter 10 shows that these inequalities belong to a longer list, found by A. Horn, that describes the possible spectra completely.
:::

## The order of positive semidefinite matrices

For $A, B \in H_n$ we write $A \preceq B$ when $B - A$ is positive semidefinite. This relation is the Loewner order. It is a partial order on $H_n$, and Chapter 7 studies it.

::: proposition prop:wmin-monotone (Monotone eigenvalues) {lean="none: Mathlib has the Loewner order on matrices, but not the comparison of all eigenvalues"}
Let $A, B \in H_n$ with $A \preceq B$. Then $\lambda_k(A) \le \lambda_k(B)$ for $k = 1, \dots, n$. If $B - A$ is positive definite, then $\lambda_k(A) < \lambda_k(B)$ for each $k$.
:::

::: proof
Put $E = B - A$. Part 2 of @thm:wmin-weyl with $i = k$ and $j = n$ gives $\lambda_k(B) = \lambda_k(A + E) \ge \lambda_k(A) + \lambda_n(E)$. If $E$ is positive semidefinite, then $\lambda_n(E) \ge 0$. If $E$ is positive definite, then $\lambda_n(E) > 0$.
:::

The converse fails. The matrices $A = \operatorname{diag}(1, 0)$ and $B = \operatorname{diag}(0, 1)$ have the same eigenvalues, so $\lambda_k(A) \le \lambda_k(B)$ for each $k$, but $A \not\preceq B$.

::: check chk:wmin-weyl
1. Let $\lambda(A) = (5, 1)$ and $\lambda(B) = (2, -1)$. Write down all six inequalities of @thm:wmin-weyl for $n = 2$, and the interval for each eigenvalue of $A + B$.
2. Let $A \in H_n$ and let $B$ be positive semidefinite of rank $1$. Show $\lambda_{k + 1}(A + B) \le \lambda_k(A)$ for $k = 1, \dots, n - 1$.
3. Show that $A \preceq B$ gives $\operatorname{tr} A \le \operatorname{tr} B$, and find two matrices with $\operatorname{tr} A < \operatorname{tr} B$ that are not comparable.
:::
