---
title: Computing modulo n
---

RSA in Chapter 12 and the prime tests in Chapter 11 compute with numbers of hundreds of digits. Three operations carry all that work: powers, inverses and the Chinese remainder theorem. This section gives an algorithm for each, counts its steps, and shows the Go code of the package `modarith`. Each product of two residues below $n < 2^{64}$ is formed in 128 bits by `MulMod`, so nothing overflows.

## Powers

Computing $a^e \bmod n$ is **modular exponentiation**. F1 did it with the binary digits of $e$ read from the right (@alg:modpow). Here we read them from the left, which is the form most programs use. Write $e = (d_{L-1} \dots d_1 d_0)_2$ with $d_{L-1} = 1$. Reading the digits from the left gives the numbers $1, (d_{L-1} d_{L-2})_2, \dots$, and each one is twice the one before, plus the new digit. So each new digit costs one squaring, and one more multiplication by $a$ when the digit is 1.

::: algorithm alg:zn-power-mod (Repeated squaring from the left)
1. given $a$, $n \geq 2$ and $e = (d_{L-1} \dots d_0)_2 \geq 1$ with $d_{L-1} = 1$
2. let $r = a \bmod n$
3. for $i = L - 2$ down to 0
4. | replace $r$ with $r^2 \bmod n$
5. | if $d_i = 1$, replace $r$ with $ra \bmod n$
6. return $r$, which is $a^e \bmod n$
:::

```go file=examples/T1/modarith/modarith.go region=powmod
    r := a // the power of a whose exponent is the first digit of e
    for i := bits.Len64(e) - 2; i >= 0; i-- {
        r = MulMod(r, r, n) // the exponent doubles
        if e>>uint(i)&1 == 1 {
            r = MulMod(r, a, n) // the exponent grows by 1
        }
    }
    return r
```

@fig:zn-square-multiply follows the algorithm for $3^{45} \bmod 101$. In binary $45 = (101101)_2$, and the exponent of $r$ runs through $1, 2, 5, 11, 22, 45$.

::: figure fig:zn-square-multiply {fig=t1-zn-square-multiply width=0.95}
Repeated squaring for $3^{45} \bmod 101$. Each binary digit of $45 = (101101)_2$ after the first costs a squaring (S), and a digit 1 also costs a multiplication by 3 (M). The exponents $1, 2, 5, 11, 22, 45$ give the powers $3, 9, 41, 94, 49, 32$ modulo 101: five squarings and three multiplications.
:::

::: proposition prop:zn-power-cost (The cost of repeated squaring)
Let $e \geq 1$ have $L$ binary digits, $s$ of them equal to 1. Then @alg:zn-power-mod computes $a^e \bmod n$ with $L - 1$ squarings and $s - 1$ multiplications, so with at most $2 \log_2 e$ products modulo $n$.
:::

::: proof
Let $e_i = (d_{L-1} \dots d_i)_2$ be the number formed by the first $L - i$ digits of $e$, so $e_{L-1} = 1$ and $e_{i} = 2 e_{i+1} + d_i$. Before the step for $i$, $r = a^{e_{i+1}}$. The step makes $r = a^{2 e_{i+1}}$ and then $a^{2 e_{i+1} + d_i} = a^{e_i}$. So at the end $r = a^{e_0} = a^e$. There are $L - 1$ steps, each with one squaring, and a multiplication for each of the $s - 1$ digits 1 after the first. Finally $L - 1 \leq \log_2 e$, since $2^{L-1} \leq e$, and $s \leq L$.
:::

An integer with 600 decimal digits has about 2000 binary digits, so a power with such an exponent costs at most about 4000 products. Repeated squaring is not always the shortest way. It computes $x^{15}$ with six products, but five suffice: $x^2$, $x^3 = x^2 x$, $x^6$, $x^{12}$ and $x^{15} = x^{12} x^3$. Finding the shortest such chain of exponents is a hard problem, but the gain is small, and programs use repeated squaring.

## Inverses

By @prop:inverse-mod-n, the extended Euclidean algorithm (@alg:extended-euclid) finds the inverse of $a$ modulo $n$. We only need the coefficient of $a$, so the algorithm keeps one coefficient less.

