---
title: Residue systems and $\mathbb{Z}/n\mathbb{Z}$
---

Fix a modulus $n \geq 2$. F1 split the integers into $n$ residue classes $[0], [1], \dots, [n-1]$ (@def:residue-class), and showed that sums and products of congruent numbers are congruent (@prop:pc-congruence-arithmetic). This section gives the set of classes a name and looks at its multiplication table.

## Residue systems

To compute with classes we pick one integer from each class. The remainders $0, 1, \dots, n - 1$ are the usual choice, but other choices are often better.

::: definition def:zn-complete-system (Complete residue system)
Let $n \geq 2$. A set of $n$ integers is a **complete residue system** modulo $n$ if it contains exactly one integer from each residue class modulo $n$.
:::

::: lean def:zn-complete-system
:::

Since there are $n$ classes, a set of $n$ integers is a complete residue system exactly when no two of its elements are congruent modulo $n$. The remainders $\{0, 1, \dots, n-1\}$ form one. For odd $n$, the numbers from $-(n-1)/2$ to $(n-1)/2$ form another, the least absolute residues. Modulo 7 they are $-3, -2, \dots, 3$, and they make hand computations shorter: $6 \cdot 5 \equiv (-1)(-2) = 2 \pmod 7$.

::: proposition prop:zn-shift-scale (Moving a complete system)
Let $\{r_1, \dots, r_n\}$ be a complete residue system modulo $n$, let $\gcd(a, n) = 1$, and let $b$ be any integer. Then $\{a r_1 + b, \dots, a r_n + b\}$ is a complete residue system modulo $n$.
:::

::: proof
There are $n$ numbers, so it is enough to show that no two are congruent. If $a r_i + b \equiv a r_j + b$, then $a r_i \equiv a r_j$, and $r_i \equiv r_j$ by cancelling $a$ (@cor:pc-cancel). Then $i = j$, since the $r_i$ lie in different classes.
:::

::: lean prop:zn-shift-scale
:::

The condition $\gcd(a, n) = 1$ is needed. Modulo 6 the numbers $2 \cdot 0, 2 \cdot 1, \dots, 2 \cdot 5$ give the remainders $0, 2, 4, 0, 2, 4$, and three classes are missed.

## The ring of classes

::: definition def:zn-ring (The integers modulo n)
Let $n \geq 2$. The set of the residue classes modulo $n$, with the sum $[a] + [b] = [a + b]$ and the product $[a][b] = [ab]$, is $\mathbb{Z}/n\mathbb{Z}$, the integers modulo $n$.
:::

::: lean def:zn-ring
:::

The sum and the product do not depend on the integers $a$ and $b$ that we pick from the classes, by @prop:pc-congruence-arithmetic. So the rules of integer arithmetic carry over: the sum and the product are commutative and associative, the product distributes over the sum, $[0]$ and $[1]$ are neutral, and $[-a]$ is the negative of $[a]$. In the language of algebra, $\mathbb{Z}/n\mathbb{Z}$ is a commutative ring.

F1 wrote $\mathbb{Z}_n$ for this set, and other books do too. We write $\mathbb{Z}/n\mathbb{Z}$, because $\mathbb{Z}_p$ often names the $p$-adic integers in number theory, which come up in @sec:zn-hensel. When $n = p$ is prime, A2 writes $\mathbb{F}_p$ for the same set, to stress that it is a field. We drop the brackets when no confusion is possible, and write $3 \cdot 4 = 0$ in $\mathbb{Z}/12\mathbb{Z}$.

## Zero divisors

In the integers a product is zero only when a factor is zero. In $\mathbb{Z}/12\mathbb{Z}$ this fails: $3 \cdot 4 = 0$, $2 \cdot 6 = 0$ and $8 \cdot 9 = 0$. The orange cells of @fig:zn-opening show all such products.

::: definition def:zn-zero-divisor (Zero divisor)
Let $n \geq 2$. A class $a \neq 0$ of $\mathbb{Z}/n\mathbb{Z}$ is a **zero divisor** if $ab = 0$ for some class $b \neq 0$.
:::

::: lean def:zn-zero-divisor
:::

::: proposition prop:zn-zero-divisor-gcd (Zero divisors and the gcd)
Let $n \geq 2$ and $a \not\equiv 0 \pmod n$. Then $a$ is a zero divisor modulo $n$ if and only if $\gcd(a, n) > 1$.
:::

::: proof
Let $d = \gcd(a, n) > 1$ and $b = n/d$. Then $0 < b < n$, so $b \not\equiv 0$, and $ab = (a/d) n \equiv 0$. Conversely, let $\gcd(a, n) = 1$ and $ab \equiv 0$. Then $n \mid ab$, so $n \mid b$ by @lem:div-coprime-divides, and $b \equiv 0$.
:::

So for a prime $p$ there are no zero divisors, and every nonzero class has an inverse (@prop:inverse-mod-n). For a composite $n = rs$ with $1 < r, s < n$, the product $rs$ is 0 while $r$ and $s$ are not. Each nonzero class is either a zero divisor or has an inverse, never both, as the next section shows.

::: example ex:zn-tables-12 (The tables of $\mathbb{Z}/12\mathbb{Z}$)
In @fig:zn-opening the row of 5 reads $0, 5, 10, 3, 8, 1, 6, 11, 4, 9, 2, 7$. It holds every class once, so $5x = c$ has exactly one solution for each $c$, and $5 \cdot 5 = 1$. The row of 8 reads $0, 8, 4, 0, 8, 4, \dots$ and holds only the multiples of $4 = \gcd(8, 12)$. So $8x = c$ has four solutions when $4 \mid c$ and none otherwise. @sec:zn-linear proves this pattern for every row.
:::

::: pitfall pit:zn-cancel (Cancelling a zero divisor)
From $3 \cdot 4 \equiv 3 \cdot 8 \pmod{12}$ we may not conclude $4 \equiv 8$. Cancelling $a$ from $ab \equiv ac$ needs $\gcd(a, n) = 1$ (@cor:pc-cancel). In general $ab \equiv ac \pmod n$ gives only $b \equiv c \pmod{n/\gcd(a, n)}$, as @exr:zn-solve-linear asks you to show.
:::

::: check chk:zn-residues
1. Is $\{1, 3, 5, 7, 9, 11, 13\}$ a complete residue system modulo 7?
2. Find all zero divisors of $\mathbb{Z}/15\mathbb{Z}$, and for 6 find all $b \neq 0$ with $6b = 0$.
3. Modulo 12, is $\{5 r + 2 : r = 0, 1, \dots, 11\}$ a complete residue system? And $\{4 r + 2\}$?
:::
