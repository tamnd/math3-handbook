---
title: Finding square roots modulo p
---

Euler's criterion tells us that $x^2 \equiv a \pmod p$ has a solution, but not what it is. Trying $x = 1, 2, \dots$ costs up to $p/2$ steps, which is useless for a prime with 100 digits. This section finds the root with about $(\log_2 p)^2$ multiplications.

## Primes 3 modulo 4

For half of the primes one power is enough.

::: proposition prop:qres-root-3-mod-4 (Roots modulo p = 3 mod 4)
Let $p \equiv 3 \pmod 4$ be a prime and $a$ a quadratic residue modulo $p$. Then $x = a^{(p+1)/4}$ satisfies $x^2 \equiv a \pmod p$.
:::

::: proof
The exponent $(p + 1)/4$ is an integer. By Euler's criterion, $x^2 = a^{(p+1)/2} = a \cdot a^{(p-1)/2} \equiv a \cdot 1$.
:::

::: lean prop:qres-root-3-mod-4
:::

Modulo 23, $2$ is a residue, since $23 \equiv 7 \pmod 8$. Then $x = 2^6 = 64 \equiv 18$, and $18^2 = 324 = 14 \cdot 23 + 2$. The other root is $-18 \equiv 5$.

For $p \equiv 1 \pmod 4$ the exponent $(p + 1)/4$ is not an integer, and no single power of $a$ is known to work for all such $p$. The obstacle is the factor 2 in $p - 1$. Write
$$
p - 1 = 2^s q \quad \text{with } q \text{ odd}.
$$
Then $p \equiv 3 \pmod 4$ is the case $s = 1$. The larger $s$ is, the more work is needed.

## The Tonelli-Shanks algorithm

The idea is to start with a guess $x$ whose square is $a$ times an error $t$, and to shrink the error. Take $x = a^{(q+1)/2}$ and $t = a^q$. Then $x^2 = a^{q+1} = a t$. The error $t$ is a power of 2 in a sense: $t^{2^{s-1}} = a^{(p-1)/2} \equiv 1$, so the order of $t$ is a power of 2. If $t \equiv 1$, then $x$ is a root. Otherwise we multiply $x$ by a unit $b$ and $t$ by $b^2$. This keeps $x^2 \equiv a t$, and with a good choice of $b$ the order of $t$ falls. The units $b$ come from a quadratic nonresidue $z$. This method is the **Tonelli-Shanks algorithm**.

::: algorithm alg:qres-sqrt (Tonelli-Shanks)
1. given an odd prime $p$, a residue $a$, a nonresidue $z$, and $p - 1 = 2^s q$ with $q$ odd
2. let $m = s$, $c = z^q$, $t = a^q$ and $x = a^{(q+1)/2}$, all modulo $p$
3. while $t \not\equiv 1$
4. | find the least $i \geq 1$ with $t^{2^i} \equiv 1$, by repeated squaring of $t$
5. | let $b = c^{2^{m-i-1}}$
6. | replace $x$ with $x b$, $c$ with $b^2$, $t$ with $t b^2$, and $m$ with $i$
7. return $x$
:::

::: theorem thm:qres-tonelli-shanks (The Tonelli-Shanks algorithm is correct)
Let $p$ be an odd prime with $p - 1 = 2^s q$, $q$ odd, let $a$ be a residue and $z$ a nonresidue modulo $p$. Then @alg:qres-sqrt stops after at most $s - 1$ rounds of the loop, and it returns $x$ with $x^2 \equiv a \pmod p$. It uses at most $s^2 + 6 \log_2 p$ multiplications modulo $p$.
:::

::: proof
We show that at the start of each round three facts hold: (a) $x^2 \equiv a t$; (b) $c$ has order $2^m$; (c) the order of $t$ divides $2^{m-1}$.

At the start, (a) was shown above. For (b), $c^{2^{s-1}} = z^{(p-1)/2} \equiv -1$ by Euler's criterion, and $c^{2^s} = z^{p-1} \equiv 1$, so $c$ has order exactly $2^s$. For (c), $t^{2^{s-1}} = a^{(p-1)/2} \equiv 1$.

Now take a round with $t \not\equiv 1$. By (c), $t$ has order $2^i$ with $1 \leq i \leq m - 1$, so step 4 finds this $i$, and $m - i - 1 \geq 0$. By (b) and @prop:ord-order-of-power, $b$ has order $2^{i+1}$, so the new $c = b^2$ has order $2^i$, which is (b) for the new $m = i$. Next, (a) holds again, since $(x b)^2 = x^2 b^2 \equiv a \cdot t b^2$. For (c), the units $t^{2^{i-1}}$ and $(b^2)^{2^{i-1}}$ both have order 2, so both are $\equiv -1$, as $-1$ is the only root of $x^2 \equiv 1$ other than 1. So $(t b^2)^{2^{i-1}} \equiv (-1)(-1) = 1$, and the order of the new $t$ divides $2^{i-1}$.

