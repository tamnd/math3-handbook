---
title: Sharing twelve units
---

We work with real lists $x = (x_1, \dots, x_n)$ in $\mathbb{R}^n$, and we fix the notation first. The list $x^\downarrow$ has the entries of $x$, with multiplicity, in decreasing order, so $x^\downarrow_1 \ge x^\downarrow_2 \ge \dots \ge x^\downarrow_n$. The list $x^\uparrow$ has them in increasing order. In this chapter the words increasing and decreasing allow equal values: a function $\varphi$ is increasing when $s \le t$ gives $\varphi(s) \le \varphi(t)$. For $0 \le k \le n$ the sum of the $k$ largest entries is
$$ S_k(x) = x^\downarrow_1 + \dots + x^\downarrow_k , $$ {#eq:majz-partial-sum}
with $S_0(x) = 0$. So $S_n(x)$ is the sum of all entries, and $S_k(x)$ does not change when we put the entries of $x$ in another order.

## The example

Let $y = (7, 3, 2, 0)$ and $x = (4, 4, 2, 2)$. Then $S_k(y)$ is $7, 10, 12, 12$ and $S_k(x)$ is $4, 8, 10, 12$ for $k = 1, 2, 3, 4$. Each partial sum of $x$ is at most the partial sum of $y$, and the totals are equal. This is the picture of @fig:majz-opening.

A transfer takes an amount $\delta$ from an entry $y_j$ and adds it to an entry $y_k$ with $y_k \le y_j$, where $0 \le \delta \le y_j - y_k$. After the transfer both new entries lie between $y_k$ and $y_j$. Two transfers take $y$ to $x$. First, person 1 gives $1$ unit to person 2, and $y$ becomes $(6, 4, 2, 0)$. Then person 1 gives $2$ units to person 4, and the list becomes $(4, 4, 2, 2)$. @fig:majz-transfer shows the two steps.

::: figure fig:majz-transfer {fig=a17-majz-transfer width=0.95}
Two transfers from $y = (7, 3, 2, 0)$ to $x = (4, 4, 2, 2)$. Each panel shows the four entries as bars. The first transfer moves $1$ unit from bar 1 to bar 2, and the second moves $2$ units from bar 1 to bar 4. The moved amounts are shaded.
:::

Each transfer is a matrix. Let $P_{jk}$ be the permutation matrix that exchanges the entries $j$ and $k$ of a list. The first transfer replaces the pair $(7, 3)$ by $\tfrac34 (7, 3) + \tfrac14 (3, 7) = (6, 4)$, so it is the matrix $T_1 = \tfrac34 I + \tfrac14 P_{12}$. The second replaces the pair $(6, 0)$ in the places 1 and 4 by $\tfrac23 (6, 0) + \tfrac13 (0, 6) = (4, 2)$, so it is $T_2 = \tfrac23 I + \tfrac13 P_{14}$. The product is
$$ D = T_2T_1 = \begin{pmatrix} 1/2 & 1/6 & 0 & 1/3 \\ 1/4 & 3/4 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 1/4 & 1/12 & 0 & 2/3 \end{pmatrix}, \qquad x = Dy . $$ {#eq:majz-opening-d}

All entries of $D$ are $\ge 0$, and each row and each column has the sum $1$. Such a matrix is called doubly stochastic. A row of $D$ gives one entry of $x$ as an average of the entries of $y$ with these weights: $x_1 = \tfrac12 \cdot 7 + \tfrac16 \cdot 3 + \tfrac13 \cdot 0 = 4$. If we multiply out the product, we also get
$$ D = \tfrac12 I + \tfrac16 P_{12} + \tfrac14 P_{14} + \tfrac1{12} P_{14}P_{12} , $$
an average of four [[permutation-matrix|permutation matrices]] with the weights $\tfrac12, \tfrac16, \tfrac14, \tfrac1{12}$, whose sum is $1$.

## Three questions

Does each pair of lists with the picture of @fig:majz-opening come from transfers? Is each doubly stochastic matrix an average of permutation matrices? Sections 3.3 and 3.4 show that the answer to both is yes. And which functions of a list grow under the inverse of a transfer? Section 3.6 answers this.

The same order occurs for eigenvalues. For Hermitian matrices $A$ and $B$, Chapter 2 showed that the eigenvalues of $A + B$ have partial sums at most those of $\lambda(A) + \lambda(B)$, with the same total (@cor:wmin-fan-sum). Chapters 4 and 5 turn such facts into inequalities for eigenvalues, singular values and norms, with the tools of this chapter.

::: check chk:majz-opening
1. Find $S_k(z)$ for $z = (5, 5, 1, 1)$ and $k = 1, 2, 3, 4$. Compare them with the partial sums of $x$ and of $y$.
2. In $x = (4, 4, 2, 2)$, a transfer from person 2 to person 3 gives $(4, 3, 3, 2)$. Find the number $t$ with $T = tI + (1 - t)P_{23}$ for this transfer.
3. Use the second row of @eq:majz-opening-d to compute $x_2$ from $y$.
:::
