---
title: Subshifts of finite type
---

The logistic map of the opening uses every sequence of $0$s and $1$s. Other maps use only some sequences: in the tent map with the partition of @sec:symb-markov, the symbol $2$ is always followed by $3$. This section studies the sets of sequences defined by a list of forbidden words, and counts their periodic points.

## Subshifts

::: definition def:symb-sft (Subshift of finite type)
A **subshift** is a closed set $X \subseteq \Sigma_N$ with $\sigma(X) \subseteq X$; the shift of $X$ is the restriction of $\sigma$ to $X$. For a set $F$ of words, let $X_F$ be the set of the sequences in which no word of $F$ appears. If $F$ is finite, $X_F$ is a **subshift of finite type**.

For an $N \times N$ matrix $A$ with entries $0$ and $1$, let
$$ \Sigma_A = \{ s \in \Sigma_N : A_{s_i s_{i+1}} = 1 \text{ for all } i \ge 0 \} . $$ {#eq:symb-sigma-a}
This is $X_F$ for the set $F$ of the words $ij$ of length $2$ with $A_{ij} = 0$.
:::

The set $X_F$ is a subshift for every $F$. If no word of $F$ appears in $s$, none appears in $\sigma(s)$, and the complement of $X_F$ is the union of the open sets $\sigma^{-k}([w])$ with $w \in F$ and $k \ge 0$. Take a subshift of finite type with forbidden words of length at most $m + 1$. It becomes some $\Sigma_A$ if its symbols are taken to be its allowed words of length $m$, so the matrices $A$ describe all subshifts of finite type. We work with $\Sigma_A$, and we always assume that every row and every column of $A$ contains a $1$, so that every symbol can be followed and can be preceded.

A matrix is drawn as a graph. Its vertices are the symbols, with an edge from $i$ to $j$ when $A_{ij} = 1$, that is, when $j$ may follow $i$. The points of $\Sigma_A$ are the infinite walks in the graph, read as the sequences of their vertices. The graph of A2 has an edge from $j$ to $i$ when $A_{ij} > 0$; it is the graph of the transpose $A^{\mathsf T}$, with the edges reversed, and it has the same paths read backwards. In particular $A$ is irreducible in the sense of @def:man-irreducible exactly when there is a path from each vertex to each vertex in our graph, and primitive when $A^m > 0$ for some $m$.

The simplest example forbids one word.

::: example ex:symb-golden-mean (The golden mean shift)
The **golden mean shift** is the subshift $\Sigma_A$ of $\Sigma_2$ with
$$ A = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix} , $$
the set of the sequences in which the word $11$ does not appear. Its graph has a loop at $0$, an edge from $0$ to $1$ and an edge back (@fig:symb-graphs). The characteristic polynomial of $A$ is $t^2 - t - 1$, with the roots $\varphi = (1 + \sqrt5)/2$, the golden ratio, and $-1/\varphi$. This is the source of the name.
:::

