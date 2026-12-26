---
title: Index calculus
---

Shoup's bound of @sec:dlgc-generic holds for algorithms that see the group only through its law. In $(\mathbb{Z}/p\mathbb{Z})^\times$ an element is a number between 1 and $p - 1$, and a number has a factorization into primes. The method of this section, **index calculus**, uses the factorization. It finds the logarithms of a few small primes first, and then the logarithm of any element from them. Its cost grows more slowly than any power of $p$. This is the reason why a prime $p$ for the exchange must have thousands of bits, while a curve group of 256 bits is enough.

## Relations over small primes

Let $p$ be a prime and let $r$ be a primitive root modulo $p$ (@def:ord-primitive-root), so that $r$ has order $p - 1$. Write $\log y$ for the index of $y$ to the base $r$ (@def:ord-index), a residue modulo $p - 1$. Since $r^{\log y + \log z} = yz$, the logarithm of a product is the sum of the logarithms modulo $p - 1$.

Choose a bound $B$ and let the factor base be the primes $p_1, \ldots, p_n$ up to $B$. A number is $B$-[[smooth-number|smooth]] if all its prime factors are at most $B$. Now take an exponent $k$ and compute $r^k \bmod p$. If this number is smooth, say $r^k \equiv p_1^{e_1} \cdots p_n^{e_n} \pmod p$, then the logarithms of both sides give a linear equation
$$ k \equiv e_1 \log p_1 + \cdots + e_n \log p_n \pmod{p - 1} $$ {#eq:dlgc-relation}
in the $n$ unknowns $\log p_1, \ldots, \log p_n$. Such an equation is a relation. With enough relations the system has only one solution, and it gives the logarithms of the factor base. Then for a target $t$ we look for an exponent $s$ such that $t r^s \bmod p$ is smooth. If $t r^s \equiv p_1^{f_1} \cdots p_n^{f_n}$, then $\log t \equiv f_1 \log p_1 + \cdots + f_n \log p_n - s$. The name of the method comes from the old word "index" for the discrete logarithm.

There is one difficulty with the linear algebra. The modulus $p - 1$ is not a prime, so $\mathbb{Z}/(p - 1)\mathbb{Z}$ is not a field, and Gaussian elimination can meet a pivot that has no inverse. The cure is the Chinese remainder theorem. If $p - 1$ is a product of distinct primes $\ell$, we solve the system modulo each $\ell$, where elimination works, and join the solutions. For a safe prime $p = 2q + 1$ the primes are $2$ and $q$. (When a square of a prime divides $p - 1$, one solves modulo the prime power by lifting; we do not need this case.)

::: algorithm alg:dlgc-index-calculus (Index calculus modulo a prime)
1. input: a prime $p$ with $p - 1 = \ell_1 \cdots \ell_m$ for distinct primes $\ell_i$, a primitive root $r$, a target $t$, and the primes $p_1, \ldots, p_n$ up to a bound $B$
2. repeat: choose an exponent $k$ and compute $y = r^k \bmod p$
3. $\quad$ if $y = p_1^{e_1} \cdots p_n^{e_n}$, keep the relation $(e_1, \ldots, e_n; k)$ if it raises the rank of the kept relations modulo some $\ell_i$
4. until the kept relations have rank $n$ modulo every $\ell_i$
5. solve @eq:dlgc-relation modulo each $\ell_i$, and join the solutions into $L_j \equiv \log p_j \pmod{p - 1}$ by the Chinese remainder theorem
6. repeat: choose an exponent $s$ until $t r^s \bmod p = p_1^{f_1} \cdots p_n^{f_n}$
7. return $(f_1 L_1 + \cdots + f_n L_n - s) \bmod (p - 1)$
:::

Why is the answer right? The true logarithms satisfy every relation. Modulo each $\ell_i$, the kept relations form a system of rank $n$ in $n$ unknowns over the field $\mathbb{Z}/\ell_i\mathbb{Z}$. So the system has exactly one solution, and that solution is the reduction of the true logarithms. By the Chinese remainder theorem, $L_j$ is the true logarithm modulo $p - 1$. The last step is correct by the rule for products. The loop of steps 2 to 4 stops when the smooth powers reach full rank, and they do: the power $r^{\log p_j}$ is the prime $p_j$, a relation with a single nonzero exponent.

Steps 2 to 5 do not use $t$. They depend only on $p$, $r$ and the factor base. We return to this fact below.

## The example modulo 2039

We take the running prime $p = 2039$, the primitive root 7, and the factor base $2, 3, 5, 7$, with $p - 1 = 2 \cdot 1019$. We try $k = 1, 2, 3, \ldots$ in turn, as the program does. @fig:dlgc-relations shows all the powers $7^k \bmod 2039$: 188 of the 2037 values are smooth, about 9 percent.

::: example ex:dlgc-index-calculus (Index calculus modulo 2039)
The first smooth power is $7^1 = 7$, which gives $\log 7 = 1$. The powers $7^2$ and $7^3$ give nothing new. The next smooth powers are
$$ 7^{232} \equiv 1944 = 2^3 \cdot 3^5 , \qquad 7^{276} \equiv 243 = 3^5 , \qquad 7^{312} \equiv 1620 = 2^2 \cdot 3^4 \cdot 5 , $$
with some powers in between, such as $7^{277} = 3^5 \cdot 7$, that do not raise the rank. The relations are
$$ 3 L_2 + 5 L_3 \equiv 232 , \qquad 5 L_3 \equiv 276 , \qquad 2 L_2 + 4 L_3 + L_5 \equiv 312 \pmod{2038} . $$
Here we are lucky: the system is triangular, and the pivots 5 and 3 are prime to 2038, so we can divide without the Chinese remainder theorem. With $5^{-1} \equiv 1223$ and $3^{-1} \equiv 1359 \pmod{2038}$ we get $L_3 = 276 \cdot 1223 \bmod 2038 = 1278$. Then $3 L_2 \equiv 232 - 5 \cdot 1278 \equiv 1994$, so $L_2 = 1994 \cdot 1359 \bmod 2038 = 1344$. Last, $L_5 \equiv 312 - 2 \cdot 1344 - 4 \cdot 1278 \equiv 664$. A check: $7^{1344} \equiv 2$, $7^{1278} \equiv 3$ and $7^{664} \equiv 5 \pmod{2039}$.

Now the target $t = 572$. The values $572 \cdot 7^s$ for $s = 0, 1, 2, 3, 4$ are
$$ 572 = 2^2 \cdot 11 \cdot 13 , \quad 1965 = 3 \cdot 5 \cdot 131 , \quad 1521 = 3^2 \cdot 13^2 , \quad 452 = 2^2 \cdot 113 , \quad 1125 = 3^2 \cdot 5^3 , $$
and the last one is smooth. So
$$ \log 572 \equiv 2 \cdot 1278 + 3 \cdot 664 - 4 = 4544 \equiv 468 \pmod{2038} . $$
The running group uses the base $g = 4$, and $\log 4 = 2 \cdot 1344 \bmod 2038 = 650$. If $4^x = 572$, then $650 x \equiv 468 \pmod{2038}$. Divide by 2: $325 x \equiv 234 \pmod{1019}$, and so $x = 123$, the secret exponent of @sec:dlgc-opening.
:::

The work was 312 powers for the relations and 5 for the target. The kangaroos of @ex:dlgc-kangaroo needed 102 jumps for the same logarithm, so at this size the method gains nothing. Its gain shows only for large $p$, as the next part explains.

::: figure fig:dlgc-relations {fig=c9-dlgc-relations width=0.85}
The values $7^k \bmod 2039$ for $k = 1, \ldots, 2037$. Faint dots: all values. Dark dots: the 188 values that are smooth over $2, 3, 5, 7$. The circles mark the relations $k = 232$, $276$ and $312$ of @ex:dlgc-index-calculus. The dark dots lie on streaks: if $y = 7^k$ is smooth and $2y < 2039$, then $7^{k + 1344} = 2y$ is smooth too, and the same holds for 3, 5 and 7.
:::

The program finds the relations in the same order, solves modulo 2 and modulo 1019, and joins the solutions. Its test checks the four logarithms, the kept exponents $1, 232, 276, 312$, the shift $s = 4$ and the answer 123.

```go file=examples/C9/dlog/dlog.go region=index-calculus
// Smooth returns the exponents of y over the primes of base, and false if y
// has another prime factor.
func Smooth(y int64, base []int64) ([]int64, bool) {
    e := make([]int64, len(base))
    for i, b := range base {
        for y%b == 0 {
            y /= b
            e[i]++
        }
    }
    return e, y == 1
}

// FactorBase finds the logarithms to the primitive root r modulo p of the
// primes of base. The order p - 1 must be a product of the distinct primes of
// ell. The powers r^k for k = 1, 2, ... give the relations; for each prime of
// ell a relation is kept when it raises the rank modulo that prime. It returns
// the logarithms and the exponents k of the kept relations.
func FactorBase(p, r int64, base, ell []int64) (logs []int64, used []int64) {
    n := len(base)
    rows := make([][][]int64, len(ell)) // kept rows (exponents, then k) for each prime
    keptK := map[int64]bool{}
    for k := int64(1); k < p-1; k++ {
        full := true
        for i := range ell {
            if len(rows[i]) < n {
                full = false
            }
        }
        if full {
            break
        }
        e, ok := Smooth(powMod(r, k, p), base)
        if !ok {
            continue
        }
        row := append(append([]int64{}, e...), k)
        for i, l := range ell {
            if len(rows[i]) < n && rank(append(rows[i], row), n, l) > len(rows[i]) {
                rows[i] = append(rows[i], row)
                keptK[k] = true
            }
        }
    }
    sols := make([][]int64, len(ell))
    for i, l := range ell {
        sols[i] = solve(rows[i], n, l)
    }
    logs = make([]int64, n)
    for j := 0; j < n; j++ {
        rs := make([]int64, len(ell))
        for i := range ell {
            rs[i] = sols[i][j]
        }
        logs[j] = crt(rs, ell)
    }
    for k := int64(1); k < p-1; k++ {
        if keptK[k] {
            used = append(used, k)
        }
    }
    return logs, used
}

// TargetLog finds the logarithm of t to r modulo p: it looks for s with
// t r^s smooth over base, and returns the logarithm and s.
func TargetLog(p, r, t int64, base, logs []int64) (int64, int64) {
    for s := int64(0); s < p-1; s++ {
        if e, ok := Smooth(t*powMod(r, s, p)%p, base); ok {
            x := -s
            for i := range base {
                x += e[i] * logs[i]
            }
            return ((x % (p - 1)) + p - 1) % (p - 1), s
        }
    }
    return -1, -1
}
```

## The cost, and the sizes it forces

A larger bound $B$ makes smooth numbers more common, but it adds unknowns, so more relations are needed and the linear system grows. The best choice of $B$ balances the two. Adleman showed that with a good choice the method runs in subexponential time [@adleman1979]. In the notation $L_x[\alpha, c]$ of @eq:eccr-subexp, the plain method costs $L_p[1/2, c]$ for a constant $c$. The count rests on an estimate of how many numbers below $p$ are smooth, and @exr:dlgc-relations asks for it. The number field sieve replaces the smooth integers by smooth elements of a ring of algebraic integers. For discrete logarithms modulo $p$ its running time is $L_p[1/3, (64/9)^{1/3}]$ [@adrian2015], the same function as for factoring an integer of the same size in T4.

The cost depends on $p$ and not on the order $q$ of the subgroup that the exchange uses. A logarithm in the subgroup is also a logarithm in $(\mathbb{Z}/p\mathbb{Z})^\times$. So there are two sizes to choose. The prime $q$ must resist the generic methods of @sec:dlgc-generic, and the prime $p$ must resist index calculus. For elliptic curves over prime fields no analogue of index calculus is known as of 2026 (@sec:eccr-attacks), so a curve needs only the first size. The table gives the sizes that the guide of NIST matches with each level of security [@barker2020, Table 2].

| Security in bits | Least bits of $p$ | Least bits of $q$ | Least bits of a curve group |
| --- | --- | --- | --- |
| 112 | 2048 | 224 | 224 |
| 128 | 3072 | 256 | 256 |
| 192 | 7680 | 384 | 384 |
| 256 | 15360 | 512 | 512 |

The column for $q$ and the column for the curve are equal. Both are set by the generic bound: $2^{128}$ operations need a group of about $2^{256}$ elements. The column for $p$ grows much faster, because index calculus is subexponential. These sizes are judgements about the known algorithms at a date, not theorems.

## One prime for many exchanges

Steps 2 to 5 of @alg:dlgc-index-calculus depend only on $p$. The same holds for the number field sieve: a large precomputation depends only on $p$, and after it each new logarithm is fast. In 2015, Adrian and others studied what this means for the exchange as it was used on the Internet [@adrian2015]. For primes of 512 bits their precomputation took 7 days for each prime, and after it a single logarithm took a median of 70 seconds. They also found that many servers used the same few standard primes, so one precomputation would serve against all of them. For primes of 1024 bits they estimated that the computation was plausible for an adversary with the resources of a state.

The lesson is about the definition. @def:dlgc-cdh asks an adversary to win on a fresh exchange, but the group generator is fixed, and an adversary may spend a long time on the group before any exchange happens. A security bound for one exchange says nothing about the reward of one precomputation that breaks a million exchanges with the same $p$. The cure is a prime large enough that even the precomputation is out of reach, or a curve group.

Teams publish such computations. In 2019 a team computed a discrete logarithm modulo a prime of 240 decimal digits, or 795 bits [@boudot2020]. This is a fact about one year, and larger computations may have been done since.

::: check chk:dlgc-index-calculus
Use the logarithms $L_2 = 1344$, $L_3 = 1278$ and $L_5 = 664$ of @ex:dlgc-index-calculus to find the logarithm of $360 = 2^3 \cdot 3^2 \cdot 5$ to the base 7 modulo 2039. Why must the kept relations have rank 4 modulo 2 as well as modulo 1019?
:::
