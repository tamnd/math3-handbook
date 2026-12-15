---
title: Lifting to prime powers
---

By @prop:zn-root-count, the roots of $f$ modulo $n$ come from the roots modulo the prime powers $p^k$ in $n$. This section finds those from the roots modulo $p$, one power of $p$ at a time.

## One step up

Take $x^2 \equiv 2 \pmod 7$. Its roots are 3 and 4, since $9 = 7 + 2$ and $16 = 14 + 2$. A root modulo 49 must be a root modulo 7, so it has the form $3 + 7t$ or $4 + 7t$. Try $3 + 7t$:
$$ (3 + 7t)^2 - 2 = 7 + 42t + 49t^2 \equiv 7(1 + 6t) \pmod{49} . $$
This is 0 modulo 49 exactly when $1 + 6t \equiv 0 \pmod 7$, that is, $t \equiv 1$. So 10 is a root modulo 49, and indeed $100 - 2 = 98 = 2 \cdot 49$. The condition on $t$ was linear, and its coefficient 6 was the derivative $2x$ at $x = 3$. This happens in general.

For a polynomial $f(x) = \sum c_k x^k$ with integer coefficients, its derivative is $f'(x) = \sum k c_k x^{k-1}$, again with integer coefficients. The binomial theorem gives, for integers $a$ and $h$,
$$ f(a + h) = f(a) + h f'(a) + h^2 g(a, h) , $$
where $g$ is a polynomial in $a$ and $h$ with integer coefficients. No division is needed, so the formula holds modulo every $n$.

::: theorem thm:zn-hensel (Hensel lifting)
Let $p$ be a prime, let $f$ have integer coefficients, let $j \geq 1$, and let $f(a) \equiv 0 \pmod{p^j}$ with $p \nmid f'(a)$. Then among the $p$ classes $a + t p^j$ with $0 \leq t < p$, exactly one is a root of $f$ modulo $p^{j+1}$. It has
$$ t \equiv -\frac{f(a)}{p^j} \cdot f'(a)^{-1} \pmod p . $$
So each root $a$ modulo $p$ with $p \nmid f'(a)$ is congruent to exactly one root modulo $p^k$, for each $k \geq 1$.
:::

