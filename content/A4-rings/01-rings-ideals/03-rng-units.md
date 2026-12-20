---
title: Units and zero divisors
---

In $\mathbb{Q}$ we can divide by every nonzero number. In $\mathbb{Z}$ we can divide only by $1$ and $-1$, and in $\mathbb{Z}/12$ the nonzero elements fall into two kinds, as the opening figure showed. This section names the kinds of elements that a ring can have.

## Units

::: definition def:rng-unit (Unit)
Let $R$ be a ring. An element $a$ of $R$ is a **unit** when there is an element $b$ of $R$ with $ab = ba = 1$. The set of units of $R$ is written $R^{\times}$.
:::

::: lean def:rng-unit
:::

If $b$ and $b'$ are two such elements, then $b = b(ab') = (ba)b' = b'$. So the element $b$ is unique. We call it the inverse of $a$ and write $a^{-1}$.

::: proposition prop:rng-units-group (The units form a group)
For every ring $R$, the set $R^{\times}$ of units is a group under the multiplication of $R$.
:::

::: proof
The identity $1$ is a unit, since $1 \cdot 1 = 1$. If $a$ and $b$ are units, then $(ab)(b^{-1}a^{-1}) = a(bb^{-1})a^{-1} = aa^{-1} = 1$, and in the same way $(b^{-1}a^{-1})(ab) = 1$. So $ab$ is a unit. The multiplication is associative in $R$, so it is associative in $R^{\times}$. Finally, the inverse $a^{-1}$ of a unit is a unit, with inverse $a$.
:::

::: lean prop:rng-units-group
:::

We call $R^{\times}$ the group of units of $R$. This group is abelian when $R$ is commutative.

::: example ex:rng-unit-groups (Groups of units)
1. $\mathbb{Z}^{\times} = \{1, -1\}$, since $ab = 1$ with integers $a$ and $b$ needs $|a| = |b| = 1$.
2. For a field $F$, $F^{\times} = F \setminus \{0\}$. So $\mathbb{Q}^{\times}$, $\mathbb{R}^{\times}$ and $\mathbb{C}^{\times}$ are the groups of A3.
3. For $n \geq 2$, $(\mathbb{Z}/n)^{\times}$ is the group $U(n)$ of A3 (@def:grp-units-mod-n): the classes of the numbers prime to $n$. It has order $\varphi(n)$ by @prop:grp-units-group.
4. For a field $F$, $M_n(F)^{\times}$ is the [[general-linear-group|general linear group]] $\mathrm{GL}_n(F)$. If $AB = I$, then $\det A \det B = 1$ by @thm:det-product, so $\det A \neq 0$. Conversely, a matrix with $\det A \neq 0$ has an inverse matrix by A1.
5. In $\mathbb{Z}[i]$ the units are $1, -1, i, -i$, the four ringed points of @fig:rng-gaussian-lattice. @exr:rng-gaussian-units proves that there are no others.
:::

## Zero divisors

::: definition def:rng-zero-divisor (Zero divisor)
Let $R$ be a ring. An element $a$ of $R$ is a **zero divisor** when $a \neq 0$ and there is an element $b \neq 0$ with $ab = 0$ or $ba = 0$.
:::

::: lean def:rng-zero-divisor
:::

The products of @sec:rng-examples give many zero divisors. In $\mathbb{Z}/6$, $2 \cdot 3 = 0$, so $2$ and $3$ are zero divisors. In $M_2(\mathbb{R})$, $E_{12}E_{12} = 0$. In $C[0, 1]$, the two functions $f$ and $g$ with disjoint supports are zero divisors. In $\mathbb{Z} \times \mathbb{Z}$, $(1, 0)(0, 1) = (0, 0)$. The rings $\mathbb{Z}$, $\mathbb{Z}[i]$ and every field have no zero divisors.

A unit is never a zero divisor. Indeed, let $a$ be a unit with $ab = 0$. Then $b = a^{-1}ab = a^{-1}0 = 0$, and the case $ba = 0$ is the same. So the units and the zero divisors are two disjoint sets of nonzero elements. In $\mathbb{Z}$ they do not cover all nonzero elements: $2$ is neither a unit nor a zero divisor. In $\mathbb{Z}/n$ they do.

::: proposition prop:rng-zn-unit-or-zero-divisor (Units and zero divisors of Z/n)
Let $n \geq 2$, and let $a$ be a nonzero element of $\mathbb{Z}/n$. If $\gcd(a, n) = 1$, then $a$ is a unit. If $\gcd(a, n) > 1$, then $a$ is a zero divisor. So each nonzero element of $\mathbb{Z}/n$ is a unit or a zero divisor, and not both.
:::

