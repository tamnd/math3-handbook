---
title: Regular graphs
---

The inner product can count objects that have nothing to do with symmetry at first sight. Here a graph on the vertices $1, \dots, n$ is a set of edges, and an edge is a set $\{i, j\}$ of two different vertices. So the vertices carry labels, and the graph has no loops and no multiple edges. The graph is $k$-regular if each vertex lies on exactly $k$ edges. Let $r_k(n)$ be the number of $k$-regular graphs on $1, \dots, n$, and put $r_k(0) = 1$.

The sum of the degrees is twice the number of edges. So $r_k(n) = 0$ if $n k$ is odd. A $1$-regular graph is a perfect matching, and $r_1(2m) = 1 \cdot 3 \cdots (2m - 1)$. A $2$-regular graph is a set of disjoint cycles, each with at least $3$ vertices, that cover all vertices.

## The series of all graphs

Let $\mathbb{Z}[\![x]\!]$ be the ring of all formal sums $\sum_\alpha c_\alpha x^\alpha$ in $x_1, x_2, \dots$, of any degree, with the product of @sec:hinn-kernel. The ring $\mathbb{Q}[\![x]\!]$ is defined in the same way with rational coefficients. The truncation $\pi_N$ puts $x_i = 0$ for $i > N$, and a series is fixed by its truncations. A graph $\Gamma$ on the vertices $1, 2, \dots$ with finitely many edges has the monomial

$$ x^{\Gamma} = \prod_{\{i, j\} \in \Gamma} x_i x_j = \prod_{v \ge 1} x_v^{\deg v} . $$

Let $G$ be the sum of $x^\Gamma$ over all such graphs. The coefficient of $x^\alpha$ is the number of graphs in which each vertex $v$ has the degree $\alpha_v$. It is finite, since all edges join vertices with $\alpha_v > 0$. A choice of a set of edges is a choice of one term in each factor of a product. So, as for @eq:hinn-kernel,

$$ \pi_N(G) = \prod_{1 \le i < j \le N} (1 + x_i x_j) , \qquad G = \prod_{1 \le i < j} (1 + x_i x_j) . $$

A permutation of the vertices maps graphs to graphs and keeps the number of edges. So the part $G_d$ of degree $d$ is a symmetric series of bounded degree with integer coefficients, and $G_d \in \Lambda^d$. The series $G$ itself has no bounded degree, and it is not in $\Lambda$. For the inner product we must take one part $G_d$.

The proof uses the exponential in $\mathbb{Q}[\![x]\!]$. For a series $A$ with the constant term $0$, put $\exp A = \sum_{j \ge 0} A^j / j!$. Each term of $A^j$ has a degree of at least $j$, so each coefficient of $\exp A$ is a finite sum. The proof of part 1 of @lem:smb-exp-log uses only the binomial theorem and finite sums of coefficients. It holds word for word in $\mathbb{Q}[\![x]\!]$: $\exp(A + B) = \exp A \cdot \exp B$.

::: theorem thm:hinn-regular-graphs (Regular graphs) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
Let $n \ge 1$ and $k \ge 0$.

1. $r_k(n)$ is the coefficient of $x_1^k x_2^k \cdots x_n^k$ in $G$, and $r_k(n) = \langle h_k^n, G_{nk} \rangle$.
2. In $\mathbb{Q}[\![x]\!]$,