::: proof
Write $f(a) = c p^j$ and put $h = t p^j$. Since $2j \geq j + 1$, $p^{j+1}$ divides $h^2$, and the formula above gives
$$ f(a + t p^j) \equiv p^j (c + t f'(a)) \pmod{p^{j+1}} . $$
This is 0 exactly when $c + t f'(a) \equiv 0 \pmod p$. Since $f'(a)$ is a unit modulo $p$, @thm:zn-linear-congruence gives exactly one $t$ modulo $p$, the one in the statement. The new root $a + t p^j$ has $f'(a + t p^j) \equiv f'(a) \not\equiv 0 \pmod p$, so the step can be repeated from $j = 1$ up to $j = k - 1$. A root modulo $p^k$ that is congruent to $a$ modulo $p$ reduces to a root modulo each $p^j$ with $j < k$, so it is the one the steps produce.
:::

This step is **Hensel lifting**. A root $a$ with $p \nmid f'(a)$ is a simple root modulo $p$. The theorem says that a simple root lifts to exactly one root modulo each power of $p$. Its form for the $p$-adic numbers is called Hensel's lemma.

::: algorithm alg:zn-hensel (Lifting a simple root)
1. given $f$, a prime $p$, a root $a$ of $f$ modulo $p$ with $p \nmid f'(a)$, and $k \geq 1$
2. let $u$ be the inverse of $f'(a)$ modulo $p$, and let $q = p$
3. repeat $k - 1$ times
4. | let $c = f(a)/q$, computed modulo $p$
5. | replace $a$ with $a + q \cdot (-c u \bmod p)$, and $q$ with $qp$
6. return $a$, the root of $f$ modulo $p^k$ congruent to the given $a$ modulo $p$
:::

The algorithm keeps $u$ fixed, since $f'$ of the new root is $f'(a)$ modulo $p$. In the Go package, the inverse comes from `Inverse` of @sec:zn-computing, and `Eval` computes $f(a)$ modulo $pq$.

```go file=examples/T1/modarith/modarith.go region=hensel
    q := p // a is a root of f modulo q = p^j
    for j := 1; j < k; j++ {
        c := Eval(f, a, q*p) / q // f(a) ≡ c·q (mod pq)
        t := MulMod(p-c, u, p)   // t ≡ -c / f'(a) (mod p)
        a += t * q               // a root modulo pq
        q *= p
    }
    return a, true
```

::: example ex:zn-hensel-two (The square roots of 2 modulo $7^4$)
For $f(x) = x^2 - 2$ and $a = 3$, $f'(3) = 6 \equiv -1$, so $u = -1$ and $t \equiv c$. Step one: $c = 7/7 = 1$, so $a = 3 + 7 = 10$. Step two: $f(10) = 98 = 2 \cdot 49$, so $a = 10 + 2 \cdot 49 = 108$. Step three: $f(108) = 11662 = 34 \cdot 343$ and $34 \equiv 6$, so $a = 108 + 6 \cdot 343 = 2166$. Indeed $2166^2 - 2 = 1954 \cdot 2401$. In base 7 the roots read $(3)_7$, $(13)_7$, $(213)_7$ and $(6213)_7$: each step adds one digit on the left, as @fig:zn-hensel-tree shows.
:::

::: figure fig:zn-hensel-tree {fig=t1-zn-hensel-tree width=0.9}
The roots of $x^2 \equiv 2$ modulo $7$, $7^2$, $7^3$ and $7^4$, in base 7. Each root modulo $7^j$ has exactly one child modulo $7^{j+1}$, found by one new digit. The root 3 grows to 10, 108 and 2166, and the root 4 to 39, 235 and 235, whose new digit is 0. The two roots modulo $7^k$ add up to $7^k$.
:::

## When the derivative vanishes

If $p \mid f'(a)$, the proof shows $f(a + t p^j) \equiv f(a) \pmod{p^{j+1}}$ for every $t$. So either all $p$ classes $a + t p^j$ are roots modulo $p^{j+1}$, when $p^{j+1} \mid f(a)$, or none is. The roots may multiply or die out.

::: example ex:zn-hensel-singular (The square roots of 1 modulo 16)
For $f(x) = x^2 - 1$ and $p = 2$, $f'(x) = 2x$ is always even. Modulo 8 the roots are 1, 3, 5 and 7. Since $f(1) = 0$ and $f(7) = 48$ are multiples of 16, the roots 1 and 7 give $1, 9$ and $7, 15$ modulo 16. Since $f(3) = 8$ and $f(5) = 24$ are not, the roots 3 and 5 give nothing. So $x^2 \equiv 1 \pmod{16}$ again has four roots: 1, 7, 9 and 15.
:::

Now we can count the roots of $x^2 \equiv 1$. For an odd prime $p$ the roots $\pm 1$ are simple, since $f'(\pm 1) = \pm 2$, so there are two roots modulo each $p^k$. Modulo $2^k$ there are 1, 2 and 4 roots for $k = 1$, $k = 2$ and $k \geq 3$ (@exr:zn-square-roots-of-one). By @prop:zn-root-count, $N(n)$ is a power of 2, and @fig:zn-root-counts shows the values for $n \leq 100$.

::: figure fig:zn-root-counts {fig=t1-zn-root-counts width=0.95}
The number $N(n)$ of roots of $x^2 \equiv 1 \pmod n$ for $2 \leq n \leq 100$. Each odd prime power in $n$ doubles the count, and the power of 2 in $n$ multiplies it by 1, 2 or 4. The largest value, 8, occurs at 24, 40, 48, 56, 60, 72, 80, 84, 88 and 96.
:::

::: check chk:zn-hensel
1. Lift the root 2 of $x^2 + 1 \equiv 0 \pmod 5$ to a root modulo 25.
2. Find the roots of $x^2 \equiv 1 \pmod{36}$.
3. Why can Hensel lifting not start from the root 0 of $x^2 \equiv 0 \pmod p$?
:::
