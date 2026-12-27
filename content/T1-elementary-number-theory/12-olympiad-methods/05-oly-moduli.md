---
title: Choosing a modulus
---

Many olympiad equations have no solutions because the two sides never agree modulo some number $m$. The work is in finding $m$. A good modulus makes the powers in the equation take only a few values.

## Small tables

The squares modulo 3, 4, 8 and 16 are
$$
\{0, 1\}, \quad \{0, 1\}, \quad \{0, 1, 4\}, \quad \{0, 1, 4, 9\} ,
$$
and the fourth powers modulo 16 are only 0 and 1. So a sum of two squares is never $3 \pmod 4$, a sum of three squares is never $7 \pmod 8$, and a sum of at most fourteen fourth powers is never $15 \pmod{16}$. For cubes the best small moduli are 7 and 9.

::: proposition prop:oly-cubes-mod-9 (Cubes modulo 7 and 9)
For every integer $x$, the cube $x^3$ is $0$, $1$ or $-1$ modulo 7, and also modulo 9.
:::

::: proof
Let $m = 7$ or $m = 9$. Both moduli have primitive roots, and $\varphi(m) = 6$ in both cases. If $\gcd(x, m) = 1$, then $(x^3)^2 = x^6 \equiv 1 \pmod m$ by Euler's theorem. In a cyclic group the only elements with square 1 are $1$ and $-1$, so $x^3 \equiv \pm 1$. If $7 \mid x$, then $x^3 \equiv 0 \pmod 7$. If $3 \mid x$, then $27 \mid x^3$, so $x^3 \equiv 0 \pmod 9$.
:::

::: lean prop:oly-cubes-mod-9
:::

@fig:oly-cubes-mod-9 shows the two maps $x \mapsto x^3$.

::: figure fig:oly-cubes-mod-9 {fig=t1-oly-cubes-mod-9 width=0.85}
The map $x \mapsto x^3$ modulo 7 (left) and modulo 9 (right). Each arrow goes from a residue $x$ on the top row to $x^3$ on the bottom row. All arrows land on $0$, $1$ or $-1$.
:::

The reason in the proof is general. If the units modulo $m$ form a cyclic group of order $\varphi(m)$, then the $k$th powers of the units form a subgroup of index $\gcd(k, \varphi(m))$. So we want $k$ to share a large factor with $\varphi(m)$. If the group is not cyclic, the exponent $\lambda_C(m)$ of @def:ord-carmichael is what counts: a $k$th power of a unit has order dividing $\lambda_C(m)/\gcd(k, \lambda_C(m))$. For squares, $\lambda_C(8) = 2$ makes every odd square $1 \pmod 8$. For fourth powers, $\lambda_C(16) = 4$ makes every odd fourth power $1 \pmod{16}$. For fifth powers, the prime 11 has $\varphi(11) = 10$, and the fifth powers modulo 11 are only $0$ and $\pm 1$. In short, for $k$th powers, try a prime $p \equiv 1 \pmod k$ or a prime power with $\lambda_C(m)$ a small multiple of $k$.

::: example ex:oly-three-cubes (Sums of three cubes)
By @prop:oly-cubes-mod-9, a sum $x^3 + y^3 + z^3$ is a sum of three numbers from $\{0, 1, -1\}$ modulo 9, so it lies in $\{0, \pm 1, \pm 2, \pm 3\}$. Hence no integer $n \equiv \pm 4 \pmod 9$ is a sum of three cubes. No congruence rules out any other $n$, and it is conjectured that every other $n$ is a sum of three cubes. The last two cases below 100 were found by computer: Booker found in 2019 that
$$
33 = 8866128975287528^3 + (-8778405442862239)^3 + (-2736111468807040)^3
$$
[@booker2019], and Booker and Sutherland found 42 in 2021 [@booker2021].
:::

## When no modulus works

A congruence can only show that an equation has no solutions. If the equation has solutions, no modulus rules it out, and the congruence must be combined with a size argument or a factorization. Find all positive integers $x$, $y$ with
$$
3^x - 2^y = 1 .
$$
The solutions $(1, 1)$ and $(2, 3)$ show that a congruence cannot finish the proof. If $y = 1$, then $x = 1$. If $y \geq 2$, then $3^x \equiv 1 \pmod 4$, so $x$ is even, $x = 2t$. Then
$$
(3^t - 1)(3^t + 1) = 2^y ,
$$
so both factors are powers of 2 that differ by 2. They must be 2 and 4, so $t = 1$ and $(x, y) = (2, 3)$.

Here the congruence modulo 4 found the factorization, and the size of the factors finished the proof. Catalan stated in 1844 that 8 and 9 are the only consecutive powers [@catalan1844]. Mihăilescu proved it in 2002, with an argument from cyclotomic fields [@mihailescu2004].

::: check chk:oly-moduli
1. Show that $x^3 + y^3 = 7z + 3$ has no solution in integers.
2. Show that $x^2 + y^2 + z^2 = 8w + 7$ has no solution in integers.
3. Find all integers $x \geq 1$ and $y \geq 0$ with $2^x - 3^y = 1$.
:::
