---
title: Markov chains
---

A region has a city and its suburbs. Each year 10% of the people of the city move to the suburbs, and 20% of the people of the suburbs move to the city. The others stay. If $c_k$ and $s_k$ are the shares of the population in the city and in the suburbs in year $k$, then
$$ \begin{bmatrix} c_{k+1} \\ s_{k+1} \end{bmatrix} = \begin{bmatrix} 0.9 & 0.2 \\ 0.1 & 0.8 \end{bmatrix} \begin{bmatrix} c_k \\ s_k \end{bmatrix} . $$ {#eq:mk-city}
Column 1 of the matrix says where the people of the city go: 0.9 of them stay and 0.1 move out. Column 2 says the same for the suburbs. Start with everyone in the city, $(c_0, s_0) = (1, 0)$. Then the shares are $(0.9, 0.1)$, $(0.83, 0.17)$, $(0.781, 0.219)$, and they approach $(\tfrac23, \tfrac13)$. Why these numbers, and do they come from every start? This section answers with the eigenvalues of the matrix.

## Stochastic matrices

The entries of each column of the matrix in @eq:mk-city are at least 0 and add up to 1, since each person goes somewhere. A vector of shares has the same two properties.

::: definition def:stochastic-matrix (Stochastic matrix)
A [probability vector]{.idx} is a vector in $\mathbb{R}^n$ whose entries are at least 0 and add up to 1. A **stochastic matrix**, or Markov matrix, is an $n \times n$ matrix $P$ whose columns are probability vectors: $p_{ij} \ge 0$ for all $i, j$, and $p_{1j} + \dots + p_{nj} = 1$ for each $j$.
:::

::: lean def:stochastic-matrix
:::

Think of $n$ states, numbered $1, \dots, n$: places, kinds of weather, pages of the web. The entry $p_{ij}$ is the probability of a move from state $j$ to state $i$ in one step. A **Markov chain** is the sequence of probability vectors $\mathbf{x}_0, \mathbf{x}_1, \mathbf{x}_2, \dots$ with
$$ \mathbf{x}_{k+1} = P\mathbf{x}_k , \qquad \text{so that} \qquad \mathbf{x}_k = P^k\mathbf{x}_0 . $$ {#eq:mk-chain}
Entry $i$ of $\mathbf{x}_k$ is the probability that the process is in state $i$ after $k$ steps. It is also the share of a large population in state $i$, when each member moves on its own with the probabilities of $P$.

Let $\mathbf{1} = (1, 1, \dots, 1)$. The entries of $\mathbf{x}$ add up to $\mathbf{1} \cdot \mathbf{x}$, and the columns of $P$ add up to 1 exactly when $\mathbf{1}^{\mathsf T}P = \mathbf{1}^{\mathsf T}$. Many books on probability use the transpose: they put the probabilities of the moves from state $i$ in row $i$ and multiply row vectors on the right. Both forms describe the same chains. This book uses columns, so that $P$ acts on the left, as every matrix of this volume does.

::: proposition prop:mk-probability (A chain stays a probability vector)
If $P$ is a stochastic matrix and $\mathbf{x}$ is a probability vector, then $P\mathbf{x}$ is a probability vector. The product of two stochastic matrices is stochastic, so each power $P^k$ is stochastic.
:::

::: proof
The entries of $P\mathbf{x}$ are sums of products of numbers at least 0, so they are at least 0. Their sum is $\mathbf{1}^{\mathsf T}P\mathbf{x} = \mathbf{1}^{\mathsf T}\mathbf{x} = 1$. For two stochastic matrices $P$ and $Q$, each column of $PQ$ is $P$ times a column of $Q$, a probability vector by the first part. Induction on $k$ gives the claim for $P^k$.
:::

::: lean prop:mk-probability
:::

::: example ex:mk-city (City and suburbs)
The matrix $P$ of @eq:mk-city has the trace 1.7 and the determinant $0.72 - 0.02 = 0.7$. Its characteristic polynomial is $\lambda^2 - 1.7\lambda + 0.7 = (\lambda - 1)(\lambda - 0.7)$. For $\lambda = 1$ the null space of $P - I = \begin{bmatrix} -0.1 & 0.2 \\ 0.1 & -0.2 \end{bmatrix}$ is spanned by $(2, 1)$, and for $\lambda = 0.7$ the null space of $P - 0.7I$ is spanned by $(1, -1)$. The start is
$$ \begin{bmatrix} 1 \\ 0 \end{bmatrix} = \frac13 \begin{bmatrix} 2 \\ 1 \end{bmatrix} + \frac13 \begin{bmatrix} 1 \\ -1 \end{bmatrix}, \qquad \text{so} \qquad \mathbf{x}_k = \begin{bmatrix} 2/3 \\ 1/3 \end{bmatrix} + \frac{0.7^k}{3} \begin{bmatrix} 1 \\ -1 \end{bmatrix} $$
by @eq:eig-recurrence. The second term shrinks by the factor 0.7 each year. After 10 years it is $0.028 \cdot (1, -1)/3$, and the city holds 67.6% of the population. The limit $(\tfrac23, \tfrac13)$ does not depend on the start: each probability vector is $\tfrac13(2, 1)$ plus a multiple of $(1, -1)$, because the entries of $(1, -1)$ add up to 0.
:::

## The eigenvalue 1

In @ex:mk-city one eigenvalue is 1 and the other one is smaller in size. This is the rule for each stochastic matrix.

::: theorem thm:stochastic-eigenvalue (The eigenvalues of a stochastic matrix)
Let $P$ be an $n \times n$ stochastic matrix. Then 1 is an eigenvalue of $P$, and each eigenvalue $\lambda$ of $P$, real or complex, has $|\lambda| \le 1$.
:::

::: proof
The rows of $P - I$ add up to the zero row, since $\mathbf{1}^{\mathsf T}(P - I) = \mathbf{1}^{\mathsf T} - \mathbf{1}^{\mathsf T}$. So the rows of $P - I$ are dependent, $P - I$ is singular, and 1 is an eigenvalue by @thm:eigenvalue-root.

Let $P\mathbf{v} = \lambda\mathbf{v}$ with $\mathbf{v} \ne \mathbf{0}$, with complex entries if $\lambda$ is not real. For each $i$, the triangle inequality for complex numbers gives
$$ |\lambda|\,|v_i| = \Bigl| \sum_j p_{ij}v_j \Bigr| \le \sum_j p_{ij}|v_j| . $$
Add these inequalities over $i$. The column sums $\sum_i p_{ij}$ are 1, so the right side adds up to $\sum_j |v_j|$, and $|\lambda| \sum_i |v_i| \le \sum_j |v_j|$. The sum $\sum_j |v_j|$ is positive, so $|\lambda| \le 1$.
:::

::: lean thm:stochastic-eigenvalue
:::

The proof of the first part finds the eigenvalue 1 without its eigenvector. The eigenvector of $P^{\mathsf T}$ is easy: $P^{\mathsf T}\mathbf{1} = \mathbf{1}$. The eigenvector of $P$ itself is the interesting one.

::: definition def:steady-state (Steady state)
A **steady state** of a stochastic matrix $P$ is a probability vector $\mathbf{q}$ with $P\mathbf{q} = \mathbf{q}$.
:::

::: lean def:steady-state
:::

A steady state is an eigenvector for the eigenvalue 1, scaled so that its entries add up to 1. If the chain starts at $\mathbf{q}$, it stays there. To find $\mathbf{q}$, solve $(P - I)\mathbf{q} = \mathbf{0}$, and divide the solution by the sum of its entries. This works when the solution has entries of one sign, and the theorem of Perron below says when that happens. Each stochastic matrix has at least one steady state, but the proof needs more than this chapter has, and volume A2 gives it.

::: example ex:mk-weather (Sun, clouds and rain)
A simple model of the weather has three states: sunny, cloudy and rainy. After a sunny day the next day is sunny, cloudy or rainy with the probabilities 0.7, 0.2 and 0.1. After a cloudy day the probabilities are 0.3, 0.6 and 0.1, and after a rainy day 0.3, 0.2 and 0.5. These are the columns of
$$ P = \begin{bmatrix} 0.7 & 0.3 & 0.3 \\ 0.2 & 0.6 & 0.2 \\ 0.1 & 0.1 & 0.5 \end{bmatrix} . $$
@fig:markov-weather draws the chain. Row reduction of $P - I$ gives the null space spanned by $(3, 2, 1)$, so the steady state is $\mathbf{q} = (\tfrac12, \tfrac13, \tfrac16)$. In the long run, half of the days are sunny and one day in six is rainy. Here $P - 0.4I$ has three equal columns $(0.3, 0.2, 0.1) = 0.6\mathbf{q}$, so $P = 0.4I + 0.6\,\mathbf{q}\mathbf{1}^{\mathsf T}$. For a probability vector $\mathbf{x}$ this gives $P\mathbf{x} = 0.4\mathbf{x} + 0.6\mathbf{q}$, and so $P\mathbf{x} - \mathbf{q} = 0.4(\mathbf{x} - \mathbf{q})$. Each day the distance to the steady state shrinks by the factor 0.4, which is a double eigenvalue of $P$. @fig:markov-convergence shows the states.
:::

::: figure fig:markov-weather {fig=a1-markov-weather width=0.6}
The weather chain of @ex:mk-weather. Each arrow from state $j$ to state $i$ carries the probability $p_{ij}$, and each loop the probability of the same weather on the next day. The probabilities on the arrows that leave a state add up to 1.
:::

::: figure fig:markov-convergence {fig=a1-markov-convergence width=0.6}
The probability vectors of $\mathbb{R}^3$ fill a triangle with the corners $(1, 0, 0)$, $(0, 1, 0)$ and $(0, 0, 1)$, drawn here flat. From each corner, the states $\mathbf{x}_k = P^k\mathbf{x}_0$ of the weather chain move on a straight line to the steady state $\mathbf{q} = (\tfrac12, \tfrac13, \tfrac16)$, and each step covers 60% of the rest of the way.
:::

## Convergence

The chain of @ex:mk-weather converges to $\mathbf{q}$ from each start, and so does the chain of @ex:mk-city. Not every chain does.

::: example ex:mk-non-convergent (Two chains that do not settle)
The matrix $P = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ swaps the two states. It is stochastic, with the eigenvalues 1 and $-1$. From $(1, 0)$ the chain jumps to $(0, 1)$, back to $(1, 0)$, and never converges, although $(\tfrac12, \tfrac12)$ is a steady state. The identity $I$ is stochastic too. Each probability vector is a steady state of $I$, so the steady state is not unique. In the first chain an eigenvalue other than 1 has size 1. In the second, the eigenvalue 1 has an eigenspace of dimension 2.
:::

Both chains have zeros that never go away: no power of either matrix has all its entries positive. Positive entries rule out both failures.

::: definition def:regular-chain (Regular chain)
A stochastic matrix $P$ is regular if some power $P^m$ has all its entries positive. Its Markov chain is then a **regular chain**.
:::

::: lean def:regular-chain
:::

In a regular chain, each state can reach each state in exactly $m$ steps with a positive probability. The weather chain is regular with $m = 1$. The chain of $\begin{bmatrix} 0.5 & 1 \\ 0.5 & 0 \end{bmatrix}$ is regular with $m = 2$, since its square $\begin{bmatrix} 0.75 & 0.5 \\ 0.25 & 0.5 \end{bmatrix}$ is positive.

::: theorem thm:perron-positive (Theorem of Perron for stochastic matrices)
Let $P$ be a stochastic matrix whose entries are all positive. Then:

1. $P$ has exactly one steady state $\mathbf{q}$, and all the entries of $\mathbf{q}$ are positive;
2. each eigenvalue $\lambda \ne 1$ of $P$ has $|\lambda| < 1$, and the eigenvalue 1 has algebraic multiplicity 1;
3. for each probability vector $\mathbf{x}$, the vectors $P^k\mathbf{x}$ converge to $\mathbf{q}$ as $k \to \infty$.
:::

::: lean thm:perron-positive
:::

Oskar Perron proved a stronger theorem for each matrix with positive entries [@perron1907]. We state the theorem here and use it, and volume A2 proves it, in its chapter on nonnegative matrices. It also holds for a regular chain: apply it to $P^m$, which has positive entries. We can prove part 3 for a diagonalizable $P$ from part 2, as in @ex:mk-city. Write $\mathbf{x} = c_1\mathbf{q} + c_2\mathbf{v}_2 + \dots + c_n\mathbf{v}_n$ in a basis of eigenvectors. Then
$$ P^k\mathbf{x} = c_1\mathbf{q} + c_2\lambda_2^k\mathbf{v}_2 + \dots + c_n\lambda_n^k\mathbf{v}_n , $$ {#eq:mk-expansion}
and each $\lambda_i^k \to 0$ for $i \ge 2$, since $|\lambda_i| < 1$. The limit $c_1\mathbf{q}$ is a probability vector, because each $P^k\mathbf{x}$ is one, so $c_1 = 1$. @eq:mk-expansion shows more: the error shrinks like $|\lambda_2|^k$, where $\lambda_2$ is the eigenvalue of second largest size.

::: example ex:mk-two-state (Each $2 \times 2$ chain)
Each $2 \times 2$ stochastic matrix is $P = \begin{bmatrix} 1 - a & b \\ a & 1 - b \end{bmatrix}$ with $0 \le a, b \le 1$. Its trace is $2 - a - b$ and its determinant is $1 - a - b$, so its eigenvalues are 1 and $1 - a - b$. If $a + b > 0$, the steady state is $\mathbf{q} = (b, a)/(a + b)$, and $\mathbf{x}_k - \mathbf{q} = (1 - a - b)^k(\mathbf{x}_0 - \mathbf{q})$. The chain converges from each start exactly when $|1 - a - b| < 1$, that is, unless $a = b = 0$ (the identity) or $a = b = 1$ (the swap of @ex:mk-non-convergent).
:::

## Computing the steady state

For a small matrix we solve $(P - I)\mathbf{q} = \mathbf{0}$ by elimination. For a large one we iterate the chain itself. This is the power method of @sec:power-method, with no scaling, since each $\mathbf{x}_k$ is already a probability vector.

::: algorithm alg:markov-iterate (Iterating a Markov chain)
1. start with a probability vector $\mathbf{x}$, for example $\mathbf{x} = \mathbf{1}/n$
2. repeat:
3. $\quad \mathbf{y} \gets P\mathbf{x}$
4. $\quad$ if $\sum_i |y_i - x_i| \le \varepsilon$, return $\mathbf{y}$
5. $\quad \mathbf{x} \gets \mathbf{y}$
:::

```go file=examples/A1/markov/markov.go region=iterate
for k := 1; k <= max; k++ {
    y := Step(p, x) // the state of the next step
    if Distance(x, y) <= tol {
        return y, k
    }
    x = y
}
return x, max
```

For a regular chain, @eq:mk-expansion shows that the error shrinks by about $|\lambda_2|$ at each step. The method needs about $\log \varepsilon / \log |\lambda_2|$ steps. For the weather chain, with $\varepsilon = 10^{-10}$ and $|\lambda_2| = 0.4$, that is 26 steps. Each step costs one product with $P$, and for a sparse $P$ this is cheap.

::: pitfall pit:mk-rows (Rows or columns)
In this book the columns of $P$ add up to 1 and $P$ acts on column vectors. If a table gives the probabilities of the moves out of each state in its rows, take its transpose before you use the formulas of this section. A matrix whose rows and columns both add up to 1, such as $\begin{bmatrix} 0.5 & 0.5 \\ 0.5 & 0.5 \end{bmatrix}$, hides the difference.
:::

::: pitfall pit:mk-scale (Scale the eigenvector)
A program returns an eigenvector for the eigenvalue 1 of length 1, or with a negative sign. Neither is a steady state. Divide it by the sum of its entries.
:::

::: check chk:mk-chains
1. Is $\begin{bmatrix} 0.5 & 0.4 \\ 0.5 & 0.4 \end{bmatrix}$ stochastic? Is $\begin{bmatrix} 0.6 & 0.3 \\ 0.4 & 0.7 \end{bmatrix}$? Find the steady state of the stochastic one.
2. A stochastic $3 \times 3$ matrix has the eigenvalues 1, 0.5 and $-0.9$. About how many steps does the chain need to come within $10^{-6}$ of its steady state?
3. Why can a stochastic matrix not have the eigenvalue 2?
:::
