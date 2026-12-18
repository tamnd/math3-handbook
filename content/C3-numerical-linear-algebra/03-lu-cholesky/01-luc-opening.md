---
title: A matrix that grows
---

C1 met the matrix $W_n$ with 1 on the diagonal and in the last column, $-1$ below the diagonal and 0 elsewhere. For $n = 4$,
$$ W_4 = \begin{pmatrix} 1 & 0 & 0 & 1 \\ -1 & 1 & 0 & 1 \\ -1 & -1 & 1 & 1 \\ -1 & -1 & -1 & 1 \end{pmatrix} . $$
We call it Wilkinson's matrix, after the author who used it to show that the bound $2^{n - 1}$ of @prop:dls-growth-bound is sharp [@wilkinson1961]. Here we look at it again, for two reasons. The matrix is well conditioned, so its failure is the fault of the algorithm and not of the problem. And the failure can be seen digit by digit.

## The factors

::: theorem thm:luc-wilkinson-matrix (Wilkinson's matrix)
Elimination with partial pivoting on $W_n$ makes no row exchanges. It gives $W_n = LU$, where $L$ has 1 on the diagonal and $-1$ below it, and $U$ is the identity matrix except in its last column, which is $(1, 2, 4, \dots, 2^{n - 1})^{\mathsf T}$. So the growth factor is $\rho_n = 2^{n - 1}$. The inverse $V = W_n^{-1}$ has the entries
$$ v_{ii} = \tfrac{1}{2} , \quad v_{ij} = -2^{i - j - 1} \ (i < j < n) , \quad v_{in} = -2^{i - n} \ (i < n) , \quad v_{nj} = 2^{-j} \ (j < n) , \quad v_{nn} = 2^{1 - n} , $$
and 0 in the other places. Hence $\lVert W_n \rVert_\infty = n$, $\lVert W_n^{-1} \rVert_\infty = 1$ and $\kappa_\infty(W_n) = n$.
:::

::: proof
Suppose that after $k - 1$ steps the active block, rows and columns $k$ to $n$, has 1 on the diagonal, $-1$ below it, and 0 above it except in the last column. Suppose also that every row of its last column holds $2^{k - 1}$. This holds for $k = 1$. All the candidates for the pivot in column $k$ are $\pm 1$, and partial pivoting takes the first one, the diagonal entry. The multipliers are $-1$, so step $k$ adds row $k$ to each row below it. Row $k$ has 1 in column $k$, 0 between, and $2^{k - 1}$ in the last column. So the entries below the diagonal in column $k$ become 0, the rest of the block keeps its pattern, and the last column below row $k$ becomes $2^{k - 1} + 2^{k - 1} = 2^{k}$. This proves the hypothesis for $k + 1$, and it gives $L$ and $U$. The largest entry of all the matrices is $u_{nn} = 2^{n - 1}$, and the largest entry of $W_n$ is 1.

For the inverse, use $V = U^{-1} L^{-1}$. Solving $L z = e_j$ gives $z_j = 1$ and $z_i = z_j + \dots + z_{i - 1}$ for $i > j$, so $z_{j + m} = 2^{m - 1}$: the inverse of $L$ has 1 on the diagonal and $2^{i - j - 1}$ below it. Solving $U x = y$ gives $x_n = 2^{1 - n} y_n$ and $x_i = y_i - 2^{i - 1} x_n$, so $U^{-1}$ is the identity except in its last column, which has $-2^{i - n}$ in row $i < n$ and $2^{1 - n}$ in row $n$. Hence row $i < n$ of $V$ is row $i$ of $L^{-1}$ minus $2^{i - n}$ times row $n$ of $L^{-1}$. In column $j < i$ this is $2^{i - j - 1} - 2^{i - n} \cdot 2^{n - j - 1} = 0$, in column $i$ it is $1 - \frac{1}{2}$, in a column $i < j < n$ it is $-2^{i - n} \cdot 2^{n - j - 1}$, and in column $n$ it is $-2^{i - n}$. Row $n$ of $V$ is $2^{1 - n}$ times row $n$ of $L^{-1}$, which gives $v_{nj} = 2^{1 - n} \cdot 2^{n - j - 1} = 2^{-j}$ and $v_{nn} = 2^{1 - n}$.

The norms follow from the row sums. Row $i < n$ of $W_n$ has $i + 1$ entries of size 1, and the last row has $n$, so $\lVert W_n \rVert_\infty = n$. Row $i < n$ of $V$ has the sum of sizes $\frac{1}{2} + (2^{-2} + \dots + 2^{i - n}) + 2^{i - n} = \frac{1}{2} + (\frac{1}{2} - 2^{i - n}) + 2^{i - n} = 1$, and the last row has $(\frac{1}{2} + \dots + 2^{1 - n}) + 2^{1 - n} = 1$.
:::

The theorem holds the whole story of the chapter in one matrix. The problem $W_n x = b$ is well conditioned for every $n$: a relative change $\varepsilon$ in the data changes the solution by at most about $n \varepsilon$. Yet partial pivoting builds the number $2^{n - 1}$ in $U$. By @thm:dls-wilkinson the computed solution solves $(W_n + \Delta A) \hat{x} = b$ with $\lvert \Delta A \rvert \le \gamma_{3n} \lvert L \rvert \lvert U \rvert$, and the last column of $\lvert L \rvert \lvert U \rvert$ has the entries $2^{i} - 1$, up to $2^{n} - 1$. For $n = 60$ that bound is about $2^{60} \cdot 180 u \approx 2 \cdot 10^{4}$, against entries of size 1. It promises nothing.

## Six wrong entries

The bound is a worst case, but here it is met. Take $n = 60$ and the solution $x = (1, \dots, 1)^{\mathsf T}$, so that $b = W_{60} x$ has the entries $b_i = 3 - i$ for $i < 60$ and $b_{60} = -58$. All of them are small integers. The test `TestWilkinsonSolve` of the package `lu` factors $W_{60}$ with partial pivoting in double precision and solves.

Forward substitution with $L$ adds the earlier entries, $y_i = b_i + y_1 + \dots + y_{i - 1}$. In exact arithmetic $y = Ux$, so $y_i = 1 + 2^{i - 1}$ for $i < n$ and $y_n = 2^{n - 1}$. In double precision the integer $1 + 2^{i - 1}$ is a floating point number only for $i - 1 \le 52$. For $i = 54$ the sum $1 + 2^{53}$ lies halfway between $2^{53}$ and $2^{53} + 2$ and rounds to the even neighbour $2^{53}$, and for larger $i$ the 1 is lost entirely. Back substitution then computes $\hat{x}_{60} = 1$ and
$$ \hat{x}_i = \operatorname{fl}\bigl(\hat{y}_i - 2^{i - 1} \hat{x}_{60}\bigr) = 2^{i - 1} - 2^{i - 1} = 0 \qquad (54 \le i \le 59) . $$
@fig:luc-wilkinson-solve shows the computed solution. The first 53 entries are exactly 1, the six entries $\hat{x}_{54}, \dots, \hat{x}_{59}$ are 0, and the last entry is 1 again.

::: figure fig:luc-wilkinson-solve {fig=c3-luc-wilkinson-solve width=0.95}
The computed solution $\hat{x}$ of $W_n x = b$ with $x = (1, \dots, 1)$ by partial pivoting in double precision, entry by entry. For $n = 50$ (grey circles) every entry is 1. For $n = 60$ (accent dots) the entries 54 to 59 are 0. Complete pivoting gives 1 in every entry for both orders.
:::

The same test factors $W_{60}$ with complete pivoting and gets every entry right to the last bit. Complete pivoting takes the last column into the search, and @fig:luc-growth-wilkinson shows that its growth on $W_n$ is 2 for every $n$.

## Why the practice ignores the example

The example is not a trick of the right side. For the solution with the entries $x_i = \sin i$, the relative error of the computed solution in the $\infty$-norm is $10^{-11}$ for $n = 20$, $1.1 \cdot 10^{-5}$ for $n = 40$, $5.2 \cdot 10^{-3}$ for $n = 50$ and 1 for $n = 60$. It grows roughly like $2^n u$, as the growth factor predicts. So why does every library still use partial pivoting? There are two answers. Matrices with large growth are rare: C1 measured the growth of random matrices in @fig:dls-growth and found it far below $2^{n - 1}$, and @sec:luc-pivoting compares the three strategies on random matrices. And the cost of complete pivoting is a search over the whole remaining block at every step, about $n^{3}/3$ comparisons, which is half the cost of the arithmetic. The sections that follow show how the loops are organized, and why a search of the whole block fits that organization badly.

::: check chk:luc-opening
1. Write down $L$ and $U$ for $W_3$, and check that $LU = W_3$.
2. Which of the integers $2^{52} + 1$, $2^{53} + 1$ and $2^{53} + 2$ are numbers of double precision?
3. Compute $W_4^{-1}$ from the formula of @thm:luc-wilkinson-matrix, and check that the sums of sizes of its rows are 1.
:::
