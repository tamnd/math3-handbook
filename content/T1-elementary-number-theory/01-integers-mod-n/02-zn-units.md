---
title: The units
---

The classes with an inverse are the ones we can divide by. They are the centre of this volume: primitive roots in Chapter 2, quadratic residues in Chapters 3 and 4, and RSA in Chapter 11 all live among them.

::: definition def:zn-unit (Unit modulo n)
Let $n \geq 2$. A class $a$ of $\mathbb{Z}/n\mathbb{Z}$ is a **unit** modulo $n$ if $ab = 1$ for some class $b$. The set of units is $(\mathbb{Z}/n\mathbb{Z})^{\times}$.
:::

::: lean def:zn-unit
:::

A unit has exactly one inverse, by @prop:inverse-mod-n, and we write it $a^{-1}$. F1 found which classes are units. We state the result again in the new language.

::: proposition prop:zn-unit-iff-coprime (Units and the gcd)
Let $n \geq 2$. A class $a$ is a unit modulo $n$ if and only if $\gcd(a, n) = 1$. Each nonzero class of $\mathbb{Z}/n\mathbb{Z}$ is a unit or a zero divisor, and not both. So $(\mathbb{Z}/n\mathbb{Z})^{\times}$ has $\varphi(n)$ elements.
:::

::: proof
The first claim is @prop:inverse-mod-n. The second follows from it and @prop:zn-zero-divisor-gcd, since $\gcd(a, n)$ is either 1 or larger than 1. The classes coprime to $n$ are those of the $\varphi(n)$ numbers counted in @def:euler-phi.
:::

::: lean prop:zn-unit-iff-coprime
:::

So $\mathbb{Z}/p\mathbb{Z}$ for a prime $p$ has the $p - 1$ units $1, \dots, p - 1$, and every nonzero class can be divided by. Modulo 20 there are $\varphi(20) = 8$ units. @fig:zn-units-clock joins each to its inverse.

::: figure fig:zn-units-clock {fig=t1-zn-units-clock width=0.45}
The classes modulo 20 on a clock. The eight units (blue) are the classes coprime to 20. A chord joins each unit to its inverse: $3 \cdot 7 = 21$ and $13 \cdot 17 = 221$ are $1$ modulo 20. The units 1, 9, 11 and 19 (rings) are their own inverses.
:::

::: proposition prop:zn-units-closed (Products of units)
Let $n \geq 2$. If $a$ and $b$ are units modulo $n$, then so are $ab$ and $a^{-1}$, with $(ab)^{-1} = a^{-1} b^{-1}$ and $(a^{-1})^{-1} = a$.
:::

::: proof
$(ab)(a^{-1} b^{-1}) = (a a^{-1})(b b^{-1}) = 1$, since the product is commutative and associative. And $a^{-1} a = 1$ says that $a$ is an inverse of $a^{-1}$.
:::

::: lean prop:zn-units-closed
:::

## Reduced residue systems

In the proof of Euler's theorem (@prop:euler-theorem), F1 multiplied the numbers coprime to $n$ by $a$. That set has a name.

::: definition def:zn-reduced-system (Reduced residue system)
Let $n \geq 2$. A set of $\varphi(n)$ integers is a **reduced residue system** modulo $n$ if it contains exactly one integer from each class that is a unit modulo $n$.
:::

::: lean def:zn-reduced-system
:::

Modulo 12, $\{1, 5, 7, 11\}$ is a reduced residue system, and so is $\{1, 5, -5, -1\}$. Modulo a prime $p$, the numbers $1, 2, \dots, p - 1$ form one. If $\{r_1, \dots, r_n\}$ is a complete residue system, its elements coprime to $n$ form a reduced residue system.

::: proposition prop:zn-reduced-scale (Multiplying a reduced system)
Let $\{r_1, \dots, r_m\}$ be a reduced residue system modulo $n$, where $m = \varphi(n)$, and let $a$ be a unit modulo $n$. Then $\{a r_1, \dots, a r_m\}$ is a reduced residue system modulo $n$.
:::

::: proof
Each $a r_i$ is a unit, by @prop:zn-units-closed. If $a r_i \equiv a r_j$, then $r_i \equiv r_j$ by multiplying with $a^{-1}$, and so $i = j$. So the $m$ numbers lie in $m$ different unit classes, and there are only $m$ unit classes.
:::

This is the heart of the proof of Euler's theorem: multiply the $m$ congruences $a r_i \equiv r_{\sigma(i)}$, and cancel the unit $r_1 \cdots r_m$ to get $a^{\varphi(n)} \equiv 1 \pmod n$. In words, the map $x \mapsto ax$ permutes the units. The rows of the units in @fig:zn-opening show it for $n = 12$.

::: example ex:zn-reduce-exponent (Reducing an exponent)
Find $7^{2026} \bmod 30$. Since $\gcd(7, 30) = 1$ and $\varphi(30) = 8$, Euler's theorem gives $7^8 \equiv 1$. Now $2026 = 8 \cdot 253 + 2$, so $7^{2026} = (7^8)^{253} \cdot 7^2 \equiv 49 \equiv 19 \pmod{30}$.
:::

Euler's theorem gives $a^{\varphi(n)} \equiv 1$, but a smaller exponent often works too. Modulo 12, each unit satisfies $a^2 = 1$, although $\varphi(12) = 4$. The smallest such exponent for each $a$ is the order of $a$, the subject of Chapter 2.

::: check chk:zn-units
1. List the units modulo 18 and pair each with its inverse.
2. Find the inverse of 13 modulo 20 with @fig:zn-units-clock, and check it.
3. Find $11^{1001} \bmod 24$.
:::
