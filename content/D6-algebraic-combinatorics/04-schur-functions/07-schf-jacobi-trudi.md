---
title: Paths and determinants
---

The third formula for a Schur function, the **Jacobi-Trudi formula**, is a determinant in the complete functions $h_k$. We put $h_0 = 1$ and $h_k = 0$ for $k < 0$, and in the same way for $e_k$. The proof turns a tableau into a family of paths in a grid, and then the path lemma of D2 (@thm:lgv-lemma) gives the determinant.

We first carry out the translation on one tableau. Take $\lambda = (3, 2)$, $\mu = (1)$ and $n = 3$ variables, and let $T$ have the entries $1, 2$ in row $1$ and $2, 3$ in row $2$. The grid has the points $(z, v)$ with integers $z$ and heights $1 \le v \le 3$. Row $i$ of $T$ becomes a path $P_i$ from $A_i = (\mu_i - i, 1)$ to $B_i = (\lambda_i - i, 3)$. At height $v$ the path takes one step east for each entry $v$ in row $i$, and then one step north. A step east at height $v$ has the weight $x_v$.

1. Row $1$ holds one $1$ and one $2$. So $P_1$ starts at $A_1 = (0, 1)$, steps east to $(1, 1)$, north to $(1, 2)$, east to $(2, 2)$ and north to $B_1 = (2, 3)$. Its weight is $x_1 x_2$.
2. Row $2$ holds one $2$ and one $3$. So $P_2$ starts at $A_2 = (-2, 1)$, steps north to $(-2, 2)$, east to $(-1, 2)$, north to $(-1, 3)$ and east to $B_2 = (0, 3)$. Its weight is $x_2 x_3$.

The product of the weights is $x_1 x_2^2 x_3 = x^T$. At each height the points of $P_2$ lie to the left of those of $P_1$, so the two paths do not meet. @fig:schf-paths draws them.

::: figure fig:schf-paths {fig=d6-schf-paths width=0.75}
The tableau of shape $(3, 2)/(1)$ with rows $1, 2$ and $2, 3$ as two paths in the grid with heights $1, 2, 3$. Path $P_1$ runs from $A_1 = (0, 1)$ to $B_1 = (2, 3)$, and path $P_2$ from $A_2 = (-2, 1)$ to $B_2 = (0, 3)$. Each step east carries its weight $x_v$, where $v$ is the height of the step. The two paths have no common point.
:::

::: theorem thm:schf-jacobi-trudi (The Jacobi-Trudi formulas) {lean="none: rests on the path lemma and on Schur functions, neither in Mathlib"}
Let $\lambda$ and $\mu$ be partitions.

