---
title: Plethysm
---

The function $h_2$ adds all products of two variables. What do we get if the variables are themselves the monomials of $h_2$? This section defines such a composition of two symmetric functions. Chapter 3 and later chapters quote its rules.

Take the ten monomials $x_i x_j$ with $i \le j \le 4$ as new variables $y_1, \dots, y_{10}$. Then $h_2(y_1, \dots, y_{10})$ is the sum of all products $y_a y_b$ with $a \le b$. Each such product is a monomial of degree $4$ in the $x_i$. For example $x_1 x_2 x_3 x_4$ arises in three ways, shown in @fig:symf-plethysm.

::: figure fig:symf-plethysm {fig=d6-symf-plethysm width=0.7}
The ten monomials $x_i x_j$ with $i \le j \le 4$. The four squares stand in the top row. The six products of two different variables stand below them, and the three vertical lines join the three pairs with the product $x_1 x_2 x_3 x_4$: $x_1 x_2 \cdot x_3 x_4$, $x_1 x_3 \cdot x_2 x_4$ and $x_1 x_4 \cdot x_2 x_3$.
:::

## The definition

For $g \in \Lambda_{\mathbb{Q}}$ and $k \ge 1$, let $p_k[g] = g(x_1^k, x_2^k, \dots)$, the series that we get when we replace each variable $x_i$ by $x_i^k$. It is symmetric and of degree at most $k$ times the degree of $g$, so $p_k[g] \in \Lambda_{\mathbb{Q}}$.

::: definition def:symf-plethysm (Plethysm) {lean="none: no ring of symmetric functions in Mathlib"}
Let $g \in \Lambda_{\mathbb{Q}}$. The **plethysm** $f \mapsto f[g]$ is the unique ring homomorphism $\Lambda_{\mathbb{Q}} \to \Lambda_{\mathbb{Q}}$ with $c[g] = c$ for $c \in \mathbb{Q}$ and $p_k[g] = g(x_1^k, x_2^k, \dots)$ for $k \ge 1$.
:::

The homomorphism exists and is unique because the $p_k$ are free generators of $\Lambda_{\mathbb{Q}}$ (@prop:symf-power-expansions). In the basis $p_\lambda$, we compute $f[g]$ as follows: write $f = \sum_\lambda a_\lambda p_\lambda$, and replace each $p_k$ by $p_k[g]$.

The rule $p_k[g] = g(x_1^k, x_2^k, \dots)$ raises the variables to the power $k$, but not the coefficients. So $p_k[c] = c$ for a constant $c$, and $p_k[-g] = -p_k[g]$. For example, $p_k[3] = 3$ and $p_k[p_m] = p_{km}$. Also $f[p_1] = f$ for every $f$.

::: example ex:symf-minus-p1 (A minus sign) {lean="none: a worked example"}
By @eq:symf-power-expansions, $h_2 = (p_1^2 + p_2)/2$. Then $h_2[-p_1] = ((-p_1)^2 + (-p_2))/2 = (p_1^2 - p_2)/2 = e_2$. In contrast, the substitution $x_i \mapsto -x_i$ gives $h_2(-x_1, -x_2, \dots) = h_2$, since $h_2$ is homogeneous of degree $2$. So $f[-p_1]$ is not $f(-x_1, -x_2, \dots)$. On the other side, $h_3[4] = \tfrac16 (4^3 + 3 \cdot 4 \cdot 4 + 2 \cdot 4) = 20$, and $20$ is the number of monomials of degree $3$ in four variables.
:::

## The rules

Let $y_1, y_2, \dots$ be a finite or infinite list of monomials in the $x_i$, with repetitions allowed and with the coefficient $1$. Assume that each monomial, $1$ included, occurs only finitely often in the list, and that the degrees are bounded. Then $g = y_1 + y_2 + \cdots$ is a series in $P$. For $f \in \Lambda_{\mathbb{Q}}$ of degree at most $d$, the substitution $f(y_1, y_2, \dots)$ makes sense. A monomial $x^\gamma$ is a product $y^\alpha$ with $\lvert \alpha \rvert \le d$ in finitely many ways, because only finitely many $y_j$ divide $x^\gamma$.