The value of $m$ falls by at least 1 in each round, from $s$ at the start. A round needs $m \geq 2$, so there are at most $s - 1$ rounds, and when the loop stops, $t \equiv 1$ and (a) gives $x^2 \equiv a$. A round costs $i$ squarings in step 4, $m - i - 1$ in step 5 and three products, $m + 2$ in all. The values of $m$ in the rounds are different numbers from $s$ down to 2, so the rounds cost at most $\sum_{m=2}^{s} (m + 2) = (s - 1)(s + 6)/2 \leq s^2$. The three powers of step 2 cost at most $2 \log_2 p$ products each, with repeated squaring.
:::

::: example ex:qres-tonelli-41 (A square root of 5 modulo 41)
Here $p - 1 = 40 = 2^3 \cdot 5$, so $s = 3$ and $q = 5$. The least nonresidue is $z = 3$, since $3^{20} = (3^4)^5 \equiv (-1)^5$. Start with $c = 3^5 = 243 \equiv 38$, $t = 5^5 \equiv 9$ and $x = 5^3 = 125 \equiv 2$. Indeed $x^2 = 4 \equiv 5 \cdot 9 = 45$. The rounds are in @fig:qres-tonelli. In round 1, $t = 9$ has order 4, so $i = 2$, $b = c = 38$, and $x = 2 \cdot 38 \equiv 35$, $c = 38^2 \equiv 9$, $t = 9 \cdot 9 \equiv 40$. In round 2, $t \equiv -1$ has order 2, so $i = 1$, $b = c = 9$, $x = 35 \cdot 9 = 315 \equiv 28$ and $t = 40 \cdot 81 \equiv 1$. So $x = 28$, and indeed $28^2 = 784 = 19 \cdot 41 + 5$.
:::

::: figure fig:qres-tonelli {fig=t1-qres-tonelli width=0.95}
The rounds of the Tonelli-Shanks algorithm for $x^2 \equiv 5 \pmod{41}$. Each round multiplies $x$ by $b$ and $t$ by $b^2$, and the order of the error $t$ falls from 4 to 2 to 1.
:::

The package `qres` implements the algorithm, with the shortcut of @prop:qres-root-3-mod-4 for $p \equiv 3 \pmod 4$ and the least nonresidue as $z$. The tests check the root for every residue modulo every prime below 2000.

```go file=examples/T1/qres/qres.go region=sqrt
    if p%4 == 3 {
        return modarith.PowMod(a, (p+1)/4, p), true
    }
    q, m := p-1, 0
    for q%2 == 0 {
        q /= 2
        m++ // p - 1 = 2^m q with q odd
    }
    c := modarith.PowMod(LeastNonresidue(p), q, p) // order 2^m
    t := modarith.PowMod(a, q, p)                  // the error
    x := modarith.PowMod(a, (q+1)/2, p)            // x^2 ≡ a t
    for t != 1 {
        i, u := 0, t
        for u != 1 {
            u = modarith.MulMod(u, u, p)
            i++ // t has order 2^i, and i < m
        }
        b := c
        for j := 0; j < m-i-1; j++ {
            b = modarith.MulMod(b, b, p) // b has order 2^(i+1)
        }
        x = modarith.MulMod(x, b, p)
        c = modarith.MulMod(b, b, p) // order 2^i
        t = modarith.MulMod(t, c, p) // order below 2^i
        m = i
    }
    return x, true
```

## The nonresidue

The algorithm needs a nonresidue $z$. Half of the units are nonresidues, so a random $z$ is one with probability $1/2$, and Euler's criterion tests it. On average two tries are enough. But as of December 2026 there is no refereed proof of a method that finds a nonresidue in time polynomial in $\log p$ for every prime and that uses no chance. A preprint of OpenAI, dated October 4, 2026, claims such a method for the factors of polynomials modulo $p$ [@openai2026s]. It would give a nonresidue too: take a square root of $-1$, then a square root of that root, and so on, until there is none. This chapter does not use the preprint. The search $z = 2, 3, \dots$ stops below $\sqrt p + 1$ by @prop:qres-least-nonresidue, which is far too slow for large $p$. If the generalized Riemann hypothesis holds, the least nonresidue is below $2 (\ln p)^2$ [@bach1990], and the search is fast. For $p \equiv 3$ or $5 \pmod 8$, $z = 2$ works, by @thm:qres-supplements.

Michele Cipolla gave another method in 1903. Choose $t$ with $t^2 - a$ a nonresidue, and compute with pairs $u + v\omega$, where $\omega^2 = t^2 - a$, as with complex numbers. Then $(t + \omega)^{(p+1)/2} \equiv x$ is a root of $a$. Its cost does not grow with $s$, but it also needs a nonresidue.

::: check chk:qres-roots
1. Find a square root of 3 modulo 23 with @prop:qres-root-3-mod-4.
2. For $p = 17$, find $s$ and $q$. How many rounds can the Tonelli-Shanks algorithm need?
3. Why does the algorithm fail if $z$ is a residue? Look at the order of $c$.
:::
