---
title: Lower bounds
---

@thm:dsc-random gives every system of $n$ sets on $n$ points a coloring with discrepancy at most $\sqrt{2 n \ln(2n)}$. To judge this bound we need systems with a large discrepancy. This section gives two kinds: the sets of a Hadamard matrix, and random sets. Both have discrepancy of order $\sqrt{n}$.

## Hadamard matrices

::: definition def:dsc-hadamard (Hadamard matrix)
Let $n \ge 1$. A **Hadamard matrix** of order $n$ is an $n \times n$ matrix $H$ with entries in $\{-1, 1\}$ such that $H^{\mathsf T} H = n I$.
:::

::: lean def:dsc-hadamard
:::

The condition says that two different columns of $H$ agree in exactly half of their entries. The matrix $Q = H/\sqrt{n}$ has $Q^{\mathsf T} Q = I$, so it is an [[orthogonal-matrix|orthogonal matrix]] (@def:orthogonal-matrix). By @prop:orthogonal-matrix, also $H H^{\mathsf T} = n I$, and
$$ \lVert H x \rVert^2 = n \lVert x \rVert^2 \quad \text{for every } x \in \mathbb{R}^n . $$ {#eq:dsc-hadamard-norm}
In the words of A1, the [[symmetric-matrix|symmetric matrix]] $H^{\mathsf T} H = n I$ has the single [[eigenvalue|eigenvalue]] $n$, and its [[rayleigh-quotient|Rayleigh quotient]] (@def:rayleigh-quotient) is $n$ at every $x \ne 0$. If we multiply a row of $H$ by $-1$, the products $H^{\mathsf T} H$ do not change. So from each Hadamard matrix we get one whose first column is all ones.

The Sylvester matrices are $H_1 = (1)$ and, for each order $k$ that is a power of 2,
$$ H_{2k} = \begin{pmatrix} H_k & H_k \\ H_k & -H_k \end{pmatrix} . $$
The product $H_{2k}^{\mathsf T} H_{2k}$ has the blocks $2 H_k^{\mathsf T} H_k = 2k I$ on the diagonal and $H_k^{\mathsf T} H_k - H_k^{\mathsf T} H_k = 0$ off it. So $H_{2k}$ is a Hadamard matrix, and its first column is all ones. For $n \ge 2$ the first two columns of a Hadamard matrix agree in exactly $n/2$ places, so $n$ is even. For $n \ge 3$, a count of the rows on which the first three columns agree shows that 4 divides $n$. The Hadamard conjecture says that a Hadamard matrix exists for each multiple of 4, and it is open.

::: theorem thm:dsc-hadamard-lower (Hadamard sets) {lean="none: a linear algebra argument with the Hadamard matrix; the proof is long"}
Let $H$ be a Hadamard matrix of order $n$ whose first column is all ones, and let $S_i = \{j : H_{ij} = 1\}$ for $i = 1, \dots, n$. Then the system $\mathcal{S} = (S_1, \dots, S_n)$ on $[n]$ has $\operatorname{disc}(\mathcal{S}) \ge \sqrt{n}/2$.
:::

::: proof
For $n = 1$ the system is the one set $\{1\}$, with discrepancy $1 \ge 1/2$. Let $n \ge 2$, so that $n$ is even. Let $A$ be the $n \times n$ matrix of zeros and ones with $A_{ij} = 1$ exactly when $j \in S_i$. Then $A = (H + J)/2$, where $J$ is the matrix of all ones. Let $x \in \{-1, 1\}^n$ be a coloring, let $\mathbf{1}$ be the vector of all ones, and let $s = \sum_j x_j$. Then $(A x)_i = \chi(S_i)$ and $J x = s \mathbf{1}$, so
$$ 2 A x = H x + s \mathbf{1} . $$
The column sums of $H$ form the vector $H^{\mathsf T} \mathbf{1}$. The first column of $H$ is $\mathbf{1}$, so it has the sum $n$, and each other column is orthogonal to it. So $H^{\mathsf T} \mathbf{1} = n e_1$, and $(H x) \cdot \mathbf{1} = x \cdot H^{\mathsf T} \mathbf{1} = n x_1$. With @eq:dsc-hadamard-norm and $\lVert x \rVert^2 = n$,
$$ \lVert 2 A x \rVert^2 = \lVert H x \rVert^2 + 2 s \, (H x) \cdot \mathbf{1} + s^2 n = n^2 + n \bigl( (s + x_1)^2 - 1 \bigr) . $$ {#eq:dsc-hadamard-sum}
The number $s$ is a sum of $n$ odd numbers, and $n$ is even, so $s$ is even and $s + x_1$ is odd. Thus $(s + x_1)^2 \ge 1$ and $\lVert 2 A x \rVert^2 \ge n^2$. The largest of the $n$ squares $(2 (A x)_i)^2$ is at least their mean, which is at least $n$. So some set has $\lvert \chi(S_i) \rvert \ge \sqrt{n}/2$.
:::

The parity step gives $\sqrt{n}/2$. Without it, @eq:dsc-hadamard-sum gives at least $n^2 - n$, and the bound $\sqrt{n - 1}/2$, which is at least $(\sqrt{n} - 1)/2$ (@exr:dsc-hadamard-weak).

::: example ex:dsc-sylvester-16 (The Sylvester matrix of order 16)
For $H_{16}$ the theorem gives $\operatorname{disc}(\mathcal{S}) \ge 2$. A search of all $2^{16}$ colorings finds a coloring with every sum equal to $-2$ or $2$, as @fig:dsc-hadamard shows. So the discrepancy is exactly 2, and the bound is sharp here.
:::

::: figure fig:dsc-hadamard {fig=d4-dsc-hadamard width=1}
The Sylvester matrix $H_{16}$, with a shaded cell where $H_{ij} = 1$. The first set has 16 points and the other 15 have 8. The signs above the columns are the first best coloring in a search of all $2^{16}$ colorings, and the numbers at the right are its set sums. Every sum is $-2$ or $2$.
:::

## Random sets

Most systems of $n$ sets have discrepancy of order $\sqrt{n}$ too. The proof needs a bound on the largest probability of a binomial distribution.

::: lemma lem:dsc-central (The largest binomial probability) {lean="none: Mathlib has no upper bound of the central binomial coefficient by `2^n/√n`; the proof is long"}
Let $n \ge 1$. Then $\binom{n}{k} 2^{-n} < 1/\sqrt{n}$ for every $k$.
:::

::: proof
For $n = 1$ the largest value is $1/2 < 1$. Let $m \ge 1$ and $P_m = \binom{2m}{m} 4^{-m}$. Then $P_m = \prod_{k=1}^{m} (2k - 1)/(2k)$. Since $(2k - 1)(2k + 1) < (2k)^2$, each factor has $(2k - 1)^2/(2k)^2 < (2k - 1)/(2k + 1)$. The product of these bounds telescopes, so
$$ P_m^2 < \prod_{k=1}^{m} \frac{2k - 1}{2k + 1} = \frac{1}{2m + 1} . $$
For $n = 2m$ the largest of the numbers $\binom{n}{k} 2^{-n}$ is $P_m < 1/\sqrt{n + 1}$. For $n = 2m + 1$ it is $\binom{2m+1}{m} 2^{-2m-1} = P_m (2m + 1)/(2m + 2)$. This is less than $\sqrt{2m + 1}/(2m + 2) < 1/\sqrt{2m + 1}$.
:::

::: proposition prop:dsc-random-lower (Random sets) {lean="none: rests on lem:dsc-central and a union bound over colorings"}
Let $n \ge 64$, and let $S_1, \dots, S_n$ be independent uniform random subsets of $[n]$. Then
$$ \mathbb{P} \left( \operatorname{disc}(\mathcal{S}) \le \frac{\sqrt{n}}{8} \right) \le \left( \frac{3}{4} \right)^n . $$
:::

::: proof
Fix a coloring $\chi$, and let $P$ and $N$ be the sets of points with colors $+1$ and $-1$. Let $S$ be a uniform random subset of $[n]$, so that each point lies in $S$ with probability $1/2$, independently. Then
$$ \chi(S) = \lvert S \cap P \rvert + \bigl( \lvert N \rvert - \lvert S \cap N \rvert \bigr) - \lvert N \rvert . $$
The first two terms count the points of $P$ in $S$ and the points of $N$ outside $S$. Each of the $n$ points is counted with probability $1/2$, independently. So $\chi(S) + \lvert N \rvert$ has the binomial distribution with parameters $n$ and $1/2$. By @lem:dsc-central each value of $\chi(S)$ has probability less than $1/\sqrt{n}$. Let $t = \sqrt{n}/8$. The interval $[-t, t]$ holds at most $2t + 1$ integers, so
$$ \mathbb{P}(\lvert \chi(S) \rvert \le t) < \frac{2t + 1}{\sqrt{n}} = \frac{1}{4} + \frac{1}{\sqrt{n}} \le \frac{3}{8} , $$
with $\sqrt{n} \ge 8$ in the last step. The sets are independent, so the probability that all $n$ sets have $\lvert \chi(S_i) \rvert \le t$ is less than $(3/8)^n$. The event $\operatorname{disc}(\mathcal{S}) \le t$ says that some coloring has this property. By the union bound over the $2^n$ colorings, its probability is less than $2^n (3/8)^n = (3/4)^n$.
:::

The upper bound $\sqrt{2 n \ln(2n)}$ of @thm:dsc-random and these lower bounds differ by a factor of order $\sqrt{\ln n}$. @sec:dsc-spencer removes this factor.

::: check chk:dsc-hadamard
1. Write down the four sets of the Sylvester matrix $H_4$, and check that the first set has 4 points and the others 2.
2. Where does the proof of @thm:dsc-hadamard-lower use that the first column of $H$ is all ones?
3. For $n = 100$, compute the bound $(3/4)^n$ of @prop:dsc-random-lower. What does it say about a random system?
:::