$$ \prod_{1 \le i < j} (1 + x_i x_j) = \exp \Bigl( \sum_{m \ge 1} (-1)^{m-1} \frac{p_m^2 - p_{2m}}{2m} \Bigr) . $$ {#eq:hinn-graphs-exp}
:::

The sum in the exponent is a series: its term with index $m$ is homogeneous of degree $2m$.

::: proof
The plan of the proof has four steps:

1. read off $r_k(n)$ as a coefficient of $G_{nk}$ and as an inner product;
2. prove the formula for one factor $1 + t$ in $\mathbb{Q}[\![t]\!]$;
3. substitute $t = x_i x_j$ and multiply the finitely many factors of $\pi_N(G)$;
4. write the exponent with power sums and let $N$ grow.

Step 1. A graph with the degrees $(k, \dots, k, 0, 0, \dots)$, with $n$ entries $k$, has no edge at a vertex $v > n$. So the coefficient of $x_1^k \cdots x_n^k$ in $G$ is $r_k(n)$. This monomial has the degree $nk$, so it lies in $G_{nk}$. Write $G_{nk} = \sum_\mu c_\mu m_\mu$. Then $r_k(n) = c_\mu$ for $\mu = (k^n)$, the partition with $n$ parts $k$. By @def:hinn-hall-inner-product, $c_\mu = \langle h_\mu, G_{nk} \rangle$, and $h_{(k^n)} = h_k^n$.

Step 2. Let $A = \sum_{m \ge 1} (-1)^{m-1} t^m / m$ and $F = \exp A = \sum_{s \ge 0} b_s t^s$. Then $A' = \sum_{m \ge 1} (-t)^{m-1}$, so $(1 + t) A' = 1$. By part 2 of @lem:smb-exp-log, $F' = A' F$, so $(1 + t) F' = F$. The coefficient of $t^s$ gives $(s + 1) b_{s+1} + s b_s = b_s$, that is, $b_{s+1} = (1 - s) b_s / (s + 1)$. With $b_0 = 1$ we get $b_1 = 1$ and $b_2 = 0$, and then $b_s = 0$ for all $s \ge 2$. So $\exp A = 1 + t$.

Step 3. Fix $i < j$. The map $\varphi$ that replaces $t$ by $x_i x_j$ sends $\sum_s a_s t^s$ to $\sum_s a_s (x_i x_j)^s$. It is a ring homomorphism, and it raises each degree $s$ to $2s$. Fix $M \ge 0$. Below the degree $2M + 2$, both $\varphi(\exp A)$ and $\exp \varphi(A)$ need only the terms $A^j / j!$ with $j \le M$. On these finite sums $\varphi$ respects sums and products. Since $M$ is arbitrary, $\varphi(\exp A) = \exp \varphi(A)$, and

$$ 1 + x_i x_j = \exp \Bigl( \sum_{m \ge 1} (-1)^{m-1} \frac{x_i^m x_j^m}{m} \Bigr) . $$

Multiply these finitely many factors for $1 \le i < j \le N$. By $\exp(A + B) = \exp A \cdot \exp B$, the product is the exponential of the sum of the exponents. In each degree this sum is finite, so we may sum over the pairs first:

$$ \pi_N(G) = \exp \Bigl( \sum_{m \ge 1} \frac{(-1)^{m-1}}{m} \sum_{1 \le i < j \le N} x_i^m x_j^m \Bigr) . $$

Step 4. In $N$ variables, $(x_1^m + \dots + x_N^m)^2$ is $\sum_i x_i^{2m}$ plus twice the sum over $i < j$. So $\sum_{i < j \le N} x_i^m x_j^m = \pi_N(p_m^2 - p_{2m}) / 2$. The map $\pi_N$ is a ring homomorphism that keeps the degrees, so it commutes with $\exp$ in the same way as $\varphi$. Thus $\pi_N(G)$ is $\pi_N$ of the right side of @eq:hinn-graphs-exp, for each $N$. So the two series are equal.
:::

## Computation

The theorem turns the count into linear algebra in the power sums. Take the part of degree $nk$ of @eq:hinn-graphs-exp, and expand $h_k^n$ with @eq:symf-power-expansions. Then pair them with $\langle \sum_\lambda a_\lambda p_\lambda, \sum_\lambda b_\lambda p_\lambda \rangle = \sum_\lambda z_\lambda a_\lambda b_\lambda$, from @cor:hinn-isometry. The package `regular` computes $G_0, G_1, \dots$ from $d \, G_d = \sum_{j} j \Phi_j G_{d-j}$. Here $\Phi$ is the exponent, and $\Phi_j$ is its part of degree $j$. This rule is the part of degree $d$ of the identity $E(\exp \Phi) = E(\Phi) \exp \Phi$, where $E$ multiplies each homogeneous part by its degree. Then it pairs:

```go file=examples/D6/regular/regular.go region=count
g := G(n * k)[n*k]
hk := symfun.Const(big.NewRat(1, 1))
for i := 0; i < n; i++ {
    hk = hk.Mul(symfun.H(k))
}
return symfun.Inner(g, hk)
```

The test file compares these numbers with a direct count. The function `Direct` multiplies the factors $1 + x_i x_j$ one at a time and keeps only the degrees $\le k$. Both ways give the following values.

| $n$ | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|
| $r_2(n)$ | 1 | 3 | 12 | 70 | 465 | 3507 |
| $r_3(n)$ | 0 | 1 | 0 | 70 | 0 | 19355 |

::: example ex:hinn-graphs-five (The $2$-regular graphs on five vertices) {lean="none: a worked example"}
A set of cycles with at least $3$ vertices each that covers $5$ vertices is one cycle. A cycle through $1, \dots, 5$ is a cyclic order, read in either direction, so there are $4!/2 = 12$ of them. @fig:hinn-graphs shows them all.

Now the inner product. Since $h_2 = (p_1^2 + p_2)/2$, the function $h_2^5 = 2^{-5} \sum_{j=0}^{5} \binom{5}{j} p_1^{2j} p_2^{5-j}$ contains only $p_1$ and $p_2$. The $p_\lambda$ are orthogonal, so the terms of $G_{10}$ that contain some $p_m$ with $m \ge 3$ pair to $0$. So we may apply to $G_{10}$ the homomorphism of $\Lambda_{\mathbb{Q}} = \mathbb{Q}[p_1, p_2, \dots]$ that puts $p_m = 0$ for $m \ge 3$. By @eq:hinn-graphs-exp, $G_{10}$ is the part of degree $10$ of $\sum_{j \le 5} \Phi^j / j!$. This part is a polynomial in the $p_m$. So the image of $G_{10}$ is the part of degree $10$ of $\exp \Phi^*$, where $\Phi^* = (p_1^2 - p_2)/2 - p_2^2/4$ is what remains of $\Phi$. This exponential is

$$ \exp \bigl( p_1^2 / 2 \bigr) \cdot \exp \bigl( - p_2 / 2 - p_2^2 / 4 \bigr) = \sum_{i \ge 0} \frac{p_1^{2i}}{2^i \, i!} \cdot \sum_{s \ge 0} c_s \, p_2^s . $$

Here $\sum_s c_s t^s = \exp(-t/2 - t^2/4)$. Its derivative gives $(s + 1) c_{s+1} = -(c_s + c_{s-1})/2$, so $c_0, \dots, c_5$ are $1, -\frac{1}{2}, -\frac{1}{8}, \frac{5}{48}, \frac{1}{384}, -\frac{41}{3840}$. The monomial $p_1^{2j} p_2^{5-j}$ has $z = 2^{5-j} (5-j)! \, (2j)!$. Pair the terms of degree $10$:

$$ \begin{aligned} r_2(5) &= \sum_{j=0}^{5} \frac{1}{2^5} \binom{5}{j} \cdot \frac{c_{5-j}}{2^j \, j!} \cdot 2^{5-j} (5-j)! \, (2j)! = 5! \sum_{j=0}^{5} \binom{2j}{j} \frac{c_{5-j}}{4^j} \\ &= 120 \Bigl( -\frac{41}{3840} + \frac{1}{768} + \frac{5}{128} - \frac{5}{128} - \frac{35}{256} + \frac{63}{256} \Bigr) = 120 \cdot \frac{1}{10} = 12 . \end{aligned} $$
:::

::: figure fig:hinn-graphs {fig=d6-hinn-graphs width=1.0}
The $12$ graphs on the vertices $1, \dots, 5$ in which each vertex has the degree $2$. Each one is a cycle through all five vertices.
:::

The same computation works for each $n$, with $5$ replaced by $n$. Since $\sum_j \binom{2j}{j} 4^{-j} t^j = (1 - t)^{-1/2}$, it gives

$$ \sum_{n \ge 0} r_2(n) \frac{t^n}{n!} = \frac{e^{-t/2 - t^2/4}}{\sqrt{1 - t}} . $$

The exponential formula of D2 (@thm:lbl-exponential-formula) for sets of cycles with at least $3$ vertices gives the same series. Here it comes out of the Hall inner product.

::: check chk:hinn-regular-graphs
1. Use the theorem to show that $G_2 = e_2$. Then find $r_1(2)$ as $\langle h_1^2, e_2 \rangle$.
2. Why is $G_d = 0$ for odd $d$? Use the graphs and then the formula.
3. Use the table above to check $r_2(6) = 5 \, r_2(5) + \binom{5}{2} r_2(3)$.
:::