1. Let $r \ge \ell(\lambda)$ and $r \ge \ell(\mu)$, and write $\lambda$ and $\mu$ with $r$ entries. Then
$$ s_{\lambda/\mu} = \det \bigl( h_{\lambda_i - \mu_j - i + j} \bigr)_{i, j = 1}^{r} . $$ {#eq:schf-jacobi-trudi-h}
2. Let $r \ge \lambda_1$ and $r \ge \mu_1$. Then
$$ s_{\lambda/\mu} = \det \bigl( e_{\lambda'_i - \mu'_j - i + j} \bigr)_{i, j = 1}^{r} . $$ {#eq:schf-jacobi-trudi-e}

Both hold in $\Lambda$ and in $n$ variables for every $n \ge 1$. If $\mu \not\subseteq \lambda$, both determinants are $0$.
:::

::: proof
The plan of the proof has four steps:

1. In $n$ variables, build a finite acyclic graph whose path matrix has the entries $h_{\lambda_i - \mu_j - i + j}$.
2. Prove that each nonintersecting family of paths has $\sigma = \mathrm{id}$.
3. Match the nonintersecting families with the tableaux of shape $\lambda/\mu$, and apply the path lemma.
4. Pass from $n$ variables to $\Lambda$, and apply $\omega$ for the second formula.

Step 1. Fix $n \ge 1$. Let $Z_0 = \min(\mu_r - r, \lambda_r - r)$ and $Z_1 = \max(\lambda_1, \mu_1) - 1$, so that all $A_j$ and $B_i$ below are points of the graph. The graph $G$ has the points $(z, v)$ with integers $Z_0 \le z \le Z_1$ and $1 \le v \le n$. Its edges are the east steps $(z, v) \to (z + 1, v)$ with the weight $x_v$, and the north steps $(z, v) \to (z, v + 1)$ with the weight $1$. The weights lie in the commutative ring $\mathbb{Z}[x_1, \dots, x_n]$. The graph is finite, and it is acyclic because $z + v$ increases along each edge. The sources are $A_j = (\mu_j - j, 1)$ and the sinks are $B_i = (\lambda_i - i, n)$, for $i, j = 1, \dots, r$. Take a path from height $1$ to height $n$. It is fixed by its start and by the numbers $c_1, \dots, c_n \ge 0$ of its east steps at the heights $1, \dots, n$. It ends $c_1 + \dots + c_n$ places east of its start, and its weight is $x_1^{c_1} \cdots x_n^{c_n}$. Each such choice gives a path inside $G$. So the paths from $(z, 1)$ to $(z + k, n)$ have the total weight $h_k(x_1, \dots, x_n)$. This holds also for $k < 0$, where there is no path. So the entry of the path matrix (@def:lgv-path-matrix) for $A_j$ and $B_i$ is $h_{\lambda_i - \mu_j - i + j}$. The path matrix is the transpose of the matrix in @eq:schf-jacobi-trudi-h, and it has the same determinant by @prop:det-transpose.

Step 2. Let $(\sigma, \mathbf{P})$ be a nonintersecting family, with $P_j$ from $A_j$ to $B_{\sigma(j)}$. At height $v$ the path $P_j$ occupies the points $(z, v)$ with $z$ in an interval $[L_j(v), R_j(v)]$. Here $L_j(1) = \mu_j - j$, the path leaves height $v$ at $R_j(v)$, and $L_j(v + 1) = R_j(v)$. We prove by induction on $v$ that $R_{j+1}(v) < L_j(v)$ for each $j < r$. At $v = 1$ we have $L_{j+1}(1) < L_j(1)$, since $\mu_j - j$ decreases strictly. If $R_{j+1}(1) \ge L_j(1)$, then $L_j(1)$ lies in the interval of $P_{j+1}$, and the two paths meet at $(L_j(1), 1)$. That is false. For the step from $v$ to $v + 1$, the hypothesis gives $L_{j+1}(v+1) = R_{j+1}(v) < L_j(v) \le R_j(v) = L_j(v+1)$. The same argument as at $v = 1$ gives $R_{j+1}(v+1) < L_j(v+1)$. At $v = n$ this says that the ends $R_j(n) = \lambda_{\sigma(j)} - \sigma(j)$ decrease strictly in $j$. The numbers $\lambda_i - i$ decrease strictly in $i$, so $\sigma$ is increasing. Hence $\sigma = \mathrm{id}$.

Step 3. Let $\sigma = \mathrm{id}$, and let $c_{i,v}$ be the number of east steps of $P_i$ at height $v$. Put $\lambda^{(v)}_i = \mu_i + c_{i,1} + \dots + c_{i,v}$, so that $L_i(v) = \lambda^{(v-1)}_i - i$ and $R_i(v) = \lambda^{(v)}_i - i$, with $\lambda^{(0)} = \mu$. Fill row $i$ of the diagram of $\lambda$ after its first $\mu_i$ cells with $c_{i,1}$ entries $1$, then $c_{i,2}$ entries $2$, and so on. Since $R_i(n) = \lambda_i - i$, the row ends at $\lambda_i$. This needs $\mu_i \le \lambda_i$ for all $i$. So if $\mu \not\subseteq \lambda$ there is no family, and the determinant is $0$. The rows increase weakly, and the weight of the family is $x^T$ for the filling $T$. By step 2 the family is nonintersecting if and only if $R_{i+1}(v) < L_i(v)$ for all $i$ and $v$, that is,

$$ \lambda^{(v)}_{i+1} \le \lambda^{(v-1)}_i \qquad \text{for } 1 \le i < r , \; 1 \le v \le n . $$ {#eq:schf-paths-columns}

Indeed, if these inequalities hold, the intervals at each height are disjoint. We show that @eq:schf-paths-columns says that the columns of $T$ increase strictly. The first $\lambda^{(v)}_i$ cells of row $i$ are the cells of $\mu$ and the cells with entries at most $v$. Suppose the columns increase strictly, and let $j \le \lambda^{(v)}_{i+1}$. Then the cell $(i, j)$ lies in $\mu$ or holds an entry smaller than that of $(i + 1, j)$, so at most $v - 1$. Hence $j \le \lambda^{(v-1)}_i$. Conversely, assume @eq:schf-paths-columns, and let the cell $(i + 1, j) \notin \mu$ hold the entry $v$. Then $j \le \lambda^{(v)}_{i+1} \le \lambda^{(v-1)}_i$, so $(i, j)$ lies in $\mu$ or holds an entry at most $v - 1$. So the nonintersecting families are the tableaux of shape $\lambda/\mu$ with entries at most $n$. In the words of @lem:ptab-strips, $\lambda^{(v)}$ is the chain of the tableau. Now @thm:lgv-lemma gives $\det = s_{\lambda/\mu}(x_1, \dots, x_n)$.

Step 4. All the argument works for every $r$ with $r \ge \ell(\lambda)$ and $r \ge \ell(\mu)$. The extra rows with $\lambda_i = \mu_i = 0$ give vertical paths. Let $d = \lvert \lambda \rvert - \lvert \mu \rvert$. Each term of the determinant in @eq:schf-jacobi-trudi-h is a product of $h_k$ of total degree $d$. So the determinant lies in $\Lambda^d$ for $d \ge 0$, and it is $0$ for $d < 0$. In the second case $\mu \not\subseteq \lambda$, and both sides are $0$. The map $\pi_n$ is a ring homomorphism, so it maps the determinant in $\Lambda$ to the determinant in $n$ variables. For $n \ge d$ it is injective on $\Lambda^d$ (@prop:symf-truncation), and part 1 follows. For part 2 apply part 1 to $\lambda'$ and $\mu'$, which have $\ell(\lambda') = \lambda_1 \le r$ and $\ell(\mu') = \mu_1 \le r$. Then apply $\omega$. It maps $h_k$ to $e_k$ and is a ring homomorphism (@thm:symf-omega), and $\omega(s_{\lambda'/\mu'}) = s_{\lambda/\mu}$ by @thm:schf-skew-adjoint. Then apply $\pi_n$ as before.
:::

For the example above, part 1 with $r = 2$ gives

$$ s_{32/1} = \det \begin{pmatrix} h_2 & h_4 \\ h_0 & h_2 \end{pmatrix} = h_2^2 - h_4 . $$

Pieri's rule gives $h_2^2 = s_4 + s_{31} + s_{22}$, so $s_{32/1} = s_{31} + s_{22}$. This agrees with @thm:schf-skew-adjoint: the shapes $\nu$ with $\langle s_{32}, s_1 s_\nu \rangle = 1$ are $(3, 1)$ and $(2, 2)$.

The package computes $s_\lambda$ by the determinant in the $h_k$. It expands the determinant by rows and stores the minors that it has already met.

```go file=examples/D6/schur/schur.go region=jacobi-trudi
a := make([][]Poly, r)
for i := 1; i <= r; i++ {
    a[i-1] = make([]Poly, r)
    for j := 1; j <= r; j++ {
        a[i-1][j-1] = Complete(lam.Part(i)-mu.Part(j)-i+j, n)
    }
}
return det(a)
```

## Counting standard tableaux

The exponential specialization of @def:symf-ex turns the determinant into a count. Recall that $f^{\lambda/\mu}$ is the number of standard tableaux of shape $\lambda/\mu$.

::: corollary cor:schf-aitken (Standard tableaux as a determinant) {lean="none: rests on the exponential specialization of symmetric functions, not in Mathlib"}
Let $\mu \subseteq \lambda$, $d = \lvert \lambda/\mu \rvert$ and $r \ge \ell(\lambda)$. Then

$$ f^{\lambda/\mu} = d! \, \det \Bigl( \frac{1}{(\lambda_i - \mu_j - i + j)!} \Bigr)_{i, j = 1}^{r} , $$ {#eq:schf-aitken}

where $1/k! = 0$ for $k < 0$.
:::

::: proof
The map $\operatorname{ex}$ is a ring homomorphism from $\Lambda_{\mathbb{Q}}$ to $\mathbb{Q}[t]$, so it maps a determinant of symmetric functions to the determinant of their images. By @prop:symf-exponential, $\operatorname{ex}(h_k) = t^k/k!$ for $k \ge 0$, and $\operatorname{ex}(h_k) = 0$ for $k < 0$. Put $k_{ij} = \lambda_i - \mu_j - i + j$. In @thm:det-formula, the term of $\sigma$ in $\det(t^{k_{ij}}/k_{ij}!)$ contains the power $t$ to the exponent

$$ \sum_{i=1}^{r} k_{i \sigma(i)} = \sum_{i=1}^{r} (\lambda_i - i) - \sum_{i=1}^{r} (\mu_{\sigma(i)} - \sigma(i)) = d . $$

So $\operatorname{ex}$ maps the determinant of @eq:schf-jacobi-trudi-h to $t^d \det(1/k_{ij}!)$. On the other side, the coefficient of $x_1 x_2 \cdots x_d$ in $s_{\lambda/\mu}$ is the number of tableaux with the entries $1, \dots, d$, each once. These are the standard tableaux, so $\operatorname{ex}(s_{\lambda/\mu}) = f^{\lambda/\mu} t^d/d!$ by @prop:symf-exponential. Compare the coefficients of $t^d$.
:::

Take $\lambda = (3, 2, 1)$, $\mu = (1)$ and $r = 3$, so $d = 5$. The numbers $k_{ij}$ are $2, 4, 5$ in row $1$, $0, 2, 3$ in row $2$ and $-2, 0, 1$ in row $3$. So

$$ \det \begin{pmatrix} 1/2 & 1/24 & 1/120 \\ 1 & 1/2 & 1/6 \\ 0 & 1 & 1 \end{pmatrix} = \frac{1}{6} - \frac{1}{24} + \frac{1}{120} = \frac{2}{15} , $$

and $f^{321/1} = 120 \cdot 2/15 = 16$. A direct count agrees. The entry $1$ lies in the cell $(1, 2)$ or in the cell $(2, 1)$. Each choice leaves a shape with $8$ standard tableaux.

::: check chk:schf-jacobi-trudi
1. Write $s_{(2,2)}$ as a determinant in the $h_k$, and expand it.
2. Write $s_{(2,2)}$ as a determinant in the $e_k$. Which size does it need?
3. Compute $f^{(2,2)}$ with @eq:schf-aitken.
:::
