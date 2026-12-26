---
title: Indices
---

When $g$ is a primitive root modulo $n$, every unit is a power of $g$. The exponent then plays the part of a logarithm, and it turns products into sums.

::: definition def:ord-index (Index)
Let $g$ be a primitive root modulo $n$ and $a$ a unit. The **index** of $a$ to the base $g$ is the unique $k$ with $0 \leq k < \varphi(n)$ and $g^k \equiv a \pmod n$. We write it $\operatorname{ind}_g(a)$. It is also called the discrete logarithm of $a$.
:::

::: lean def:ord-index
:::

::: proposition prop:ord-index-rules (Rules for indices)
Let $g$ be a primitive root modulo $n$, and $a$, $b$ units. Then $g^i \equiv g^j$ exactly when $i \equiv j \pmod{\varphi(n)}$, and
$$
\operatorname{ind}_g(ab) \equiv \operatorname{ind}_g(a) + \operatorname{ind}_g(b), \qquad \operatorname{ind}_g(a^m) \equiv m \operatorname{ind}_g(a) \pmod{\varphi(n)}.
$$
:::

::: proof
The first claim is @prop:ord-divides with $d = \varphi(n)$. Then $g^{\operatorname{ind}(a) + \operatorname{ind}(b)} = g^{\operatorname{ind}(a)} g^{\operatorname{ind}(b)} \equiv ab \equiv g^{\operatorname{ind}(ab)}$ gives the first rule, and the second follows in the same way.
:::

These are the rules of logarithms, with the exponents taken modulo $\varphi(n)$. Before calculators, a table of logarithms turned a product into a sum, and a table of indices does the same modulo $p$. @fig:ord-index-table gives both tables for $p = 13$ and $g = 2$.

::: figure fig:ord-index-table {fig=t1-ord-index-table width=0.95}
Powers and indices modulo 13. The upper table gives $2^k \bmod 13$ for $k = 0, \dots, 11$. The lower table gives $\operatorname{ind}_2(a)$ for $a = 1, \dots, 12$. Each table undoes the other, as a table of powers and a table of logarithms do.
:::

::: example ex:ord-solve-with-indices (Solving congruences with indices)
Modulo 13, with $g = 2$, solve three congruences. The indices are read from @fig:ord-index-table, and all exponents are modulo 12.

1. $x^5 \equiv 7$. Put $y = \operatorname{ind}_2(x)$. Then $5y \equiv \operatorname{ind}_2(7) = 11$. The inverse of 5 modulo 12 is 5, so $y \equiv 55 \equiv 7$, and $x \equiv 2^7 \equiv 11$. Check: $11 \equiv -2$ and $(-2)^5 = -32 \equiv 7$.
2. $x^3 \equiv 5$. Now $3y \equiv 9 \pmod{12}$, so $y \equiv 3 \pmod 4$, and $y = 3, 7, 11$. So $x \equiv 8, 11, 7$, three solutions.
3. $6^x \equiv 5$. Now $5x \equiv \operatorname{ind}_2(5) = 9$, since $\operatorname{ind}_2(6) = 5$. So $x \equiv 45 \equiv 9 \pmod{12}$.
:::

## Power residues

The example shows a general pattern. A congruence $x^k \equiv a$ becomes the linear congruence $ky \equiv \operatorname{ind}_g(a)$ modulo $\varphi(n)$, and @thm:zn-linear-congruence decides it.

::: definition def:ord-power-residue (Power residue)
Let $n \geq 2$ and $k \geq 1$. A unit $a$ is a **k-th power residue** modulo $n$ if $x^k \equiv a \pmod n$ has a solution, and a $k$-th power nonresidue otherwise.
:::

::: lean def:ord-power-residue
:::

::: theorem thm:ord-power-residue (Power residues and the test)
Let $n$ have a primitive root, $a$ a unit modulo $n$, $k \geq 1$ and $d = \gcd(k, \varphi(n))$. Then $a$ is a $k$-th power residue if and only if
$$
a^{\varphi(n)/d} \equiv 1 \pmod n,
$$
and then $x^k \equiv a$ has exactly $d$ solutions modulo $n$. There are exactly $\varphi(n)/d$ classes of $k$-th power residues.
:::

::: proof
Let $g$ be a primitive root and $b = \operatorname{ind}_g(a)$. Each solution $x$ is a unit, so $x = g^y$, and $x^k \equiv a$ means $ky \equiv b \pmod{\varphi(n)}$, by @prop:ord-index-rules. By @thm:zn-linear-congruence this has a solution exactly when $d \mid b$, and then it has $d$ solutions $y$ modulo $\varphi(n)$, so $d$ solutions $x$. Now $a^{\varphi(n)/d} = g^{b\varphi(n)/d}$, and it is $\equiv 1$ exactly when $\varphi(n)$ divides $b\varphi(n)/d$, that is, when $d \mid b$. The indices $b$ with $d \mid b$ are $0, d, 2d, \dots$, and there are $\varphi(n)/d$ of them.
:::

For $k = 2$ and an odd prime $p$, $d = 2$, and the theorem says that $a$ is a square modulo $p$ exactly when $a^{(p-1)/2} \equiv 1$. This is Euler's criterion, the starting point of Chapter 3. Exactly half of the units are squares.

