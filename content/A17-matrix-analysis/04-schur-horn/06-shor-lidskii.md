---
title: Lidskii's theorem
---

Let $A$ and $B$ be Hermitian. How far apart are the lists $\lambda(A)$ and $\lambda(B)$, if we know the eigenvalues of $A - B$? Weyl's inequalities give one bound for each index: $\lambda_n(A - B) \le \lambda_i(A) - \lambda_i(B) \le \lambda_1(A - B)$ by @thm:wmin-weyl. Take $A = \operatorname{diag}(1, 0, 0, 0)$ and $B = \operatorname{diag}(0, 0, 0, -1)$, so that $\lambda(A - B) = (1, 1, 0, 0)$. Then $\lambda(A) - \lambda(B) = (1, 0, 0, 1)$. The sum of its two largest entries is $2$, and so is $\lambda_1(A - B) + \lambda_2(A - B)$. Lidskii's theorem says that such sums can never be larger.

::: theorem thm:shor-lidskii (Lidskii) {lean="none: Mathlib has no majorization"}
Let $A, B \in H_n$. Then
$$ \lambda(A) - \lambda(B) \prec \lambda(A - B) . $$
Thus for each $k$ and all indices $1 \le i_1 < \dots < i_k \le n$
$$ \sum_{j = 1}^k \big(\lambda_{i_j}(A) - \lambda_{i_j}(B)\big) \le \sum_{j = 1}^k \lambda_j(A - B) , $$ {#eq:shor-lidskii}
with equality for $k = n$.
:::

We call the theorem **Lidskii's theorem**. The list $\lambda(A) - \lambda(B)$ need not be decreasing, and the order $\prec$ sorts it first. So the two forms of the theorem say the same thing. The sum of the $k$ largest entries of $\lambda(A) - \lambda(B)$ is a sum over some $k$ indices.

## The proof of Li and Mathias

The plan is this. A shift by a multiple of $I$ changes both sides of @eq:shor-lidskii by the same amount, so we can assume $\lambda_k(A - B) = 0$. Then the positive part $C_+$ of $C = A - B$ has the trace $\sum_{j \le k} \lambda_j(C)$. Both $A$ and $B$ lie below $B + C_+$ in the Loewner order, and the monotone eigenvalues of @prop:wmin-monotone finish the proof.

::: proof
Put $C = A - B$, and let $f_k(X) = \lambda_1(X) + \dots + \lambda_k(X)$. For $k = n$ the left side of @eq:shor-lidskii is $\operatorname{tr} A - \operatorname{tr} B = \operatorname{tr} C$, which is the right side. Now let $1 \le k \le n - 1$, and fix indices $i_1 < \dots < i_k$. Write $J = \{i_1, \dots, i_k\}$.

First we shift. Put $c = \lambda_k(C)$ and $A' = A - cI$. Then $\lambda_i(A') = \lambda_i(A) - c$, and $A' - B = C - cI$ has the eigenvalues $\lambda_i(C) - c$. So both sides of @eq:shor-lidskii decrease by $kc$ when $A$ becomes $A'$. Thus it is enough to prove @eq:shor-lidskii for $A'$, and we can assume $\lambda_k(C) = 0$.

Next we take the positive part. Let $u_1, \dots, u_n$ be an orthonormal eigenbasis of $C$ with $Cu_i = \lambda_i(C)u_i$. Put
$$ C_+ = \sum_{i : \lambda_i(C) > 0} \lambda_i(C)u_iu_i^* , \qquad C_+ - C = \sum_{i : \lambda_i(C) < 0} \big(-\lambda_i(C)\big)u_iu_i^* . $$
Both matrices are sums of positive semidefinite matrices, so $C_+ \succeq 0$ and $C_+ \succeq C$. If $\lambda_i(C) > 0$, then $i < k$, since $\lambda_i(C) \le \lambda_k(C) = 0$ for $i \ge k$. The terms with $i \le k$ and $\lambda_i(C) \le 0$ have $\lambda_i(C) = 0$. So
$$ \operatorname{tr} C_+ = \sum_{i : \lambda_i(C) > 0} \lambda_i(C) = \sum_{i = 1}^k \lambda_i(C) = f_k(C) . $$

