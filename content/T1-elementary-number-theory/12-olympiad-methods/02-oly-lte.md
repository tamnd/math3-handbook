---
title: Lifting the exponent
---

How many factors 3 does $2^n + 1$ have for odd $n$? Write $2^n + 1 = 2^n - (-1)^n$. Here $3 = 2 - (-1)$, and the answer turns out to be $1 + v_3(n)$, where $v_p(m)$ is the exponent of $p$ in $m$ (@def:cheb-valuation). @fig:oly-lte checks this for $n \leq 40$. The general rule is the **lifting the exponent lemma**.

::: theorem thm:oly-lte (The lifting the exponent lemma)
Let $p$ be an odd prime, and let $a$ and $b$ be integers with $p \mid a - b$ and $p \nmid ab$. Then for every $n \geq 1$
$$
v_p(a^n - b^n) = v_p(a - b) + v_p(n) .
$$
:::

::: proof
Write $a^n - b^n = (a - b) S_n$ with $S_n = a^{n-1} + a^{n-2} b + \cdots + b^{n-1}$. We find $v_p(S_n)$ in two cases.

If $p \nmid n$: since $a \equiv b \pmod p$, each of the $n$ terms of $S_n$ is $\equiv b^{n-1}$, so $S_n \equiv n b^{n-1} \not\equiv 0 \pmod p$, and $v_p(S_n) = 0$.

If $n = p$: write $a = b + t$ with $p \mid t$. By the binomial theorem $a^j \equiv b^j + j t b^{j-1} \pmod{p^2}$, since the other terms contain $t^2$. Summing over the terms $a^j b^{p-1-j}$ of $S_p$ gives
$$
S_p \equiv p b^{p-1} + t b^{p-2} (0 + 1 + \cdots + (p - 1)) = p b^{p-1} + t b^{p-2} \cdot p \cdot \tfrac{p - 1}{2} \pmod{p^2} .
$$
As $p$ is odd, $\frac{p-1}{2}$ is an integer, so the last term is a multiple of $pt$ and of $p^2$. Hence $S_p \equiv p b^{p-1} \pmod{p^2}$ and $v_p(S_p) = 1$.

So $v_p(a^n - b^n) = v_p(a - b)$ if $p \nmid n$, and $v_p(a^p - b^p) = v_p(a - b) + 1$. In general write $n = p^k m$ with $p \nmid m$. The pair $a^{p^j}, b^{p^j}$ satisfies the hypotheses again, so applying the case $n = p$ for $j = 0, \dots, k - 1$ and then the case $p \nmid m$ adds $k = v_p(n)$ to $v_p(a - b)$.
:::

::: lean thm:oly-lte
:::

::: figure fig:oly-lte {fig=t1-oly-lte width=0.85}
The bars are $v_3(2^n - (-1)^n)$ for $n = 1, \dots, 40$, computed from the integers. The dots are $1 + v_3(n)$, as the lemma predicts with $a = 2$, $b = -1$ and $v_3(a - b) = 1$. The bar at $n = 27$ reaches 4.
:::

The step $n = p$ is @prop:ord-lift-step in another form. For $p = 2$ it fails, since $3^2 - 1 = 8$ has three factors 2, not $v_2(3 - 1) + v_2(2) = 2$. The even case has an extra term.

::: theorem thm:oly-lte-two (The lemma for $p = 2$)
Let $a$ and $b$ be odd integers. If $n$ is odd, then $v_2(a^n - b^n) = v_2(a - b)$. If $n$ is even, then
$$
v_2(a^n - b^n) = v_2(a - b) + v_2(a + b) + v_2(n) - 1 .
$$
:::

::: lean thm:oly-lte-two
:::

The odd case follows as in the proof above, since $S_n$ is then a sum of $n$ odd terms. @exr:oly-lte-two proves the even case from the factorization $a^{2m} - b^{2m} = (a^m - b^m)(a^m + b^m)$. For example, $v_2(3^n - 1) = 1$ for odd $n$ and $v_2(3^n - 1) = v_2(n) + 2$ for even $n$.

## Using the lemma

The lemma turns a question about divisibility into a comparison of exponents. The number $R_n = 11\ldots1$ with $n$ digits 1 is $(10^n - 1)/9$. With $a = 10$, $b = 1$ and $v_3(10 - 1) = 2$ the lemma gives $v_3(10^n - 1) = 2 + v_3(n)$, so $v_3(R_n) = v_3(n)$. Hence $3^k \mid R_n$ exactly when $3^k \mid n$. For example $R_9 = 111111111 = 3^2 \cdot 37 \cdot 333667$.

The lemma also gives orders modulo prime powers. Let $p$ be odd, $p \nmid a$, let $d$ be the order of $a$ modulo $p$, and let $s = v_p(a^d - 1)$. A power $a^n$ with $p^k \mid a^n - 1$ needs $d \mid n$, and then $v_p(a^n - 1) = s + v_p(n/d)$. So for $k \geq s$ the order of $a$ modulo $p^k$ is $d p^{k-s}$. For $a = 2$ and $p = 3$ we have $d = 2$ and $s = v_3(3) = 1$, so 2 has order $2 \cdot 3^{k-1} = \varphi(3^k)$ and is a primitive root modulo every power of 3.

The Go function below compares both sides of the lemma for all small cases, as in @alg:oly-lte-check. The test runs it for $p \leq 11$, $|a|, |b| \leq 20$ and $n \leq 30$, which is 26280 cases, and for $p = 2$ with the form of @thm:oly-lte-two.

::: algorithm alg:oly-lte-check (Checking the lemma)
1. given ranges for $a$, $b$, $n$ and the odd prime $p$
2. for each $a$, $b$ with $p \mid a - b$ and $p \nmid ab$, and each $n$
3. | compute $v_p(a^n - b^n)$ by dividing by $p$ while possible
4. | if it differs from $v_p(a - b) + v_p(n)$, report $(a, b, n, p)$
:::

```go file=examples/T1/olympiad/olympiad.go region=lte-check
// LTE compares the two sides of the lifting the exponent lemma for an odd
// prime p with p | a - b and p ∤ ab: it returns v_p(a^n - b^n) and
// v_p(a - b) + v_p(n). The lemma says that they are equal.
func LTE(a, b int64, n int, p int64) (left, right int) {
    left = V(diff(a, b, n), p)
    right = V(big.NewInt(a-b), p) + V(big.NewInt(int64(n)), p)
    return left, right
}

// LTETwo does the same for p = 2, with a and b odd and n even: the right
// side is v_2(a - b) + v_2(a + b) + v_2(n) - 1.
func LTETwo(a, b int64, n int) (left, right int) {
    left = V(diff(a, b, n), 2)
    right = V(big.NewInt(a-b), 2) + V(big.NewInt(a+b), 2) + V(big.NewInt(int64(n)), 2) - 1
    return left, right
}
```

::: check chk:oly-lte
1. Find $v_7(8^{49} - 1)$ and $v_5(6^{100} - 1)$.
2. Find $v_2(5^{12} - 1)$ by @thm:oly-lte-two, and check it by factoring $5^{12} - 1 = 244140624$.
3. Why does @thm:oly-lte need $p \nmid ab$? Try $p = 3$, $a = 6$, $b = 3$, $n = 3$.
:::