## Computing indices: baby steps and giant steps

To find $\operatorname{ind}_g(h)$ by computing $g, g^2, g^3, \dots$ until we meet $h$ can take $N - 1$ multiplications, where $N$ is the order of $g$. The **baby-step giant-step method** needs only about $2\sqrt{N}$. Choose $m$ with $m^2 \geq N$, and write the unknown exponent as $x = im + j$ with $0 \leq i, j < m$. Then $g^x \equiv h$ exactly when
$$
g^j \equiv h \cdot (g^{-m})^i \pmod n.
$$
Store the $m$ baby steps $g^j$ in a table. Then compute the giant steps $h, hg^{-m}, hg^{-2m}, \dots$, and stop when one is in the table.

::: algorithm alg:ord-bsgs (Baby-step giant-step)
1. given a unit $g$ of order $N$ modulo $n$, and a unit $h$
2. let $m$ be an integer with $m^2 \geq N$
3. for $j = 0$ to $m - 1$, store $g^j \bmod n$ with $j$ in a table
4. let $y = h$ and $s = g^{-m} \bmod n$
5. for $i = 0$ to $m - 1$
6. | if $y = g^j$ is in the table, return $im + j$
7. | replace $y$ with $ys \bmod n$
8. return "no solution": $h$ is not a power of $g$
:::

If $h \equiv g^x$ with $0 \leq x < N \leq m^2$, then $x = im + j$ with $i, j < m$, and at step $i$ the value $y = hg^{-im} \equiv g^j$ is in the table. So the method finds $x$ after at most $2m$ multiplications and $m$ lookups. The Go function `DLog` uses a hash map as the table. Its tests compute logarithms modulo the prime 1000003 and check them with `PowMod`.

```go file=examples/T1/modarith/order.go region=bsgs
    m := uint64(math.Sqrt(float64(N))) + 1
    baby := make(map[uint64]uint64, m) // g^j -> the least such j
    x := uint64(1)
    for j := uint64(0); j < m; j++ {
        if _, seen := baby[x]; !seen {
            baby[x] = j
        }
        x = MulMod(x, g, n)
    }
    step, _ := Inverse(PowMod(g, m, n), n) // a giant step multiplies by g^(-m)
    y := h % n
    for i := uint64(0); i < m; i++ {
        if j, ok := baby[y]; ok {
            return i*m + j, true // h ≡ g^(im + j)
        }
        y = MulMod(y, step, n)
    }
    return 0, false
```

@fig:ord-bsgs follows the method for $2^x \equiv 3 \pmod{101}$ with $m = 10$. Here $2^{10} = 1024 \equiv 14$, and its inverse is 65, since $14 \cdot 65 = 910 = 9 \cdot 101 + 1$.

::: figure fig:ord-bsgs {fig=t1-ord-bsgs width=0.95}
Baby steps and giant steps for $2^x \equiv 3 \pmod{101}$. The baby steps (blue) are $2^j$ for $j = 0, \dots, 9$. The giant steps (orange) start at 3 and multiply by $2^{-10} \equiv 65$. The seventh giant step, 7, equals the baby step $2^9$, so $x = 6 \cdot 10 + 9 = 69$.
:::

## The Diffie-Hellman key exchange

Two people, Alice and Bob, want to agree on a secret key, but every message they send can be read by others. The **Diffie-Hellman key exchange** solves this with powers modulo a prime.

1. Alice and Bob agree in public on a large prime $p$ and a primitive root $g$.
2. Alice chooses a secret $a$ and sends $A = g^a \bmod p$. Bob chooses a secret $b$ and sends $B = g^b \bmod p$.
3. Alice computes $B^a$ and Bob computes $A^b$. Both equal $g^{ab}$, the shared key.

A listener sees $p$, $g$, $A$ and $B$. The best known way to find the key from them is to compute an index, $a = \operatorname{ind}_g(A)$. For a prime $p$ of about 600 digits, the baby-step giant-step method needs about $10^{300}$ steps, and the faster methods that exist for primes are still far too slow. Computing $A$ from $a$, on the other hand, takes a few thousand multiplications by @alg:zn-power-mod. @fig:ord-diffie-hellman shows a toy exchange.

::: figure fig:ord-diffie-hellman {fig=t1-ord-diffie-hellman width=0.95}
A Diffie-Hellman exchange with $p = 23$ and $g = 5$. Alice keeps $a = 6$ and sends $A = 5^6 \bmod 23 = 8$. Bob keeps $b = 15$ and sends $B = 5^{15} \bmod 23 = 19$. Both compute the key $19^6 \equiv 8^{15} \equiv 2$. The numbers in the middle box are public.
:::

::: check chk:ord-indices
1. With @fig:ord-index-table, find $\operatorname{ind}_2(10)$ and $\operatorname{ind}_2(12)$, and check that their sum gives $\operatorname{ind}_2(10 \cdot 12 \bmod 13)$ modulo 12.
2. Which of 2, 5 and 8 are cubes modulo 13?
3. In the exchange of @fig:ord-diffie-hellman, Alice uses $a = 3$ instead, and Bob still sends $B = 19$. What is the key?
:::