::: algorithm alg:zn-inverse (Inverse modulo n)
1. given $n \geq 2$ and $a$
2. let $(r_0, s_0) = (n, 0)$ and $(r_1, s_1) = (a \bmod n, 1)$
3. while $r_1 \neq 0$
4. | let $q = \lfloor r_0 / r_1 \rfloor$
5. | replace $(r_0, s_0, r_1, s_1)$ with $(r_1, s_1, r_0 - q r_1, s_0 - q s_1)$
6. if $r_0 > 1$, return "no inverse", since $\gcd(a, n) = r_0$
7. return $s_0 \bmod n$
:::

```go file=examples/T1/modarith/modarith.go region=inverse
    // At each step r0 ≡ s0·a and r1 ≡ s1·a (mod n).
    r0, r1 := int64(n), int64(a%n)
    s0, s1 := int64(0), int64(1)
    for r1 != 0 {
        q := r0 / r1
        r0, r1 = r1, r0-q*r1
        s0, s1 = s1, s0-q*s1
    }
    if r0 != 1 {
        return 0, false // r0 = gcd(a, n) > 1
    }
    if s0 < 0 {
        s0 += int64(n)
    }
    return uint64(s0), true
```

The pairs keep $r_0 \equiv s_0 a$ and $r_1 \equiv s_1 a \pmod n$, so at the end $1 \equiv s_0 a$. For $a = 7$ and $n = 20$ the remainders are $20, 7, 6, 1, 0$ and the coefficients $0, 1, -2, 3, -20$, so $7^{-1} \equiv 3$. By @prop:div-euclid-halving the loop runs at most about $2 \log_2 n$ times.

## Systems of congruences

For coprime moduli $m_0, \dots, m_{k-1}$, Garner's method builds the solution of $x \equiv a_i \pmod{m_i}$ one congruence at a time. Suppose $x$ solves the first $i$ congruences, modulo $M = m_0 \cdots m_{i-1}$. Every solution of these is $x + vM$, and the next congruence asks for $vM \equiv a_i - x \pmod{m_i}$. So $v \equiv (a_i - x) M^{-1} \pmod{m_i}$, one inverse and one product modulo the small number $m_i$.

::: algorithm alg:zn-crt (Garner's method)
1. given coprime $m_0, \dots, m_{k-1} \geq 2$ and residues $a_0, \dots, a_{k-1}$
2. let $x = a_0 \bmod m_0$ and $M = m_0$
3. for $i = 1$ to $k - 1$
4. | let $v = (a_i - x) \cdot M^{-1} \bmod m_i$, using @alg:zn-inverse
5. | replace $x$ with $x + vM$, and $M$ with $M m_i$
6. return $x$, the solution with $0 \leq x < M$
:::

```go file=examples/T1/modarith/modarith.go region=garner
    x, M := a[0]%m[0], m[0] // x solves the first i congruences, modulo M
    for i := 1; i < len(m); i++ {
        u, ok := Inverse(M%m[i], m[i])
        if !ok {
            return 0, false
        }
        d := (a[i]%m[i] + m[i] - x%m[i]) % m[i] // a[i] - x modulo m[i]
        v := MulMod(d, u, m[i])                 // the next mixed-radix digit
        x += v * M                              // now x ≡ a[i] (mod m[i]) too
        M *= m[i]
    }
    return x, true
```

For the problem of Sunzi (@ex:pc-sunzi), $x \equiv 2$, $3$ and $2$ modulo 3, 5 and 7. Start with $x = 2$, $M = 3$. Then $v \equiv (3 - 2) \cdot 3^{-1} \equiv 2 \pmod 5$, so $x = 8$ and $M = 15$. Then $v \equiv (2 - 8) \cdot 15^{-1} \equiv 1 \pmod 7$, so $x = 8 + 15 = 23$. The numbers $v$ are the digits of $x$ in the mixed base $1, m_0, m_0 m_1, \dots$: here $23 = 2 + 2 \cdot 3 + 1 \cdot 15$. Every inverse is taken modulo a small $m_i$, which makes the method fast when the moduli fit in a word of the computer.

::: check chk:zn-computing
1. How many squarings and multiplications does @alg:zn-power-mod make for $e = 1000$?
2. Run @alg:zn-inverse for $a = 11$ and $n = 26$.
3. Solve $x \equiv 1 \pmod 4$, $x \equiv 2 \pmod 5$, $x \equiv 3 \pmod 9$ with Garner's method.
:::