Now compare. Put $D = B + C_+$. Then $D - A = C_+ - C \succeq 0$ and $D - B = C_+ \succeq 0$. By @prop:wmin-monotone, $\lambda_i(A) \le \lambda_i(D)$ and $\lambda_i(B) \le \lambda_i(D)$ for each $i$. So
$$ \begin{aligned} \sum_{i \in J} \big(\lambda_i(A) - \lambda_i(B)\big) &\le \sum_{i \in J} \big(\lambda_i(D) - \lambda_i(B)\big) \le \sum_{i = 1}^n \big(\lambda_i(D) - \lambda_i(B)\big) \\ &= \operatorname{tr} D - \operatorname{tr} B = \operatorname{tr} C_+ = f_k(C) . \end{aligned} $$
The second step adds the terms with $i \notin J$, which are $\ge 0$. This is @eq:shor-lidskii.

Finally, the sum of the $k$ largest entries of $\lambda(A) - \lambda(B)$ is the left side of @eq:shor-lidskii for some $J$. Also $f_k(C)$ is the sum of the $k$ largest entries of $\lambda(C)$. With the equality for $k = n$ this is $\lambda(A) - \lambda(B) \prec \lambda(C)$.
:::

## A second proof from Wielandt's principle

::: proof
Again put $C = A - B$, so $A = B + C$, and fix $i_1 < \dots < i_k$. By @thm:wmin-wielandt for $A$ there is a chain $S_1 \subset \dots \subset S_k$ with $\dim S_j = i_j$ whose minimum in @eq:wmin-wielandt is $\sum_j \lambda_{i_j}(A)$. For $B$ the same chain gives a minimum that is at most $\sum_j \lambda_{i_j}(B)$, since $\sum_j \lambda_{i_j}(B)$ is the maximum over all chains. Choose orthonormal $x_j \in S_j$ at which $\sum_j x_j^*Bx_j$ is this minimum. Then
$$ \sum_{j = 1}^k \lambda_{i_j}(A) \le \sum_{j = 1}^k x_j^*Ax_j = \sum_{j = 1}^k x_j^*Bx_j + \sum_{j = 1}^k x_j^*Cx_j \le \sum_{j = 1}^k \lambda_{i_j}(B) + f_k(C) . $$
The first step holds since the list $x_1, \dots, x_k$ is one of the lists in the minimum for $A$. The last step uses @thm:wmin-ky-fan with $U = (x_1, \dots, x_k)$, for which $\operatorname{tr}(U^*CU) = \sum_j x_j^*Cx_j$. This is @eq:shor-lidskii for $k < n$, and the case $k = n$ is the trace as before.
:::

## Bounds for the eigenvalues of a sum

