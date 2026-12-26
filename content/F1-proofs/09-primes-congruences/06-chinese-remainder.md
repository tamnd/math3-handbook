---
title: The Chinese remainder theorem
---

A woman has a basket of eggs. When she takes them out three at a time, two are left. When she takes them out five at a time, three are left. How many eggs can there be? Try the numbers with remainder 3 modulo 5: 3, 8, 13, 18, and so on. Their remainders modulo 3 are 0, 2, 1, 0, and so on. So 8 eggs work, and so do $8 + 15 = 23$, $38$, and each number $\equiv 8 \pmod{15}$. The two conditions together say exactly one thing modulo 15.

## Two congruences at once

::: theorem thm:chinese-remainder (The Chinese remainder theorem)
Let $m, n \geq 1$ with $\gcd(m, n) = 1$, and let $a$ and $b$ be integers. Then there is an integer $x$ with
$$ x \equiv a \pmod{m} \quad \text{and} \quad x \equiv b \pmod{n} . $$
If $x'$ is another such integer, then $x' \equiv x \pmod{mn}$. So there is exactly one solution $x$ with $0 \leq x < mn$.
:::

::: proof
By Bézout's identity (@thm:bezout) there are integers $u$ and $v$ with $um + vn = 1$. Then $vn = 1 - um \equiv 1 \pmod{m}$ and $vn \equiv 0 \pmod{n}$. In the same way $um \equiv 0 \pmod{m}$ and $um \equiv 1 \pmod{n}$. Let
$$ x = a \cdot vn + b \cdot um . $$
Modulo $m$ this is $a \cdot 1 + b \cdot 0 = a$, and modulo $n$ it is $a \cdot 0 + b \cdot 1 = b$.

For uniqueness, let $x'$ be a second solution. Then $m \mid x' - x$ and $n \mid x' - x$. Since $\gcd(m, n) = 1$, also $mn \mid x' - x$ (@cor:div-coprime-product).
:::

::: lean thm:chinese-remainder
:::

This is the **Chinese remainder theorem**. Its name comes from the oldest known problem of this kind, in the Chinese book of Sunzi, written between the 3rd and the 5th century. For the eggs, $m = 3$ and $n = 5$, and $2 \cdot 3 + (-1) \cdot 5 = 1$, so $u = 2$ and $v = -1$. The proof gives
$$ x = 2 \cdot (-1) \cdot 5 + 3 \cdot 2 \cdot 3 = -10 + 18 = 8 . $$
@fig:crt-grid shows the whole picture for $m = 3$ and $n = 5$. Put each number from 0 to 14 in the row of its remainder modulo 3 and the column of its remainder modulo 5. Each cell gets exactly one number, which is what the theorem says.

::: figure fig:crt-grid {fig=f1-crt-grid width=0.55}
The numbers 0 to 14 in a grid, by their remainders modulo 3 (rows) and modulo 5 (columns). Going from $x$ to $x + 1$ moves one row down and one column right, and wraps round at the edges. The walk visits each of the 15 cells once. The cell in colour holds 8, the answer to the eggs problem.
:::

The proof is also an algorithm: run the extended Euclid algorithm to find $u$ and $v$, and then compute $x$. In Go:

```go file=examples/F1/crt/crt.go region=crt
// Solve returns the x with 0 <= x < m*n, x = a mod m and x = b mod n. The
// moduli must be coprime, with m, n >= 1; ok is false when gcd(m, n) != 1.
// With u*m + v*n = 1 from the extended algorithm, the number v*n is 1 mod m
// and 0 mod n, and u*m is 0 mod m and 1 mod n. So a*v*n + b*u*m works.
func Solve(a, m, b, n int64) (x int64, ok bool) {
    g, u, v := extendedGCD(m, n)
    if g != 1 {
        return 0, false
    }
    x = mod(a*v, m)*n + mod(b*u, n)*m
    return x % (m * n), true
}
```

The theorem extends to more than two congruences, by induction on their number.

::: corollary cor:pc-crt-many (Several congruences)
Let $n_1, \dots, n_k \geq 1$ be pairwise coprime, which means that $\gcd(n_i, n_j) = 1$ for $i \neq j$. Then for any integers $a_1, \dots, a_k$ the congruences $x \equiv a_i \pmod{n_i}$ have a common solution, and it is unique modulo $n_1 n_2 \cdots n_k$.
:::