The second example of @fig:symb-graphs is the matrix
$$ B = \begin{bmatrix} 1 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 0 & 0 \end{bmatrix} , $$ {#eq:symb-matrix-b}
whose graph has a loop at $0$ and the cycle $0 \to 1 \to 2 \to 0$. In $\Sigma_B$ a $1$ is always followed by $2$ and a $2$ by $0$. The characteristic polynomial of $B$ is $t^3 - t^2 - 1$.

::: figure fig:symb-graphs {fig=n10-symb-graphs panels=2 width=1.0}
The graphs of two subshifts of finite type. (a) The golden mean shift with the matrix $A$ of @ex:symb-golden-mean: the word $11$ is forbidden. (b) The shift of the matrix $B$ of @eq:symb-matrix-b. Each vertex is a symbol, and an edge from $i$ to $j$ means that $j$ may follow $i$. Both matrices are primitive: $A^2 > 0$ and $B^4 > 0$.
:::

## Counting with matrices

A word $w_0 \ldots w_{n-1}$ is allowed in $\Sigma_A$ when $A_{w_i w_{i+1}} = 1$ for $0 \le i < n - 1$, that is, when it is a walk of $n - 1$ edges in the graph. Since every vertex has an edge out, every allowed word is the beginning of a point of $\Sigma_A$. The entry $(A^k)_{ij}$ is the sum of the products $A_{i v_1} A_{v_1 v_2} \cdots A_{v_{k-1} j}$ over all vertices $v_1, \ldots, v_{k-1}$, so it counts the walks of $k$ edges from $i$ to $j$. So the number $W_n$ of allowed words of length $n$ is the sum of the entries of $A^{n-1}$.

::: theorem thm:symb-trace (Periodic points and traces)
Let $A$ be a matrix of $0$s and $1$s. For each $n \ge 1$ the number of points $s \in \Sigma_A$ with $\sigma^n(s) = s$ is
$$ N_n = \operatorname{tr} A^n . $$ {#eq:symb-trace}
:::

::: proof
A point with $\sigma^n(s) = s$ is $s = \overline{s_0 \ldots s_{n-1}}$, by the proof of @thm:symb-shift. It lies in $\Sigma_A$ exactly when all its consecutive pairs are allowed: $A_{s_0 s_1} = \cdots = A_{s_{n-2} s_{n-1}} = 1$ and $A_{s_{n-1} s_0} = 1$. These are the closed walks $s_0 \to s_1 \to \cdots \to s_{n-1} \to s_0$ of $n$ edges. The number of closed walks from $i$ back to $i$ is $(A^n)_{ii}$, and the sum over $i$ is $\operatorname{tr} A^n$.
:::

For the golden mean shift, the traces of $A^n$ are $1, 3, 4, 7, 11, 18, 29$ for $n = 1, \ldots, 7$, the Lucas numbers, and the numbers of words are the Fibonacci numbers $W_n = F_{n+2}$: $2, 3, 5, 8, 13, \ldots$. The fixed point is $\overline{0}$, and the three points of period $2$ are $\overline{0}$, $\overline{01}$ and $\overline{10}$. By @eq:orb-divisor-sum there are $P_n = \sum_{d \mid n} \mu_M(n/d) \operatorname{tr} A^d$ points of prime period $n$.

The counts can be checked against a direct search, which lists all $N^n$ words and tests each pair. The search takes about $n N^n$ steps. The powers of $A$ take $O(N^3 \log n)$ steps by repeated squaring, which is what the program does.

::: algorithm alg:symb-count (Words and periodic points of a subshift of finite type)
1. input: an $N \times N$ matrix $A$ of $0$s and $1$s and a length $n \ge 1$
2. compute $A^{n-1}$ and $A^n$ by repeated squaring
3. $W_n \leftarrow$ the sum of the entries of $A^{n-1}$, the allowed words of length $n$
4. $N_n \leftarrow \operatorname{tr} A^n$, the points with $\sigma^n(s) = s$
5. for small $n$, check: list all words $w$ of length $n$, count those with $A_{w_i w_{i+1}} = 1$ for $i < n - 1$, and among them those with $A_{w_{n-1} w_0} = 1$
6. return $W_n$ and $N_n$
:::

The function `Periodic` of the Go package `shift` computes $N_n$ by step 4, `Words` computes $W_n$, and `Search` does step 5. The function `Prime` applies the Möbius inversion of @eq:orb-divisor-sum.

```go file=examples/N10/shift/shift.go region=count
var t int64
p := Pow(a, n)
for i := range p {
    t += p[i][i]
}
return t
```

For the matrix $B$ of @eq:symb-matrix-b, both ways give $N_n = 1, 1, 4, 5, 6, 10, 15, 21, \ldots$ for $n = 1, 2, \ldots$. The Cayley-Hamilton theorem gives $B^3 = B^2 + I$, so $N_n = N_{n-1} + N_{n-3}$ for $n \ge 4$.

::: check chk:symb-sft
1. Write down the matrix of the subshift of $\Sigma_3$ in which a symbol is never followed by itself, and find the number of its fixed points.
2. List the points of $\Sigma_B$ with $\sigma^3(s) = s$, for the matrix $B$ of @eq:symb-matrix-b.
3. Why is the set of the sequences of $\Sigma_2$ that contain the word $11$ not a subshift?
:::