::: proposition prop:symf-plethysm (Rules of plethysm) {lean="none: no ring of symmetric functions in Mathlib"}
Let $f, g, h, g_1, g_2 \in \Lambda_{\mathbb{Q}}$.

1. $(f[g])[h] = f[g[h]]$.
2. If $g = y_1 + y_2 + \cdots$ is a list of monomials as above, then $f[g] = f(y_1, y_2, \dots)$.
3. $h_n[g_1 + g_2] = \sum_{i=0}^{n} h_i[g_1] \, h_{n-i}[g_2]$ for all $n \ge 0$.
4. If $f$ is homogeneous of degree $d$, then $f[-g] = (-1)^d (\omega f)[g]$.
5. If $f, g \in \Lambda$, then $f[g] \in \Lambda$.
:::

::: proof
The plan of the proof has four steps:

1. Show that the power sums commute with everything, and deduce part 1.
2. Compare two ring homomorphisms on the $p_k$ for part 2.
3. Use Newton's identity for part 3 and $\omega$ for part 4.
4. Combine parts 2 to 4 with the basis $h_\lambda$ for part 5.

Step 1. The map $u \mapsto u(x_1^k, x_2^k, \dots)$ is a ring homomorphism of $\Lambda_{\mathbb{Q}}$, and so is $u \mapsto u[p_k]$. Both send $p_m$ to $p_{mk}$, so they agree: $u[p_k] = u(x_1^k, \dots) = p_k[u]$. Now fix $k$ and $h$, and compare $g \mapsto (p_k[g])[h]$ with $g \mapsto p_k[g[h]]$. Both are ring homomorphisms in $g$, since $p_k[g]$ is a ring homomorphism in $g$. At $g = p_m$ the first gives $p_{mk}[h] = h(x_1^{mk}, \dots)$. The second gives $p_k[h(x_1^m, \dots)] = h(x_1^{mk}, \dots)$. So $(p_k[g])[h] = p_k[g[h]]$ for all $g$. Finally both sides of part 1 are ring homomorphisms in $f$ that agree at each $p_k$.

Step 2. Substitution of the $y_j$ for the variables is a ring homomorphism from $\Lambda_{\mathbb{Q}}$ to $P_{\mathbb{Q}}$, since each coefficient of a product is a finite sum. It sends $p_k$ to $\sum_j y_j^k$. Since each $y_j$ is a monomial with coefficient $1$, $y_j^k$ is $y_j$ with each $x_i$ replaced by $x_i^k$. So $\sum_j y_j^k = g(x_1^k, \dots) = p_k[g]$. The two homomorphisms agree on generators, so they agree.

Step 3. Apply the homomorphism $u \mapsto u[g]$ to the first identity of @eq:symf-newton: $n h_n[g] = \sum_{k=1}^{n} p_k[g] h_{n-k}[g]$. Put $a_k = p_k[g_1]$ and $b_k = p_k[g_2]$, so that $p_k[g_1 + g_2] = a_k + b_k$. Let $C_n$ be the right side of part 3. Then

$$ \begin{aligned} n C_n &= \sum_{i} i \, h_i[g_1] h_{n-i}[g_2] + \sum_{i} h_i[g_1] (n-i) h_{n-i}[g_2] \\ &= \sum_{k \ge 1} a_k C_{n-k} + \sum_{k \ge 1} b_k C_{n-k} . \end{aligned} $$