::: proof
By induction on $k$. The case $k = 1$ is clear. For $k \geq 2$, the induction hypothesis gives a solution $y$ of the first $k - 1$ congruences, unique modulo $N = n_1 \cdots n_{k-1}$. So $x$ solves all $k$ congruences exactly when $x \equiv y \pmod{N}$ and $x \equiv a_k \pmod{n_k}$. Each prime factor of $N$ divides some $n_i$ with $i < k$, so it does not divide $n_k$. Thus $\gcd(N, n_k) = 1$, and @thm:chinese-remainder gives a solution, unique modulo $N n_k$.
:::

::: lean cor:pc-crt-many
:::

::: example ex:pc-sunzi (The problem of Sunzi)
Sunzi asks for a number with remainder 2 on division by 3, remainder 3 on division by 5, and remainder 2 on division by 7. The first two conditions give $x \equiv 8 \pmod{15}$, as for the eggs. Now try $8, 23, 38, \dots$ modulo 7: $8 \equiv 1$ and $23 \equiv 2$. So $x \equiv 23 \pmod{105}$, and 23 is the answer that Sunzi gives.
:::

## Euler's phi function again

The theorem makes $\varphi$ easy to compute. In @fig:crt-grid, a number $x$ is coprime to 15 exactly when it is coprime to 3 and to 5. That is, when its row is not row 0 and its column is not column 0. There are $2 \cdot 4 = 8$ such cells, so $\varphi(15) = 8 = \varphi(3) \varphi(5)$.

::: proposition prop:pc-phi-multiplicative (Phi of a product)
If $\gcd(m, n) = 1$, then $\varphi(mn) = \varphi(m) \varphi(n)$.
:::

::: proof
Send each $x$ with $0 \leq x < mn$ to the pair $(x \bmod m, x \bmod n)$. By @thm:chinese-remainder this is a bijection onto the pairs $(r, s)$ with $0 \leq r < m$ and $0 \leq s < n$. A number $x$ is coprime to $mn$ if and only if it is coprime to $m$ and to $n$, because a prime divides $mn$ exactly when it divides $m$ or $n$ (@thm:euclid-lemma). Also $\gcd(x, m) = \gcd(x \bmod m, m)$ (@lem:gcd-step). So the bijection sends the $x$ coprime to $mn$ exactly onto the pairs with $r$ coprime to $m$ and $s$ coprime to $n$. There are $\varphi(m) \varphi(n)$ such pairs.
:::

::: lean prop:pc-phi-multiplicative
:::

For a prime power $p^k$, the numbers from 1 to $p^k$ that are not coprime to $p^k$ are the multiples of $p$, and there are $p^{k-1}$ of them. So $\varphi(p^k) = p^k - p^{k-1}$. With the proposition you can compute $\varphi(n)$ from the factorization of $n$. For example $\varphi(100) = \varphi(4) \varphi(25) = 2 \cdot 20 = 40$. For two different primes $p$ and $q$,
$$ \varphi(pq) = (p - 1)(q - 1) . $$
This case is the base of the next section.

::: pitfall pit:pc-crt-coprime
The theorem needs coprime moduli. The congruences $x \equiv 1 \pmod{4}$ and $x \equiv 2 \pmod{6}$ have no common solution: the first makes $x$ odd and the second makes $x$ even. When a solution exists for moduli that are not coprime, it is unique only modulo the lcm, not modulo the product. Also $\varphi(mn) = \varphi(m) \varphi(n)$ fails without the condition: $\varphi(4) = 2$, but $\varphi(2) \varphi(2) = 1$.
:::

::: check chk:pc-crt
1. Solve $x \equiv 1 \pmod{4}$ and $x \equiv 2 \pmod{5}$.
2. Find the least positive $x$ that leaves remainder 1 on division by 2, 3, 4, 5 and 6, and is a multiple of 7.
3. Compute $\varphi(100)$ in a second way, by counting the numbers from 1 to 100 that are divisible by neither 2 nor 5.
:::
