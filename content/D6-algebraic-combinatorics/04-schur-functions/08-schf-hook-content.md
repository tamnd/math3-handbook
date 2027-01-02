---
title: Hooks and contents
---

Now we put $x_i = q^{i-1}$ for $i = 1, \dots, n$. The polynomial $s_\lambda(1, q, \dots, q^{n-1})$ counts the tableaux of shape $\lambda$ with entries at most $n$ by the sum of their entries. A tableau $T$ gives $q^{\sum (T(c) - 1)}$, where $T(c)$ is the entry in the cell $c$. We write the $q$-integers of D2 (@def:qan-q-integer) as $[m] = [m]_q$, and for $m < 0$ we put $[m] = 0$. The content of the cell $c = (i, j)$ is $\operatorname{ct}(c) = j - i$. Its hook length $h(c)$ is given by @eq:ptab-hook, and we put $n(\lambda) = \sum_i (i - 1) \lambda_i$.

Take $\lambda = (2, 1)$ and $n = 3$. The eight tableaux of @sec:schf-opening have the entry sums $4, 5, 5, 6, 6, 7, 7, 8$. With the shift by $\lvert \lambda \rvert = 3$ this gives

$$ s_{21}(1, q, q^2) = q + 2q^2 + 2q^3 + 2q^4 + q^5 = q (1 + q)^2 (1 + q^2) = q \, [4] \, [2] . $$

The cells $(1, 1)$, $(1, 2)$ and $(2, 1)$ have the hook lengths $3, 1, 1$ and the contents $0, 1, -1$. So $n + \operatorname{ct}(c)$ takes the values $3, 4, 2$, and with $n(\lambda) = 1$

$$ q^{n(\lambda)} \prod_{c \in \lambda} \frac{[n + \operatorname{ct}(c)]}{[h(c)]} = q \, \frac{[3] \, [4] \, [2]}{[3] \, [1] \, [1]} = q \, [4] \, [2] . $$

The theorem of this section, the **hook-content formula**, says that this happens for every $\lambda$ and $n$. Its heart is a lemma on one row of hooks.

::: lemma lem:schf-row-hooks (The hooks of one row) {lean="none: a statement on hook lengths of Young diagrams, not in Mathlib"}
Let $\ell(\lambda) \le n$, and put $l_k = \lambda_k + n - k$ for $k = 1, \dots, n$. Fix $i \le n$. Then the $\lambda_i$ hook lengths $h(i, j)$ with $1 \le j \le \lambda_i$, together with the $n - i$ numbers $l_i - l_k$ with $i < k \le n$, are the numbers $1, 2, \dots, l_i$, each once.
:::

