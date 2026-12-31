---
title: Power sums
---

The numbers of the opening were sums of powers. This section writes the power sums in the bases of $\Lambda$, proves the recursion of the opening, and proves the divisibility by a prime.

::: definition def:symf-power-sum (Power sum symmetric function) {lean="none: Mathlib has psum only in finitely many variables"}
For $k \ge 1$ the **power sum symmetric function** is $p_k = m_k = x_1^k + x_2^k + \cdots$. For a partition $\lambda$ we write $p_\lambda = p_{\lambda_1} p_{\lambda_2} \cdots p_{\lambda_\ell}$, with $p_\emptyset = 1$.
:::

## Newton's recursions

::: theorem thm:symf-newton (Newton's identities) {lean="none: Mathlib proves the finite form as MvPolynomial.psum_eq_mul_esymm_sub_sum"}
For every $n \ge 1$, in $\Lambda$,

$$ n h_n = \sum_{k=1}^{n} p_k h_{n-k} , \qquad n e_n = \sum_{k=1}^{n} (-1)^{k-1} p_k e_{n-k} . $$ {#eq:symf-newton}

In $m$ variables the same identities hold, with $e_n = 0$ for $n > m$.
:::

::: proof
We compare the coefficients of a monomial $x^\alpha$ with $\lvert \alpha \rvert = n$. We never divide.

For the first identity, the left side has the coefficient $n$. On the right, a term of $p_k h_{n-k}$ equal to $x^\alpha$ is a choice of $i$ with $\alpha_i \ge k$, times the monomial $x^{\alpha - k \epsilon_i}$ of $h_{n-k}$. So the coefficient is the number of pairs $(i, k)$ with $1 \le k \le \alpha_i$, which is $\sum_i \alpha_i = n$.

For the second identity, a term of $p_k e_{n-k}$ equal to $x^\alpha$ is $x_i^k$ times a product $x_S$ of $n - k$ different variables. All exponents of $x^\alpha$ except perhaps $\alpha_i$ are then at most $1$. There are three cases.

1. All $\alpha_j \le 1$. Then $k = 1$ and $i \notin S$, and $i$ is any of the $n$ indices with $\alpha_i = 1$. The sign is $+1$, so the coefficient is $n$, as in $n e_n$.
2. One $\alpha_i = a \ge 2$, and the other $\alpha_j \le 1$. Then $i$ is forced. Either $i \notin S$ and $k = a$, with the sign $(-1)^{a-1}$, or $i \in S$ and $k = a - 1$, with the sign $(-1)^{a-2}$. The two terms cancel, and $e_n$ has no such monomial.
3. Two exponents are at least $2$. Then no term occurs on either side.

Finally, $\pi_m$ is a ring homomorphism with $\pi_m(e_n) = 0$ for $n > m$.
:::

The identities give each $p_n$ as an integer polynomial in the $e_k$. We start from $p_1 = e_1$ and solve the second identity for $p_n$.

::: example ex:symf-p4 (The fourth power sum) {lean="none: a worked example"}
The second identity for $n = 2, 3, 4$ gives

$$ p_2 = e_1 p_1 - 2 e_2 , \quad p_3 = e_1 p_2 - e_2 p_1 + 3 e_3 , \quad p_4 = e_1 p_3 - e_2 p_2 + e_3 p_1 - 4 e_4 . $$

Substitute step by step: $p_2 = e_1^2 - 2 e_2$, then $p_3 = e_1^3 - 3 e_1 e_2 + 3 e_3$, and

$$ p_4 = e_1^4 - 4 e_1^2 e_2 + 2 e_2^2 + 4 e_1 e_3 - 4 e_4 . $$

As a test, put $x_1 = x_2 = 1$ and all other variables $0$. Then $e_1 = 2$, $e_2 = 1$, $e_3 = e_4 = 0$, and the right side is $16 - 16 + 2 = 2 = p_4(1, 1)$.
:::

In three variables, the second identity for $n \ge 4$ has only the terms with $k \ge n - 3$. It says $p_n = e_1 p_{n-1} - e_2 p_{n-2} + e_3 p_{n-3}$. For the roots of $x^3 - x - 1$ we have $e_1 = 0$, $e_2 = -1$ and $e_3 = 1$. So $p_n = p_{n-2} + p_{n-3}$, the recursion of the opening. The starting values come from @ex:symf-p4: $p_1 = 0$, $p_2 = 2$ and $p_3 = 3$.

## Three expansions

Let $\lambda$ have $m_i$ parts equal to $i$. We use the numbers $z_\lambda = \prod_i i^{m_i} m_i!$ and $\varepsilon_\lambda = (-1)^{\lvert \lambda \rvert - \ell(\lambda)}$. By @lem:pol-cycle-type-count, $n!/z_\lambda$ is the number of permutations of $\{1, \dots, n\}$ with cycle type $\lambda$. The sign of such a permutation is $\varepsilon_\lambda$, since a cycle of length $i$ has the sign $(-1)^{i-1}$.

::: proposition prop:symf-power-expansions (Power sum expansions) {lean="none: no ring of symmetric functions in Mathlib"}
The $p_\lambda$ with $\lambda \vdash n$ form a basis of the vector space $\Lambda_{\mathbb{Q}}^n$ over $\mathbb{Q}$, so $\Lambda_{\mathbb{Q}} = \mathbb{Q}[p_1, p_2, \dots]$, and the $p_k$ are algebraically independent. Moreover

$$ h_n = \sum_{\lambda \vdash n} \frac{p_\lambda}{z_\lambda} , \qquad e_n = \sum_{\lambda \vdash n} \varepsilon_\lambda \frac{p_\lambda}{z_\lambda} , \qquad \omega(p_\lambda) = \varepsilon_\lambda \, p_\lambda . $$ {#eq:symf-power-expansions}
:::

::: proof
Generation. By induction on $n$, the second identity of @eq:symf-newton gives $e_n$ as a polynomial in $p_1, \dots, p_n$ with rational coefficients; here we divide by $n$, which is allowed in $\Lambda_{\mathbb{Q}}$. Each element of $\Lambda_{\mathbb{Q}}^n$ is a rational combination of the $m_\lambda$, so it is a polynomial in the $e_k$ by @thm:symf-fundamental. So the $p_\lambda$ with $\lambda \vdash n$ span $\Lambda_{\mathbb{Q}}^n$. There are $p(n)$ of them, and the dimension is $p(n)$, so they are a basis. Independence of the $p_k$ follows as in Step 3 of the proof of @thm:symf-fundamental.

The formula for $h_n$. Let $c_n = \sum_{\lambda \vdash n} p_\lambda / z_\lambda$ and $c_0 = 1$. Then $n! \, c_n = \sum_{\sigma} p_{\lambda(\sigma)}$ over all permutations $\sigma$ of $\{1, \dots, n\}$, where $\lambda(\sigma)$ is the cycle type. Sort the permutations by the length $k$ of the cycle that contains $n$. There are $(n-1)!/(n-k)!$ ways to choose this cycle: we list the $k - 1$ elements after $n$ in it. The other $n - k$ elements carry any permutation. So

$$ n! \, c_n = \sum_{k=1}^{n} \frac{(n-1)!}{(n-k)!} \, p_k \, (n-k)! \, c_{n-k} , \quad \text{that is,} \quad n c_n = \sum_{k=1}^{n} p_k c_{n-k} . $$

The $h_n$ satisfy the same recursion by @eq:symf-newton, with $h_0 = c_0$. So $c_n = h_n$ for all $n$.

The map $\omega$. Apply $\omega$ to the first identity of @eq:symf-newton. By @thm:symf-omega, $n e_n = \sum_{k} \omega(p_k) e_{n-k}$. Assume that $\omega(p_k) = (-1)^{k-1} p_k$ for $k < n$. Subtract the second identity: all terms cancel except $\omega(p_n) - (-1)^{n-1} p_n = 0$. So $\omega(p_\lambda) = \prod_i (-1)^{\lambda_i - 1} p_\lambda = \varepsilon_\lambda p_\lambda$. Apply $\omega$ to the formula for $h_n$ to get the formula for $e_n$.
:::

The formula for $h_n$ is the cycle index of the symmetric group. D2 writes it as $Z(S_n) = \sum_m p_1^{m_1} p_2^{m_2} \cdots / z_m$ in @eq:pol-symmetric, where $p_k$ are variables and $m$ is a vector of cycle counts (@def:pol-cycle-index). Here the vector $m$ is the partition $\lambda$ with $m_i$ parts $i$, and $z_m = z_\lambda$. So $h_n$ is $Z(S_n)$ with the power sums put in for the variables. @thm:pol-symmetric-cycle-index then reads $H(t) = \exp \sum_{k \ge 1} p_k t^k / k$. For $n = 2$, we get $h_2 = (p_1^2 + p_2)/2$ and $e_2 = (p_1^2 - p_2)/2$.

The coefficients $1/z_\lambda$ are not integers, and this is necessary. The $p_\lambda$ are not a basis of $\Lambda^n$ over $\mathbb{Z}$ for $n \ge 2$. The expansion of $h_n$ in the basis $p_\lambda$ of $\Lambda_{\mathbb{Q}}^n$ is unique, and its coefficient at $p_1^n$ is $1/n!$. For example $h_2 = (p_1^2 + p_2)/2$.

## Divisibility by a prime

For $f \in \Lambda$ write $f(x^q)$ for the series that we get when we replace each $x_i$ by $x_i^q$. It is again symmetric, of bounded degree, so $f(x^q) \in \Lambda$. For example $p_1(x^q) = p_q$.

::: proposition prop:symf-prime (Powers modulo a prime) {lean="none: no ring of symmetric functions in Mathlib"}
Let $q$ be a prime and $f \in \Lambda$. Then $f^q - f(x^q) \in q \Lambda$.
:::

::: proof
Let $g = f^q - f(x^q)$. Then $g \in \Lambda$. We show that each coefficient of $g$ is divisible by $q$. Then $g / q$ has integer coefficients, bounded degree and the same symmetry, so $g / q \in \Lambda$.

Take a monomial $x^\alpha$, and choose $n$ so large that $x^\alpha$ uses only $x_1, \dots, x_n$. The truncation $\pi_n$ keeps the coefficient of $x^\alpha$. Since $f$ has bounded degree, $F = \pi_n(f)$ is a polynomial, a finite sum $\sum_\beta c_\beta x^\beta$. By the multinomial theorem, $F^q$ is the sum over all ways to choose $q$ terms with repetition, with multinomial coefficients $q!/(k_1! k_2! \cdots)$. If no $k_j$ equals $q$, every $k_j$ is less than $q$, and $q$ divides this coefficient, since $q$ divides $q!$ but not the denominator. So $F^q \equiv \sum_\beta c_\beta^q x^{q\beta}$ modulo $q$. Now $c^q \equiv c$ for every integer $c$: for $c \ge 1$ this is [[fermat-little-theorem|Fermat's little theorem]] (@cor:pol-fermat), and each integer is congruent modulo $q$ to a positive one. So $c_\beta^q \equiv c_\beta$ and $F^q \equiv F(x_1^q, \dots, x_n^q)$. This is $\pi_n(g) \equiv 0$ modulo $q$, coefficient by coefficient.
:::

Now take $f = p_1$, so $p_1^q - p_q = q g$ with $g \in \Lambda$. Put in the roots $a, b, c$ of $x^3 - x - 1$. By @sec:symf-elementary, $\pi_3(g)$ takes an integer value $G$ there. So $p_1(a, b, c)^q - p_q(a, b, c) = qG$. Here we use $p_1(a, b, c) = 0$: it gives $p_q(a, b, c) = -qG$, and $q$ divides $p_q$. @exr:symf-fermat-roots treats every monic integer polynomial.

::: example ex:symf-271441 (A composite number that passes) {lean="none: a computation by a program"}
The converse fails: $k \mid p_k$ does not force $k$ to be prime. A search over all $k < 271441$, with $p_k$ computed modulo $k$, finds no composite $k$ with $k \mid p_k$. But $k = 271441 = 521^2$ passes. The number $p_{271441}$ has $33150$ digits. The matrix $A$ with the rows $(0, 1, 1)$, $(1, 0, 0)$ and $(0, 1, 0)$ has the characteristic polynomial $x^3 - x - 1$, so its eigenvalues are $a, b, c$, and $p_k$ is the trace of $A^k$. The package `symfun` computes $A^k$ by repeated squaring, with exact integers, or modulo `mod` if this number is given:

```go file=examples/D6/symfun/roots.go region=perrin
for ; n > 0; n >>= 1 {
    if n&1 == 1 {
        R = mul3(R, A, mod)
    }
    A = mul3(A, A, mod)
}
t := new(big.Int).Add(R[0][0], R[1][1])
t.Add(t, R[2][2])
```

The test of the package computes $p_{271441}$ without a modulus and checks that $271441$ divides it.
:::

::: check chk:symf-power-sums
1. Write $p_3$ in the $h_k$, using the first identity of @eq:symf-newton.
2. Compute $z_\lambda$ for the partitions of $3$, and check that $\sum_{\lambda \vdash 3} 1/z_\lambda = 1$.
3. For the roots of $x^2 - x - 1$, find $p_5$ modulo $5$ by @prop:symf-prime, and compare with the Lucas number $11$.
:::
