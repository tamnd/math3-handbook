---
title: The kernel
---

We now take two sets of variables, $x_1, x_2, \dots$ and $y_1, y_2, \dots$. A monomial is $x^\alpha y^\beta$, with two exponents $\alpha$ and $\beta$ as in Chapter 2. Its bidegree is $(\lvert \alpha \rvert, \lvert \beta \rvert)$. Let $\mathbb{Z}[\![x, y]\!]$ be the set of all formal sums $\sum_{\alpha, \beta} c_{\alpha\beta} \, x^\alpha y^\beta$ with integer coefficients, of any degree. We add coefficient by coefficient and multiply by the rule

$$ \Bigl( \sum a_{\alpha\beta} x^\alpha y^\beta \Bigr) \Bigl( \sum b_{\alpha\beta} x^\alpha y^\beta \Bigr) = \sum_{\gamma, \delta} \Bigl( \sum_{\alpha + \alpha' = \gamma , \; \beta + \beta' = \delta} a_{\alpha\beta} \, b_{\alpha'\beta'} \Bigr) x^\gamma y^\delta . $$

The inner sum is finite, since $\gamma$ and $\delta$ have only finitely many splittings. So $\mathbb{Z}[\![x, y]\!]$ is a commutative ring, and $\mathbb{Q}[\![x, y]\!]$ is the same ring with rational coefficients. For $f \in \Lambda$ we write $f(x)$ for $f$ in the variables $x_i$, and $f(y)$ for $f$ in the variables $y_j$. Both lie in $\mathbb{Z}[\![x, y]\!]$.

For $N \ge 1$ let $\pi_N$ put $x_i = 0$ and $y_j = 0$ for all $i, j > N$. It keeps the terms in the first $N$ variables of each kind and removes the others. As for the map $\pi_n$ of @prop:symf-truncation, $\pi_N$ is a ring homomorphism onto the series in $x_1, \dots, x_N, y_1, \dots, y_N$. Each monomial contains only finitely many variables. So two series $F$ and $G$ are equal if $\pi_N(F) = \pi_N(G)$ for all $N$.

## The two products

Let $K$ be the sum of the monomials $x^{\operatorname{row}(A)} y^{\operatorname{col}(A)}$ over all matrices $A = (a_{ij})_{i, j \ge 1}$ with entries in $\mathbb{N}$ and only finitely many entries $\ne 0$. Here $\operatorname{row}(A)$ is the sequence of the row sums of $A$, and $\operatorname{col}(A)$ is the sequence of the column sums. The coefficient of $x^\alpha y^\beta$ in $K$ is the number of matrices with row sums $\alpha$ and column sums $\beta$. It is finite, since such a matrix has its entries in the rows with $\alpha_i > 0$ and the columns with $\beta_j > 0$, and each entry is at most $\lvert \alpha \rvert$. So $K \in \mathbb{Z}[\![x, y]\!]$. In the same way, let $L$ be the sum over the matrices with entries $0$ and $1$.

Why do we call $K$ a product? Apply $\pi_N$. It keeps the matrices with $a_{ij} = 0$ outside the square $i, j \le N$. Now multiply out the finite product of the geometric series $1/(1 - x_i y_j) = \sum_{k \ge 0} x_i^k y_j^k$, one for each pair $i, j \le N$. A term of the product is a choice of $a_{ij} \ge 0$ for each pair, and it is $\prod_{i,j} (x_i y_j)^{a_{ij}} = x^{\operatorname{row}(A)} y^{\operatorname{col}(A)}$. So

$$ \pi_N(K) = \prod_{i, j \le N} \frac{1}{1 - x_i y_j} , \qquad \pi_N(L) = \prod_{i, j \le N} (1 + x_i y_j) . $$

The series $K$ is the only series with these truncations. So we write