::: proof
There are $\lambda_i + n - i = l_i$ numbers. So it is enough to show that they lie in $\{1, \dots, l_i\}$ and that they are distinct. Recall $h(i, j) = (\lambda_i - j) + (\lambda'_j - i) + 1$.

The range. We have $h(i, j) \ge 1$, and $h(i, j) \le (\lambda_i - 1) + (n - i) + 1 = l_i$, since $j \ge 1$ and $\lambda'_j \le \ell(\lambda) \le n$. Next, $l_i - l_k = (\lambda_i - \lambda_k) + (k - i) \ge 1$ for $k > i$. Also $l_i - l_k \le l_i$, since $l_k \ge 0$.

Distinct. The numbers $l_k$ decrease strictly in $k$, so the $l_i - l_k$ are distinct. The hooks $h(i, j)$ decrease strictly in $j$, because $\lambda_i - j$ decreases strictly and $\lambda'_j$ decreases weakly. It remains to show $h(i, j) \ne l_i - l_k$. Fix $j \le \lambda_i$ and let $m = \lambda'_j$, the length of column $j$. Then $m \ge i$.

1. Let $i < k \le m$. The cell $(k, j)$ lies in $\lambda$, so $\lambda_k \ge j$. Then $l_i - l_k = \lambda_i - \lambda_k + k - i \le \lambda_i - j + m - i < h(i, j)$.
2. Let $k > m$. The cell $(k, j)$ is not in $\lambda$, so $\lambda_k \le j - 1$. Then $l_i - l_k \ge \lambda_i - (j - 1) + (m + 1) - i = h(i, j) + 1$.

So no $l_i - l_k$ equals $h(i, j)$.
:::

For $\lambda = (4, 3, 1)$ and $n = 3$ we have $l = (6, 4, 1)$. Row $1$ has the hooks $6, 4, 3, 1$, and $l_1 - l_2 = 2$ and $l_1 - l_3 = 5$ fill the gaps in $1, \dots, 6$. Row $2$ has the hooks $4, 2, 1$, and $l_2 - l_3 = 3$ fills the gap in $1, \dots, 4$. Row $3$ has the hook $1$. @fig:schf-hooks shows the hooks and the contents of this shape. Our test program checked the lemma for all $n \le 7$ and $\lvert \lambda \rvert \le 11$.

::: figure fig:schf-hooks {fig=d6-schf-hooks width=0.8}
The shape $(4, 3, 1)$ twice. Left: each cell shows its content $j - i$, from $-2$ to $3$. Right: each cell shows its hook length. The first row has the hooks $6, 4, 3, 1$, the second row $4, 2, 1$, and the third row $1$.
:::

::: theorem thm:schf-hook-content (The hook-content formula) {lean="none: rests on Schur polynomials and q-integers, not in Mathlib"}
Let $n \ge 1$ and let $\lambda$ be a partition. In $\mathbb{Z}[q]$,

$$ s_\lambda(1, q, \dots, q^{n-1}) \prod_{c \in \lambda} [h(c)] = q^{n(\lambda)} \prod_{c \in \lambda} [n + \operatorname{ct}(c)] . $$ {#eq:schf-hook-content}

So $s_\lambda(1, q, \dots, q^{n-1}) = q^{n(\lambda)} \prod_{c \in \lambda} [n + \operatorname{ct}(c)]/[h(c)]$. For $\ell(\lambda) > n$ both sides are $0$.
:::

::: proof
The plan of the proof has four steps:

1. Evaluate the alternants at $1, q, \dots, q^{n-1}$ as Vandermonde determinants.
2. Use @lem:schf-row-hooks to write $\prod_{i<k} [l_i - l_k]$ with $q$-factorials and hooks.
3. Combine the two steps for $\lambda$ and for the empty shape.
4. Treat $\ell(\lambda) > n$.

Step 1. Let $\ell(\lambda) \le n$ and $l = \lambda + \delta$, so $l_k = \lambda_k + n - k$. By @thm:schf-bialternant, $s_\lambda \, a_\delta = a_l$ is an identity of polynomials, so we may put $x_i = q^{i-1}$. For $\alpha \in \mathbb{N}^n$ the matrix of $a_\alpha(1, q, \dots, q^{n-1})$ has the entries $(q^{\alpha_j})^{i-1}$. By @eq:invol-vandermonde and @prop:det-transpose,

$$ a_\alpha(1, q, \dots, q^{n-1}) = \prod_{1 \le i < k \le n} (q^{\alpha_k} - q^{\alpha_i}) = \prod_{1 \le i < k \le n} q^{\alpha_k} (1 - q) \, [\alpha_i - \alpha_k] $$

if $\alpha$ is strictly decreasing. Here we used $q^{\alpha_k} - q^{\alpha_i} = q^{\alpha_k} (1 - q^{\alpha_i - \alpha_k})$. For $\alpha = l$ the power of $q$ is $\sum_k (k - 1) l_k = n(\lambda) + \sum_k (k - 1)(n - k)$. For $\alpha = \delta$ it is $\sum_k (k - 1)(n - k)$. Both have the factor $(1 - q)^{\binom{n}{2}}$. We cancel the common factors, since $\mathbb{Z}[q]$ is a domain, and get

$$ s_\lambda(1, q, \dots, q^{n-1}) \prod_{i < k} [k - i] = q^{n(\lambda)} \prod_{i < k} [l_i - l_k] . $$ {#eq:schf-hook-step}

Step 2. By @lem:schf-row-hooks, the product of $[h(i, j)]$ over row $i$, times the product of $[l_i - l_k]$ over $k > i$, is $[1] [2] \cdots [l_i] = [l_i]!$ (@def:qan-q-factorial). Multiply over $i = 1, \dots, n$:

$$ \prod_{c \in \lambda} [h(c)] \prod_{i < k} [l_i - l_k] = \prod_{i=1}^{n} [l_i]! . $$

Step 3. For the empty shape, $l_i = n - i$ and there are no hooks, so $\prod_{i < k} [k - i] = \prod_i [n - i]!$. Multiply @eq:schf-hook-step by $\prod_c [h(c)]$ and use step 2 on both sides:

$$ s_\lambda(1, q, \dots, q^{n-1}) \prod_{c \in \lambda} [h(c)] \prod_{i=1}^{n} [n - i]! = q^{n(\lambda)} \prod_{i=1}^{n} [l_i]! . $$

Now $[l_i]! = [n - i]! \cdot [n - i + 1] \cdots [n - i + \lambda_i]$, and the factor $[n - i + j]$ belongs to the cell $(i, j)$ with $n + \operatorname{ct}(c) = n - i + j$. Cancel the nonzero factor $\prod_i [n - i]!$, and @eq:schf-hook-content follows.

Step 4. Let $\ell(\lambda) > n$. Then $s_\lambda(x_1, \dots, x_n) = 0$ by @lem:schf-first-column. The cell $(n + 1, 1)$ lies in $\lambda$ and has the content $-n$, so the factor $[n + \operatorname{ct}(c)] = [0] = 0$ occurs on the right.
:::

The package checks the formula against the count of tableaux. It forms both sides as polynomials in $q$.

```go file=examples/D6/schur/hooks.go region=hook-content
num := make(QPoly, lam.N()+1)
num[lam.N()] = 1
den := QPoly{1}
for i := 1; i <= len(lam); i++ {
    for j := 1; j <= lam.Part(i); j++ {
        num = num.Mul(QInt(n + j - i)) // the content of (i, j) is j - i
        den = den.Mul(QInt(lam.Hook(i, j)))
    }
}
q, ok := num.Div(den)
```

::: corollary cor:schf-stable-hook (Two specializations) {lean="none: rests on the hook-content formula"}
Let $\lambda$ be a partition.

1. For each $n \ge 1$, the number of tableaux of shape $\lambda$ with entries at most $n$ is
$$ s_\lambda(1^n) = \prod_{c \in \lambda} \frac{n + \operatorname{ct}(c)}{h(c)} . $$ {#eq:schf-hook-content-one}
2. In $\mathbb{Z}[\![q]\!]$,
$$ s_\lambda(1, q, q^2, \dots) = \frac{q^{n(\lambda)}}{\prod_{c \in \lambda} (1 - q^{h(c)})} . $$ {#eq:schf-stable-hook}
:::

::: proof
1. Put $q = 1$ in the polynomial identity @eq:schf-hook-content. Then $s_\lambda(1^n)$ is the number of tableaux, since each tableau gives the monomial $1$. If $\ell(\lambda) \le n$, every $n + \operatorname{ct}(c)$ is at least $1$, and $[m]$ becomes $m$ for $m \ge 0$. If $\ell(\lambda) > n$, both sides of @eq:schf-hook-content-one are $0$, because the cell $(n + 1, 1)$ gives the factor $n + \operatorname{ct}(c) = 0$.
2. Let $n \ge \ell(\lambda)$. Every content is at least $1 - \ell(\lambda)$, so every $n + \operatorname{ct}(c)$ is at least $M = n + 1 - \ell(\lambda) \ge 1$. Multiply both sides of @eq:schf-hook-content by $(1 - q)^{\lvert \lambda \rvert}$. Since $(1 - q) [m] = 1 - q^m$ for $m \ge 0$, we get
$$ s_\lambda(1, q, \dots, q^{n-1}) \prod_{c \in \lambda} (1 - q^{h(c)}) = q^{n(\lambda)} \prod_{c \in \lambda} (1 - q^{n + \operatorname{ct}(c)}) . $$
The right side is $q^{n(\lambda)}$ modulo $q^M$. On the left, a monomial of $s_\lambda$ that contains some $x_i$ with $i > n$ becomes a power $q^e$ with $e \ge n$ in $s_\lambda(1, q, q^2, \dots)$ (@def:symf-principal). Such a monomial exists only for $\lambda \ne \varnothing$, and then $n \ge M$. So the left side agrees modulo $q^M$ with $s_\lambda(1, q, q^2, \dots) \prod_c (1 - q^{h(c)})$. Hence this series and $q^{n(\lambda)}$ have the same coefficients of $q^e$ for $e < M$. As $n$ grows, $M$ grows without bound, so they are equal. The product $\prod_c (1 - q^{h(c)})$ is a unit in $\mathbb{Z}[\![q]\!]$, and @eq:schf-stable-hook follows.
:::

For the staircase $\delta$, part 1 gives the count $2^{n(n-1)/2}$ of @sec:schf-bialternant in a second way, and @exr:schf-staircase asks for the details.

Part 1 gives the count of D2 (@thm:lgv-tableau-count) in the form of a product. The hook length formula of A8 (@thm:ytab-hook-length) is its exponential shadow. Indeed, let $d = \lvert \lambda \rvert$. By @eq:schf-kostka, $s_\lambda(1^n) = \sum_\mu K_{\lambda\mu} m_\mu(1^n)$. Here $m_\mu(1^n)$ counts the rearrangements of $\mu$ with $n$ entries, a polynomial in $n$ of degree $\ell(\mu)$. Only $\mu = (1^d)$ has the degree $d$, with $m_{(1^d)}(1^n) = \binom{n}{d}$ and $K_{\lambda, (1^d)} = f^\lambda$. So the leading coefficient of $s_\lambda(1^n)$ is $f^\lambda/d!$. In @eq:schf-hook-content-one the leading coefficient is $1/\prod_c h(c)$, and so $f^\lambda = d!/\prod_c h(c)$.

::: check chk:schf-hook-content
1. Compute $s_{(2,2)}(1^3)$ from @eq:schf-hook-content-one, and list the tableaux.
2. Find the hooks and contents of $(3, 1)$, and write $s_{31}(1, q, q^2)$ as a product of $q$-integers.
3. Why does the cell $(n + 1, 1)$ have the content $-n$?
:::