So $C_n$ and $h_n[g_1 + g_2]$ satisfy the same recursion, with the same start $1$ at $n = 0$. Hence they are equal; we divide by $n$, which is allowed over $\mathbb{Q}$. For part 4, let $\theta(f) = (-1)^d \omega(f)$ on $\Lambda_{\mathbb{Q}}^d$, extended additively. It is a ring homomorphism, since $\omega$ keeps degrees. By @prop:symf-power-expansions, $\theta(p_k) = (-1)^k (-1)^{k-1} p_k = -p_k$. Both $f \mapsto f[-g]$ and $f \mapsto (\theta f)[g]$ are ring homomorphisms that send $p_k$ to $-p_k[g]$.

Step 4. Write $g = \sum_\lambda c_\lambda m_\lambda$ with integers $c_\lambda$. Let $g^+$ collect the terms with $c_\lambda > 0$, and $g^-$ the negatives of the terms with $c_\lambda < 0$. Then $g = g^+ - g^-$. Each of $g^+$ and $g^-$ is a list of monomials as above: $m_\lambda$ repeated $\lvert c_\lambda \rvert$ times, for finitely many $\lambda$. By @cor:symf-complete-generators, $f$ is an integer polynomial in the $h_n$, so we need only $h_n[g] \in \Lambda$. Parts 3 and 4, with $\omega(h_j) = e_j$, give

$$ h_n[g] = \sum_{i=0}^{n} (-1)^{n-i} \, h_i[g^+] \, e_{n-i}[g^-] . $$

By part 2, $h_i[g^+]$ and $e_j[g^-]$ are substitutions of monomials into series with integer coefficients. So their coefficients are integers, and $h_n[g] \in \Lambda$.
:::

::: example ex:symf-h2h2 (Ten monomials, two at a time) {lean="none: a worked example"}
By part 2, $h_2[h_2]$ is the sum of all products $y_a y_b$ with $a \le b$ of two monomials of $h_2$. By @prop:symf-truncation it is enough to work in four variables. The coefficient of $m_\mu$ is the number of ways to write $x^\mu$ as such a product. The monomial $x_1^4$ is $x_1^2 \cdot x_1^2$, and $x_1^3 x_2$ is $x_1^2 \cdot x_1 x_2$. Next $x_1^2 x_2^2$ is $x_1^2 \cdot x_2^2$ or $x_1 x_2 \cdot x_1 x_2$, and $x_1^2 x_2 x_3$ is $x_1^2 \cdot x_2 x_3$ or $x_1 x_2 \cdot x_1 x_3$. Last, @fig:symf-plethysm shows the three ways for $x_1 x_2 x_3 x_4$. So

$$ h_2[h_2] = m_4 + m_{31} + 2 m_{22} + 2 m_{211} + 3 m_{1111} . $$

The package `symfun` gets the same result in the basis $p_\lambda$. Its plethysm replaces each $p_k$ in $f$ by $p_k[g]$, that is, by $g$ with each $p_\mu$ replaced by $p_{k\mu}$:

```go file=examples/D6/symfun/symfun.go region=pleth
pk := map[int]Func{}
var s Func
for _, t := range f.t {
    prod := Const(big.NewRat(1, 1))
    for _, k := range t.part {
        if _, ok := pk[k]; !ok {
            var r Func
            for _, u := range g.t {
                ku := make(Partition, len(u.part))
                for i, a := range u.part {
                    ku[i] = k * a
                }
                r.add(ku, u.coeff)
            }
            pk[k] = r
        }
        prod = prod.Mul(pk[k])
    }
    s = s.Add(prod.Scale(t.coeff))
}
```
:::

::: check chk:symf-plethysm
1. Compute $p_2[h_2]$ and $h_2[p_2]$ in the basis $p_\lambda$. Are they equal?
2. Compute $e_2[2]$ and $e_2[-2]$.
3. Use part 3 of @prop:symf-plethysm to write $h_2[p_1 + p_1]$ in the $h_k$, and compare with $h_2(x_1, x_1, x_2, x_2, \dots)$.
:::