::: proof
If $\gcd(a, n) = 1$, then by Bézout's theorem (@thm:bezout) there are integers $s$ and $t$ with $sa + tn = 1$. So $sa = 1$ in $\mathbb{Z}/n$, and $a$ is a unit. If $d = \gcd(a, n) > 1$, put $b = n/d$. Then $0 < b < n$, so $b \neq 0$ in $\mathbb{Z}/n$. But $ab = (a/d)n$ is a multiple of $n$, so $ab = 0$ in $\mathbb{Z}/n$, and $a$ is a zero divisor. A unit is not a zero divisor, as we saw above.
:::

::: lean prop:rng-zn-unit-or-zero-divisor
:::

So $\mathbb{Z}/n$ has $\varphi(n)$ units and $n - 1 - \varphi(n)$ zero divisors. @fig:rng-units-zn draws the two kinds for each $n$ up to $30$. The rows of the primes have no zero divisors: for a prime $p$ every nonzero element of $\mathbb{Z}/p$ is a unit, and $\mathbb{Z}/p$ is the field $\mathbb{F}_p$ of A1. In the row of $n$, the column of $a$ is a zero divisor exactly when $a$ shares a prime factor with $n$, so each prime factor $p$ of $n$ marks the columns $p, 2p, 3p, \dots$.

::: figure fig:rng-units-zn {fig=a4-rng-units-zn width=0.8}
The elements of $\mathbb{Z}/n$ for $n = 2, 3, \dots, 30$, one row for each $n$, with the element $a$ in column $a$. The units have the lighter shade, the zero divisors the darker shade, and the column of $0$ has a third shade. The rows of the primes $n = 2, 3, 5, \dots, 29$ have no zero divisors.
:::

## Classifying the elements of Z/n

The proof of @prop:rng-zn-unit-or-zero-divisor gives more than the answer. The extended Euclidean algorithm of the companion volume (@thm:euclid-algorithm) finds $s$ with $sa + tn = \gcd(a, n)$, and when the gcd is $1$, $s$ is the inverse of $a$. A program can sort all elements of $\mathbb{Z}/n$ in this way, together with the nilpotent and idempotent elements of the next subsection.

::: algorithm alg:rng-classify (The elements of Z/n by kind)
1. for each $a = 0, 1, \dots, n - 1$
2. | find $g = \gcd(a, n)$ and $s, t$ with $sa + tn = g$ by the extended Euclidean algorithm
3. | if $g = 1$, mark $a$ as a unit with inverse $s \bmod n$
4. | if $a \neq 0$ and $ab = 0$ for some $b$ with $0 < b < n$, mark $a$ as a zero divisor
5. | if $a^n = 0$, mark $a$ as nilpotent
6. | if $a^2 = a$, mark $a$ as idempotent
7. return the marks
:::

The package `zn` writes an element of $\mathbb{Z}/n$ as an `int` in $0, 1, \dots, n - 1$. The inverse comes from the extended Euclidean algorithm:

```go file=examples/A4/zn/zn.go region=inverse
g, s, _ := ExtGCD(r.Norm(a), r.N) // s*a + t*n = g
if g != 1 {
    return 0, false // a is not a unit
}
return r.Norm(s), true // s*a = 1 - t*n = 1 in Z/n
```

The loop over the elements follows the steps of the algorithm:

```go file=examples/A4/zn/zn.go region=classify
for a := 0; a < r.N; a++ {
    k := Kind{Elem: a}
    k.Inverse, k.Unit = r.Inverse(a)
    for b := 1; b < r.N && a != 0; b++ {
        if r.Mul(a, b) == 0 {
            k.ZeroDivisor = true // a b = 0 with a, b nonzero
            break
        }
    }
    k.Nilpotent = r.Pow(a, r.N) == 0 // a^m = 0 for some m <= n
    k.Idempotent = r.Mul(a, a) == a
    out[a] = k
}
```

Step 4 tests all $b$, which costs $n$ products for each $a$, so the whole loop costs about $n^2$ products. By @prop:rng-zn-unit-or-zero-divisor, the test "$a \neq 0$ and $g > 1$" gives the same answer with one gcd. The program keeps the slow test, and its tests check that the two answers agree for all $n \leq 100$. Step 5 needs only the power $a^n$: if $a^m = 0$ for some $m$, then $a^m = 0$ for some $m \leq n$, as @exr:rng-nilpotents-zn shows. The power $a^n$ costs about $\log_2 n$ products by repeated squaring.

For example, in $\mathbb{Z}/26$ the algorithm finds $s = -11$ for $a = 7$, since $-11 \cdot 7 + 3 \cdot 26 = 1$. So $7^{-1} = -11 = 15$, and indeed $7 \cdot 15 = 105 = 4 \cdot 26 + 1$.

## Nilpotent and idempotent elements

::: definition def:rng-nilpotent (Nilpotent element)
An element $a$ of a ring $R$ is a **nilpotent element** when $a^m = 0$ for some integer $m \geq 1$.
:::