Lidskii's theorem for the pair $A + B$ and $A$ gives the form
$$ \lambda(A + B) - \lambda(A) \prec \lambda(B) . $$ {#eq:shor-lidskii-sum}
So the eigenvalues of $A$ move by a list that is majorized by $\lambda(B)$ when we add $B$. Recall that $\lambda^\uparrow(B)$ is the list of the eigenvalues of $B$ in increasing order.

::: corollary cor:shor-lidskii-bounds (Lidskii's bounds) {lean="none: Mathlib has no majorization"}
For $A, B \in H_n$
$$ \lambda^\downarrow(A) + \lambda^\uparrow(B) \prec \lambda(A + B) \prec \lambda^\downarrow(A) + \lambda^\downarrow(B) . $$
:::

::: proof
For the right side, let $1 \le k \le n$. Part 1 of @cor:wmin-fan-sum gives $f_k(A + B) \le f_k(A) + f_k(B)$. The list $\lambda^\downarrow(A) + \lambda^\downarrow(B)$ is decreasing, so $f_k(A) + f_k(B)$ is the sum of its $k$ largest entries. For $k = n$ both sides are $\operatorname{tr}(A + B)$.

For the left side, apply the theorem to $A$ and $-B$. The eigenvalues of $-B$ in decreasing order are $-\lambda_n(B) \ge \dots \ge -\lambda_1(B)$, so $\lambda(-B) = -\lambda^\uparrow(B)$. The theorem gives $\lambda(A) + \lambda^\uparrow(B) = \lambda(A) - \lambda(-B) \prec \lambda(A + B)$.
:::

For $n = 2$ the corollary says that $\lambda_1(A + B)$ lies between $\max(\alpha_1 + \beta_2, \alpha_2 + \beta_1)$ and $\alpha_1 + \beta_1$, where $\alpha = \lambda(A)$ and $\beta = \lambda(B)$. @sec:shor-missing shows that each such value occurs.

## An example

Change one diagonal entry of
$$ A = \begin{pmatrix} 2 & 1 & 0 \\ 1 & 2 & 1 \\ 0 & 1 & 2 \end{pmatrix} , $$
and put $A' = A + E$ with $E = e_1e_1^T$. The eigenvalues of $A$ are $2 + \sqrt 2$, $2$ and $2 - \sqrt 2$. The eigenvalues of $A'$ are the roots of $t^3 - 7t^2 + 14t - 7$. To eight digits,
$$ \lambda(A) = (3.41421356, 2, 0.58578644) , \qquad \lambda(A') = (3.80193774, 2.44504187, 0.75302040) . $$
The changes are $(0.38772417, 0.44504187, 0.16723396)$, and their sum is $1$. By @eq:shor-lidskii-sum the changes form a list majorized by $\lambda(E) = (1, 0, 0)$. For a list $x$ with three entries this means $x_i \le 1$ for each $i$, $x_i + x_j \le 1$ for $i \ne j$, and $x_1 + x_2 + x_3 = 1$. The last two conditions give $x_l \ge 0$ for each $l$. So Lidskii's theorem says: all eigenvalues move up, and the moves add up to $1$. @fig:shor-lidskii follows the eigenvalues of $A + sE$ for $0 \le s \le 1$. The middle eigenvalue moves the most, so the moves need not follow the order of the eigenvalues.

::: figure fig:shor-lidskii {fig=a17-shor-lidskii width=0.95}
The three eigenvalues of $A + sE$ for $0 \le s \le 1$, with $A$ and $E = e_1e_1^T$ as in the example. All three curves rise, and at each $s$ their total rise is $s$, as Lidskii's theorem requires. The dashed lines start at $\lambda_i(A)$ with slope $1$. They are the upper bounds $\lambda_i(A) + s$ of Weyl's inequalities.
:::

For $n = 3$ the condition $x \prec y$ says only that $y_3 \le x_i \le y_1$ for each $i$ and that the sums agree, as in @sec:shor-opening. So for $n = 3$ the theorem gives no more than Weyl's inequalities $\lambda_n(E) \le \lambda_i(A + E) - \lambda_i(A) \le \lambda_1(E)$ and the trace. For $n \ge 4$ it gives more. Let $\lambda(E) = (1, 0, 0, -1)$. Weyl's inequalities and the trace allow the changes $(1, 1, -1, -1)$, since each entry lies in $[-1, 1]$ and the sum is $0$. Lidskii's theorem forbids them, since $1 + 1 > \lambda_1(E) + \lambda_2(E) = 1$.

::: check chk:shor-lidskii
1. Check @eq:shor-lidskii for $A = \operatorname{diag}(3, 1)$ and $B = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ and each $k$.
2. In the proof of Li and Mathias, find $c$, $C_+$ and $D$ for $A = \operatorname{diag}(2, 0)$, $B = 0$ and $k = 1$.
3. Use the corollary to find the interval of the possible values of $\lambda_1(A + B)$ when $\lambda(A) = (4, 0)$ and $\lambda(B) = (3, 1)$.
:::
