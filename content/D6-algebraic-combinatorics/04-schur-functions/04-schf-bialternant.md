---
title: The quotient of two determinants
---

In this section $n \ge 1$ is fixed, and $R_n$ is the ring of formal power series in $x_1, \dots, x_n, y_1, \dots, y_n$ with integer coefficients. It is the image of $\pi_n$ on $\mathbb{Z}[\![x, y]\!]$ (@sec:hinn-kernel), with the same product. In $R_n$ each $1 - x_i y_j$ has the inverse $\sum_{k \ge 0} x_i^k y_j^k$. The rules for determinants hold over every commutative ring, because they follow from the formula of @thm:det-formula by identities of polynomials in the entries.

::: lemma lem:schf-cauchy-determinant (Cauchy's determinant) {lean="none: needs matrices over a ring of power series and induction with row operations, long"}
In $R_n$,

$$ \det \Bigl( \frac{1}{1 - x_i y_j} \Bigr)_{i, j = 1}^{n} = \frac{a_\delta(x) \, a_\delta(y)}{\prod_{i, j = 1}^{n} (1 - x_i y_j)} . $$ {#eq:schf-cauchy-determinant}
:::

::: proof
Write $D_n$ for the determinant. For $n = 1$ both sides are $1/(1 - x_1 y_1)$. Let $n \ge 2$. For $i < n$ subtract row $n$ from row $i$. Since

$$ \frac{1}{1 - x_i y_j} - \frac{1}{1 - x_n y_j} = \frac{(x_i - x_n) \, y_j}{(1 - x_i y_j)(1 - x_n y_j)} , $$

we can take the factor $x_i - x_n$ out of row $i$ for each $i < n$, and the factor $1/(1 - x_n y_j)$ out of column $j$ for each $j$. Now the entries in row $i < n$ are $y_j/(1 - x_i y_j)$, and row $n$ has all entries $1$. For $j < n$ subtract column $n$ from column $j$. Since

$$ \frac{y_j}{1 - x_i y_j} - \frac{y_n}{1 - x_i y_n} = \frac{y_j - y_n}{(1 - x_i y_j)(1 - x_i y_n)} , $$

row $n$ becomes $(0, \dots, 0, 1)$. Expand along row $n$. In the remaining block of size $n - 1$, take $y_j - y_n$ out of column $j$ and $1/(1 - x_i y_n)$ out of row $i$. What stays is $D_{n-1}$ in $x_1, \dots, x_{n-1}$ and $y_1, \dots, y_{n-1}$. So

$$ \begin{aligned} D_n &= \frac{\prod_{i < n} (x_i - x_n) \prod_{j < n} (y_j - y_n)}{\prod_{j \le n} (1 - x_n y_j) \prod_{i < n} (1 - x_i y_n)} \, D_{n-1} . \end{aligned} $$

The denominator has one factor $1 - x_i y_j$ for each pair with $i = n$ or $j = n$. By the product form $a_\delta = \prod_{i < j} (x_i - x_j)$ of @sec:schf-alternants, the numerator is the quotient of $a_\delta(x) a_\delta(y)$ by the same product in $n - 1$ variables of each kind. Induction on $n$ gives @eq:schf-cauchy-determinant.
:::

For $n = 2$ the left side is $1/((1 - x_1 y_1)(1 - x_2 y_2)) - 1/((1 - x_1 y_2)(1 - x_2 y_1))$. Over the common denominator the numerator is $(1 - x_1 y_2)(1 - x_2 y_1) - (1 - x_1 y_1)(1 - x_2 y_2) = (x_1 - x_2)(y_1 - y_2)$, as the lemma says.

Now we expand the left side in another way. By @thm:det-formula,

$$ \det \Bigl( \frac{1}{1 - x_i y_j} \Bigr) = \sum_{\sigma \in S_n} \operatorname{sgn}(\sigma) \prod_{j=1}^{n} \sum_{\beta_j \ge 0} x_{\sigma(j)}^{\beta_j} y_j^{\beta_j} = \sum_{\beta \in \mathbb{N}^n} a_\beta(x) \, y^\beta . $$

Each coefficient of a monomial is a finite sum, so the order of the sums does not matter. By fact 1 of @sec:schf-alternants, $a_\beta(x) = 0$ if two entries of $\beta$ are equal. The other $\beta$ are the vectors $(\alpha_{\tau(1)}, \dots, \alpha_{\tau(n)})$ with $\alpha = \lambda + \delta$, $\ell(\lambda) \le n$ and $\tau \in S_n$. For such $\beta$ we have $a_\beta(x) = \operatorname{sgn}(\tau) a_\alpha(x)$, and $\sum_\tau \operatorname{sgn}(\tau) y^\beta = a_\alpha(y)$ by @eq:schf-alternant. So

$$ \det \Bigl( \frac{1}{1 - x_i y_j} \Bigr)_{i, j = 1}^{n} = \sum_{\ell(\lambda) \le n} a_{\lambda + \delta}(x) \, a_{\lambda + \delta}(y) . $$ {#eq:schf-cauchy-expansion}

For a partition $\lambda$ with $\ell(\lambda) \le n$ write $\tilde{s}_\lambda = a_{\lambda + \delta}/a_\delta$. By @prop:schf-alternants it lies in $\Lambda_n$, and the $\tilde{s}_\lambda$ form a $\mathbb{Z}$-basis of $\Lambda_n$.

::: theorem thm:schf-bialternant (The bialternant formula) {lean="none: Mathlib has SemistandardYoungTableau and Matrix.det_vandermonde, but no Schur polynomials"}
Let $n \ge 1$ and let $\lambda$ be a partition. If $\ell(\lambda) \le n$, then

$$ s_\lambda(x_1, \dots, x_n) = \frac{a_{\lambda + \delta}}{a_\delta} = \frac{\det \bigl( x_i^{\lambda_j + n - j} \bigr)_{i, j = 1}^{n}}{\det \bigl( x_i^{n - j} \bigr)_{i, j = 1}^{n}} . $$ {#eq:schf-bialternant}

If $\ell(\lambda) > n$, then $s_\lambda(x_1, \dots, x_n) = 0$. The $s_\lambda(x_1, \dots, x_n)$ with $\ell(\lambda) \le n$ form a $\mathbb{Z}$-basis of $\Lambda_n$.
:::

::: proof
The case $\ell(\lambda) > n$ is @lem:schf-first-column. The last claim follows from the first one and @prop:schf-alternants. For the first claim we compute the kernel $\prod_{i, j \le n} 1/(1 - x_i y_j)$ in two ways.

The plan of the proof has four steps:

1. Pieri's rule for alternants writes $h_\mu(x_1, \dots, x_n)$ in the $\tilde{s}_\lambda$.
2. With step 1, the kernel becomes $\sum_\lambda \tilde{s}_\lambda(x) s_\lambda(y)$.
3. With Cauchy's determinant, the kernel becomes $\sum_\lambda \tilde{s}_\lambda(x) \tilde{s}_\lambda(y)$.
4. The $\tilde{s}_\lambda(x)$ are independent, so we compare their coefficients.

Step 1. Let $\mu = (\mu_1, \dots, \mu_r)$ be a partition. We claim that in $n$ variables

$$ h_\mu = \sum_{\ell(\lambda) \le n} K_{\lambda\mu} \, \tilde{s}_\lambda . $$ {#eq:schf-h-in-tilde}

Apply @lem:schf-alternant-pieri $r$ times, with $k = \mu_1, \dots, \mu_r$. This gives $a_\delta h_{\mu_1} \cdots h_{\mu_r} = \sum a_{\lambda + \delta}$ over the chains $\varnothing = \lambda^{(0)} \subseteq \dots \subseteq \lambda^{(r)} = \lambda$ in which $\lambda^{(t)}/\lambda^{(t-1)}$ is a horizontal strip of $\mu_t$ cells and $\ell(\lambda^{(t)}) \le n$. In a chain $\ell(\lambda^{(t)}) \le \ell(\lambda)$, so the last condition says $\ell(\lambda) \le n$. By @lem:ptab-strips, the chains that end at $\lambda$ correspond to the tableaux of shape $\lambda$ and weight $\mu$. There are $K_{\lambda\mu}$ of them. Divide by $a_\delta$.

Step 2. Apply $\pi_n$ to @eq:hinn-kernel-hm. Then $m_\mu(y_1, \dots, y_n) = 0$ for $\ell(\mu) > n$, and with @eq:schf-h-in-tilde

$$ \begin{aligned} \prod_{i, j \le n} \frac{1}{1 - x_i y_j} &= \sum_\mu h_\mu(x) \, m_\mu(y) = \sum_{\ell(\lambda) \le n} \tilde{s}_\lambda(x) \sum_\mu K_{\lambda\mu} \, m_\mu(y) \\ &= \sum_{\ell(\lambda) \le n} \tilde{s}_\lambda(x) \, s_\lambda(y) . \end{aligned} $$

The last step is @eq:schf-kostka in the variables $y_1, \dots, y_n$. All sums run over partitions of each degree separately, so each coefficient is a finite sum.

Step 3. By @eq:schf-cauchy-determinant and @eq:schf-cauchy-expansion,

$$ \begin{aligned} a_\delta(x) \, a_\delta(y) \prod_{i, j \le n} \frac{1}{1 - x_i y_j} &= \sum_{\ell(\lambda) \le n} a_{\lambda+\delta}(x) \, a_{\lambda+\delta}(y) \\ &= a_\delta(x) \, a_\delta(y) \sum_{\ell(\lambda) \le n} \tilde{s}_\lambda(x) \, \tilde{s}_\lambda(y) . \end{aligned} $$

We may cancel $a_\delta(x) a_\delta(y)$, because a nonzero polynomial is not a zero divisor in $R_n$. Indeed, if $P \ne 0$ and $F \ne 0$, let $P_a$ and $F_b$ be their lowest nonzero homogeneous parts. Then the part of degree $a + b$ of $PF$ is $P_a F_b \ne 0$, since $\mathbb{Z}[x_1, \dots, y_n]$ is a domain (@prop:pring-several-domain). So the kernel equals $\sum_\lambda \tilde{s}_\lambda(x) \tilde{s}_\lambda(y)$.

Step 4. Steps 2 and 3 give $\sum_\lambda \tilde{s}_\lambda(x) \bigl( s_\lambda(y) - \tilde{s}_\lambda(y) \bigr) = 0$. Fix $\beta \in \mathbb{N}^n$, and let $c_\lambda$ be the coefficient of $y^\beta$ in $s_\lambda(y) - \tilde{s}_\lambda(y)$. It is $0$ unless $\lvert \lambda \rvert = \lvert \beta \rvert$. The coefficient of $y^\beta$ in the whole sum is the finite sum $\sum_\lambda c_\lambda \tilde{s}_\lambda(x)$, and it is $0$. The $\tilde{s}_\lambda$ are independent by @prop:schf-alternants, so each $c_\lambda = 0$. This holds for each $\beta$, so $s_\lambda = \tilde{s}_\lambda$ in $n$ variables.
:::

For $n = 2$ and $\lambda = (\lambda_1, \lambda_2)$ the theorem gives

$$ \begin{aligned} s_\lambda(x_1, x_2) &= \frac{x_1^{\lambda_1 + 1} x_2^{\lambda_2} - x_2^{\lambda_1 + 1} x_1^{\lambda_2}}{x_1 - x_2} \\ &= (x_1 x_2)^{\lambda_2} \bigl( x_1^{m} + x_1^{m-1} x_2 + \dots + x_2^{m} \bigr) , \end{aligned} $$

with $m = \lambda_1 - \lambda_2$. The tableaux say the same thing. A column of two cells must contain $1$ above $2$, and this gives the factor $(x_1 x_2)^{\lambda_2}$. The other $m$ cells of row $1$ hold $1$s and then $2$s, in $m + 1$ ways.

## The tournaments again

Now we prove the claim of @sec:schf-opening. The staircase $\delta = (n - 1, \dots, 1, 0)$ is a partition with $\ell(\delta) \le n$, and $\delta + \delta = 2\delta$. The alternant $a_{2\delta}$ has the entries $x_i^{2(n-j)} = (x_i^2)^{n-j}$. So it is $a_\delta$ with $x_i^2$ in place of $x_i$, and

$$ s_\delta(x_1, \dots, x_n) = \frac{a_{2\delta}}{a_\delta} = \prod_{1 \le i < j \le n} \frac{x_i^2 - x_j^2}{x_i - x_j} = \prod_{1 \le i < j \le n} (x_i + x_j) . $$ {#eq:schf-staircase}

So the tableaux of shape $(n - 1, \dots, 1)$ with entries at most $n$ have the same products as the tournaments on $n$ players. At $x_1 = \dots = x_n = 1$ there are $2^{n(n-1)/2}$ of them. The proof gives no bijection between tableaux and tournaments, and @exr:schf-staircase asks for the count in another way.

::: check chk:schf-bialternant
1. Compute $s_{(1,1)}(x_1, x_2, x_3)$ from @eq:schf-bialternant. Which function of Chapter 2 is it?
2. In step 4, why is the sum over $\lambda$ finite for each fixed $\beta$?
3. Count the tableaux of shape $(3, 2, 1)$ with entries at most $4$ by @eq:schf-staircase.
:::