::: lean def:rng-nilpotent
:::

::: definition def:rng-idempotent (Idempotent element)
An element $e$ of a ring $R$ is an **idempotent element** when $e^2 = e$.
:::

::: lean def:rng-idempotent
:::

The element $0$ is nilpotent, and $0$ and $1$ are idempotent in every ring. A nonzero nilpotent element $a$ is a zero divisor: if $m$ is the least exponent with $a^m = 0$, then $m \geq 2$ and $a \cdot a^{m-1} = 0$ with $a^{m-1} \neq 0$. An idempotent $e$ other than $0$ and $1$ is a zero divisor too, since $e(1 - e) = e - e^2 = 0$, and $1 - e \neq 0$.

In $M_2(\mathbb{R})$ the matrix $E_{12}$ is nilpotent, and so is every strictly upper triangular matrix of A1. A2 studied the [[nilpotent-operator|nilpotent operators]], whose matrices are the nilpotent elements of $M_n(F)$. The diagonal matrix $E_{11}$ is idempotent, and so is every projection of A1. In the ring of subsets of a set, every element is idempotent.

::: example ex:rng-nilpotent-zn (Nilpotents and idempotents of Z/n)
In $\mathbb{Z}/12$, the nilpotents are $0$ and $6$. Indeed $6^2 = 36 = 0$. Conversely, if $12$ divides $a^m$, then $2$ and $3$ divide $a$ by Euclid's lemma (@thm:euclid-lemma), so $6$ divides $a$. The idempotents are $0, 1, 4, 9$, since $4^2 = 16 = 4$ and $9^2 = 81 = 9$. In general, $a$ is nilpotent in $\mathbb{Z}/n$ exactly when every prime factor of $n$ divides $a$. @fig:rng-nilpotent shows $\mathbb{Z}/12$, $\mathbb{Z}/36$ and $\mathbb{Z}/72$, where the nilpotents are the multiples of $6$. Their numbers are $2$, $6$ and $12$, and each of these rings has $4$ idempotents.
:::

::: figure fig:rng-nilpotent {fig=a4-rng-nilpotent width=1.0}
The nilpotent and idempotent elements of $\mathbb{Z}/n$, with the elements in rows of twelve. Left: $\mathbb{Z}/12$. Middle: $\mathbb{Z}/36$. Right: $\mathbb{Z}/72$. The nilpotents are dark, and they are the multiples of $6$, in two columns. The idempotents are ringed: $0, 1, 4, 9$ in $\mathbb{Z}/12$, $0, 1, 9, 28$ in $\mathbb{Z}/36$ and $0, 1, 9, 64$ in $\mathbb{Z}/72$.
:::

## Fields and division rings

A [[field]] is a commutative ring with $1 \neq 0$ in which every nonzero element is a unit. This is the definition of A1 (@def:field) in the language of rings. When we drop commutativity we get a larger class.

::: definition def:rng-division-ring (Division ring)
A **division ring** is a ring with $1 \neq 0$ in which every nonzero element is a unit.
:::

::: lean def:rng-division-ring
:::

A field is a commutative division ring. A division ring has no zero divisors, since its nonzero elements are units. The quaternions $\mathbb{H}$ are a division ring that is not a field, by @eq:rng-quaternion-norm. Some books call a division ring a skew field.

Every finite field $\mathbb{F}_p$ is commutative, and so is every finite division ring. This is Wedderburn's theorem of 1905, and @exr:rng-wedderburn proves it with the class equation of A3. So a division ring that is not commutative, such as $\mathbb{H}$, must be infinite.

::: check chk:rng-units
1. List the units of $\mathbb{Z}/15$ with their inverses, and list its zero divisors.
2. Find the inverse of $5$ in $\mathbb{Z}/17$ by the extended Euclidean algorithm.
3. Find the nilpotent and the idempotent elements of $\mathbb{Z}/8$ and of $\mathbb{Z}/10$.
4. Is $(1, 1)$ a unit of $\mathbb{Z} \times \mathbb{Z}$? Is $(2, 1)$? Is $(2, 0)$ a zero divisor?
:::

## The integers modulo n in number theory {#sec:rng-units-link link=T1}

The number theory volume meets $\mathbb{Z}/n$ as a ring early, in its first chapter (@def:zn-ring). It proves the dichotomy of @prop:rng-zn-unit-or-zero-divisor in two parts: the [[unit-mod-n|units modulo n]] are the classes prime to $n$ (@prop:zn-unit-iff-coprime), and the [[zero-divisor-mod-n|zero divisors modulo n]] are the other nonzero classes (@prop:zn-zero-divisor-gcd). That volume then uses the group of units for the theorems of Fermat and Euler. Here the same facts are the first example of a general pattern in rings.
