---
title: The permanent
---

The determinant of a square matrix is a sum over all permutations, with a sign for each. If we drop the signs, we get the permanent. The determinant is easy to compute by Gaussian elimination. The permanent is hard, and this chapter shows how to approximate it.

::: definition def:jsv-permanent (Permanent) {lean="none: Mathlib has Matrix.permanent with this definition; the chapter uses it only in exr:jsv-lean-ones"}
Let $A = (a_{ij})$ be an $n \times n$ matrix with real entries. Its *permanent* is
$$
\operatorname{per} A = \sum_{\sigma} \prod_{i=1}^{n} a_{i \sigma(i)} ,
$$ {#eq:jsv-permanent}
where the sum runs over all $n!$ permutations $\sigma$ of $\{1, \dots, n\}$. For $n = 0$ the permanent is $1$.
:::

Like the determinant, the permanent is linear in each row and in each column, and it does not change when we exchange $A$ with its transpose. Unlike the determinant, it does not change its sign when we exchange two rows, and it is not multiplicative: in general $\operatorname{per}(AB) \ne \operatorname{per} A \cdot \operatorname{per} B$.

## Permanents and perfect matchings

Let $A$ have entries $\ge 0$. Take the complete bipartite graph $K_{n,n}$ with the rows $u_1, \dots, u_n$ on one side and the columns $v_1, \dots, v_n$ on the other, and give the edge $u_i v_j$ the weight $a_{ij}$. A permutation $\sigma$ is the same thing as the perfect matching $\{u_i v_{\sigma(i)} : 1 \le i \le n\}$ of $K_{n,n}$. So @eq:jsv-permanent says that $\operatorname{per} A$ is the sum, over all perfect matchings of $K_{n,n}$, of the product of the weights of their edges.

If all entries are $0$ or $1$, then only the matchings that use edges of weight $1$ count. Let $G_A$ be the bipartite graph with an edge $u_i v_j$ for each entry $a_{ij} = 1$. Then $\operatorname{per} A$ is the number of perfect matchings of $G_A$. @fig:jsv-matrix shows an example.

::: figure fig:jsv-matrix {fig=d15-jsv-matrix width=0.9}
Left: the $4 \times 4$ matrix with the entries $1$ on the main diagonal and on the two diagonals next to it. The circled entries give one permutation with the product $1$. Right: its graph $G_A$, with $10$ edges, and the perfect matching of the circled entries drawn thick.
:::

::: example ex:jsv-small-permanents (Some permanents)

1. Let $J_n$ be the $n \times n$ matrix of ones. Each of the $n!$ products in @eq:jsv-permanent is $1$, so $\operatorname{per} J_n = n!$. The graph $G_{J_n}$ is $K_{n,n}$, which has $n!$ perfect matchings.
2. The matrix $J_n - I_n$ has zeros on the diagonal. Its permanent counts the permutations without a fixed point, the derangements. For $n = 3, 4, 5$ there are $2$, $9$ and $44$ of them.
3. For the matrix of @fig:jsv-matrix, a permutation has the product $1$ exactly when $|\sigma(i) - i| \le 1$ for all $i$. Such a permutation exchanges some disjoint pairs of neighbours $i, i+1$ and fixes all other points. For $n = 4$ there are $5$ of them: the identity, the three single exchanges, and the exchange of both pairs $\{1, 2\}$ and $\{3, 4\}$. So $\operatorname{per} A = 5$.
4. For $B = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$ we get $\det B = -2$, but $\operatorname{per} B = -1 + 1 = 0$.
:::

## Ryser's formula

The definition has $n!$ terms. A formula with inclusion and exclusion reduces this to about $2^n$ terms. It is still exponential, but it is the fastest method known for the exact permanent of a general matrix [@jerrumsinclairvigoda2001, Section 1].

::: proposition prop:jsv-ryser (Ryser's formula) {lean="none: Mathlib has Matrix.permanent, but not Ryser's formula"}
For each $n \times n$ matrix $A$ with $n \ge 1$,
$$
\operatorname{per} A = \sum_{\emptyset \ne S \subseteq \{1, \dots, n\}}
    (-1)^{n - |S|} \prod_{i=1}^{n} \sum_{j \in S} a_{ij} .
$$ {#eq:jsv-ryser}
:::

::: proof
Fix a set $S$ of columns. Expand the product over the rows. Each term of the expansion chooses one column $f(i) \in S$ for each row $i$, so
$$
\prod_{i=1}^{n} \sum_{j \in S} a_{ij} = \sum_{f} \prod_{i=1}^{n} a_{i f(i)} ,
$$
where the sum runs over all maps $f$ from $\{1, \dots, n\}$ to $S$. Put this into the right side of @eq:jsv-ryser, and add the term for $S = \emptyset$, which is $0$ because it is an empty sum in each row. Change the order of the sums. The right side becomes the sum over all maps $f : \{1, \dots, n\} \to \{1, \dots, n\}$ of $\prod_i a_{i f(i)}$ times
$$
c(f) = \sum_{S \supseteq R} (-1)^{n - |S|} ,
$$
where $R$ is the image of $f$. Let $r = |R|$. A set $S \supseteq R$ is $R$ together with $k$ of the $n - r$ other columns, so $c(f) = \sum_{k=0}^{n-r} \binom{n-r}{k} (-1)^{n-r-k} = (1 - 1)^{n-r}$. This is $0$ if $r < n$ and $1$ if $r = n$. The maps with $r = n$ are the permutations, so the right side is $\operatorname{per} A$.
:::

The formula has $2^n - 1$ terms, and each term needs $n^2$ additions and $n$ multiplications. So the permanent costs about $2^n n^2$ operations, against about $n! \, n$ for @eq:jsv-permanent. If the sets $S$ are visited in the order of a Gray code, each row sum changes by one entry from one set to the next, and the cost falls to about $2^n n$.

```go file=examples/D15/permanent/permanent.go region=ryser
// Ryser returns the permanent of the n by n matrix a by the formula
//
//	per(a) = sum over the nonempty column sets S of (-1)^(n-|S|)
//	         times the product over the rows i of sum_{j in S} a[i][j].
//
// It uses about 2^n n^2 operations, against n! n for the definition.
func Ryser(a [][]float64) float64 {
	n := len(a)
	if n == 0 {
		return 1
	}
	total := 0.0
	for s := uint(1); s < 1<<uint(n); s++ {
		prod := 1.0
		for i := 0; i < n && prod != 0; i++ {
			row := 0.0
			for j := 0; j < n; j++ {
				if s>>uint(j)&1 == 1 {
					row += a[i][j]
				}
			}
			prod *= row
		}
		if (n-bits.OnesCount(s))%2 == 1 {
			prod = -prod
		}
		total += prod
	}
	return total
}
```

The program `TestRyser` checks that the function gives $\operatorname{per} J_n = n!$ for $n \le 10$, and the numbers of derangements for $n \le 12$ with integer arithmetic. It compares the formula with the sum over all permutations on $100$ random $0/1$ matrices of orders $1$ to $8$ and on $20$ random real matrices of order $6$.

## Why the permanent is hard

In 1979 Valiant proved that the permanent of $0/1$ matrices is #P-complete [@jerrumsinclairvigoda2001, Section 1]. So a polynomial algorithm for it would count the accepting paths of every nondeterministic machine in polynomial time, and it would give $\mathrm{P} = \mathrm{NP}$ in particular. D14 Chapter 7 proves this theorem. Kasteleyn's method counts the perfect matchings of planar graphs with a determinant (@thm:gmx-kasteleyn), but no such trick is known for general bipartite graphs.

So we ask for less: a fully polynomial randomized approximation scheme in the sense of @def:cntg-fpras. Chapter 10 reduced counting to almost uniform sampling, and Chapter 11 built the sampler of Broder for perfect matchings. It is fast when the ratio $q$ of near-perfect to perfect matchings is polynomial (@thm:canp-broder), and @prop:canp-exponential-ratio showed that $q$ can be exponential. This chapter removes that condition.

::: pitfall pit:jsv-signs (Negative entries)
The condition that all entries are $\ge 0$ cannot be dropped. Suppose that an algorithm approximates the permanent of every real matrix within a factor $1 \pm \frac12$. It must then find the sign of $\operatorname{per} A$ correctly. Replace the entry $a_{11}$ by $a_{11} - \alpha$, and call the new matrix $A_\alpha$. The permanent is linear in the first row, so
$$
\operatorname{per} A_\alpha = \operatorname{per} A - \alpha \operatorname{per} A_{11} ,
$$
where $A_{11}$ is $A$ without its first row and column. The sign of $\operatorname{per} A_\alpha$ changes at $\alpha = \operatorname{per} A / \operatorname{per} A_{11}$. A binary search over $\alpha$ finds this ratio to $k$ binary digits with $k$ calls. The same method on $A_{11}$, then on its minor, and so on, gives $\operatorname{per} A$ as a product of ratios. The cost grows linearly with the number of digits, while the cost of an approximation scheme grows polynomially in $1/\varepsilon$, that is exponentially in the number of digits. This argument is from [@jerrumsinclairvigoda2001, Section 1].
:::

## The theorem and the plan

The main result of this chapter says that there is a fully polynomial randomized approximation scheme for the permanent of $n \times n$ matrices with entries $\ge 0$. @sec:jsv-fpras states it precisely and proves it as @thm:jsv-fpras. For $0/1$ matrices the running time is polynomial in $n$ and $1/\varepsilon$. For other entries it is polynomial in $n$, $1/\varepsilon$ and $\ln(a_{\max}/a_{\min})$, where $a_{\max}$ and $a_{\min}$ are the largest entry and the least positive entry. The plan has four parts.

1. A chain on the perfect and near-perfect matchings of $K_{n,n}$, with *activities* on the edges and *hole weights* on the pairs of holes (@sec:jsv-chain).
2. The ideal hole weights, which give each position of the holes the same share, and some inequalities for them (@sec:jsv-ideal).
3. A proof that the chain mixes in polynomial time when the hole weights are within the factor $2$ of the ideal ones (@sec:jsv-congestion).
4. A way to find such hole weights from samples (@sec:jsv-weights), along a sequence of activities that starts at $J_n$ and ends at $A$ (@sec:jsv-annealing). The product estimator of Chapter 10 then counts (@sec:jsv-fpras).

::: check chk:jsv-opening

1. Find the permanent of the $3 \times 3$ matrix with the rows $(1, 1, 0)$, $(1, 1, 1)$ and $(0, 1, 1)$, and the perfect matchings of its graph.
2. How many terms does @eq:jsv-ryser have for $n = 20$, and how many does @eq:jsv-permanent have?
:::