$$ K = \prod_{i, j \ge 1} \frac{1}{1 - x_i y_j} , \qquad L = \prod_{i, j \ge 1} (1 + x_i y_j) . $$ {#eq:hinn-kernel}

The series $K$ is the **Cauchy kernel**. It is symmetric in the two sets of variables: the transpose of $A$ exchanges the row sums and the column sums. The series $L$ is the dual Cauchy kernel.

## Four expansions

On the right of the next theorem stand infinite sums, one term for each partition $\lambda$. If $f, g \in \Lambda^n$, then each term of $f(x) g(y)$ has the bidegree $(n, n)$. So the monomial $x^\alpha y^\beta$ occurs only in the terms with $\lambda \vdash \lvert \alpha \rvert$, and only if $\lvert \alpha \rvert = \lvert \beta \rvert$. Each coefficient of the sum is therefore a finite sum. The part of bidegree $(n, n)$ is the finite sum over $\lambda \vdash n$, and the parts of bidegree $(a, b)$ with $a \ne b$ are $0$.

::: theorem thm:hinn-cauchy-kernel (The Cauchy kernel) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
In $\mathbb{Z}[\![x, y]\!]$,

$$ \prod_{i, j \ge 1} \frac{1}{1 - x_i y_j} = \sum_{\lambda} h_\lambda(x) \, m_\lambda(y) , \qquad \prod_{i, j \ge 1} (1 + x_i y_j) = \sum_{\lambda} e_\lambda(x) \, m_\lambda(y) . $$ {#eq:hinn-kernel-hm}

In $\mathbb{Q}[\![x, y]\!]$,

$$ \prod_{i, j \ge 1} \frac{1}{1 - x_i y_j} = \sum_{\lambda} \frac{p_\lambda(x) \, p_\lambda(y)}{z_\lambda} , \qquad \prod_{i, j \ge 1} (1 + x_i y_j) = \sum_{\lambda} \varepsilon_\lambda \frac{p_\lambda(x) \, p_\lambda(y)}{z_\lambda} . $$ {#eq:hinn-kernel-p}

All sums run over all partitions $\lambda$, including $\emptyset$.
:::

::: proof
We compare the truncations $\pi_N$ of the two sides. Fix $N$, and write $x_{\le N}$ for $x_1, \dots, x_N$.

First the expansion with $h_\lambda$. For one $j$, the product $\prod_{i \le N} \sum_{k} x_i^k y_j^k$ is the sum of all $x^\alpha y_j^{\lvert \alpha \rvert}$ with $\alpha$ in the first $N$ places. By @def:symf-complete this is $\sum_{k \ge 0} h_k(x_{\le N}) \, y_j^k$. Multiply these $N$ series:

$$ \pi_N(K) = \prod_{j=1}^{N} \sum_{k \ge 0} h_k(x_{\le N}) \, y_j^k = \sum_{\beta} h_{\beta_1}(x_{\le N}) \cdots h_{\beta_N}(x_{\le N}) \, y^\beta , $$

over the $\beta$ with $\beta_j = 0$ for $j > N$. The product $h_{\beta_1} \cdots h_{\beta_N}$ is $h_\lambda$, where $\lambda$ is $\beta$ sorted. The monomials $y^\beta$ with the sorted form $\lambda$ add up to $m_\lambda(y_{\le N})$. So $\pi_N(K) = \sum_\lambda h_\lambda(x_{\le N}) \, m_\lambda(y_{\le N})$, and this is $\pi_N$ of the right side. The expansion of $L$ is the same, with $\prod_{i \le N} (1 + x_i y_j) = \sum_k e_k(x_{\le N}) \, y_j^k$.

Now the power sums. Take $N^2$ new variables $w_{ij}$ with $i, j \le N$, and list them in some order as the first $N^2$ variables of a third set. The product $\prod_{i,j} \sum_k w_{ij}^k$ is the sum of all monomials in the $w_{ij}$, so it is $\sum_{n \ge 0} h_n(w)$. By @eq:symf-power-expansions and the truncation homomorphism, $h_n(w) = \sum_{\lambda \vdash n} p_\lambda(w)/z_\lambda$. So

$$ \prod_{i, j \le N} \frac{1}{1 - w_{ij}} = \sum_{\lambda} \frac{p_\lambda(w)}{z_\lambda} . $$

Now put $w_{ij} = x_i y_j$. A monomial of degree $d$ in the $w_{ij}$ goes to a monomial of bidegree $(d, d)$, and only finitely many monomials in the $w_{ij}$ have a given degree. So the substitution is a ring homomorphism from the series in the $w_{ij}$ to the series in $x_{\le N}, y_{\le N}$. It maps the left side to $\pi_N(K)$. It maps $p_k(w) = \sum_{i,j} w_{ij}^k$ to $\sum_{i,j} x_i^k y_j^k = p_k(x_{\le N}) \, p_k(y_{\le N})$, so it maps $p_\lambda(w)$ to $p_\lambda(x_{\le N}) \, p_\lambda(y_{\le N})$. The image of the right side is $\pi_N$ of the right side of @eq:hinn-kernel-p. The product $\prod (1 + w_{ij})$ is the sum of the monomials without squares, which is $\sum_n e_n(w) = \sum_\lambda \varepsilon_\lambda p_\lambda(w)/z_\lambda$, and the same substitution gives the expansion of $L$.
:::

The proof uses no exponential and no logarithm. It uses the expansions of $h_n$ and $e_n$ in Chapter 2 and a substitution. The theorem is the identity that the rest of the chapter rests on.

::: example ex:hinn-kernel-degree-two (The kernel up to degree 2) {lean="none: a worked example"}
The part of bidegree $(1, 1)$ is $h_1(x) m_1(y) = p_1(x) p_1(y) = \sum_{i,j} x_i y_j$. The part of bidegree $(2, 2)$ is

$$ h_2(x) m_2(y) + h_{11}(x) m_{11}(y) = \frac{p_2(x) p_2(y)}{2} + \frac{p_{11}(x) p_{11}(y)}{2} . $$

Test two coefficients. The matrices with row sums $(2)$ and column sums $(2)$ are only $(2)$. On the left, $x_1^2 y_1^2$ comes from $h_2(x) m_2(y)$ with the coefficient $1$. On the right it gets $\tfrac{1}{2}$ from each term. The matrices with row sums $(1, 1)$ and column sums $(1, 1)$ are the two permutation matrices. On the left, $x_1 x_2 y_1 y_2$ comes from $h_{11}(x) m_{11}(y)$, and the coefficient of $x_1 x_2$ in $h_{11} = (x_1 + x_2 + \cdots)^2$ is $2$. On the right, $p_{11}(x) p_{11}(y)/2$ gives $2 \cdot 2/2 = 2$.
:::

The kernel also proves the symmetry of $N$ again. By @eq:hinn-kernel-hm and the symmetry of $K$, we have $\sum_\lambda h_\lambda(x) m_\lambda(y) = \sum_\lambda m_\lambda(x) h_\lambda(y)$. On the left the coefficient of $x^\mu y^\lambda$ is $N_{\lambda\mu}$, by @prop:hinn-transition. On the right it is $N_{\mu\lambda}$.

::: check chk:hinn-kernel
1. Find the part of bidegree $(2, 2)$ of $L$ in the products $e_\lambda(x) m_\lambda(y)$ and in the power sums.
2. In the expansion of $K$, which terms contain the monomial $x_1^2 x_2 y_1 y_2 y_3$? Find its coefficient in two ways.
3. Why is $\prod_{i, j \ge 1} (1 - x_i y_j)$ the inverse of $K$ in $\mathbb{Z}[\![x, y]\!]$?
:::
