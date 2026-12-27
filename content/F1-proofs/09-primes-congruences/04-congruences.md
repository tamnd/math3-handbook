---
title: Congruences
---

Today is Tuesday. What day of the week is it in 100 days? You do not need a calendar. Each 7 days bring back Tuesday, and $100 = 14 \cdot 7 + 2$, so in 100 days it is 2 days after Tuesday: Thursday. Only the remainder of 100 on division by 7 matters. Chapter 6 gave this idea a name, congruence modulo $n$, and showed that it is an equivalence relation (@ex:rel-congruence). This section turns it into a tool for computation.

## Congruence and remainders

::: definition def:congruence (Congruence modulo n)
Let $n \geq 1$. Two integers $a$ and $b$ are **congruent** modulo $n$ if $n \mid a - b$. We write $a \equiv b \pmod{n}$.
:::

::: lean def:congruence
:::

So $100 \equiv 2 \pmod{7}$, since $100 - 2 = 98 = 7 \cdot 14$. Also $-1 \equiv 6 \pmod{7}$, and $10 \equiv 1 \pmod{9}$. Every integer is congruent to every other modulo 1. Two numbers are congruent modulo 2 when both are even or both are odd. The next proposition says that congruence is the same as "same remainder", which is the form you used for the days of the week.

::: proposition prop:pc-same-remainder (Congruence means same remainder)
Let $n \geq 1$. Then $a \equiv b \pmod{n}$ if and only if $a \bmod n = b \bmod n$. In particular, each integer is congruent to exactly one of $0, 1, \dots, n - 1$, namely its remainder.
:::

::: proof
Write $a = qn + r$ and $b = q'n + r'$ with $0 \leq r, r' < n$ (@thm:division-algorithm). Then $a - b = (q - q')n + (r - r')$. If $r = r'$, then $n \mid a - b$. Conversely, if $n \mid a - b$, then $n \mid r - r'$. But $-n < r - r' < n$, and the only multiple of $n$ in this range is 0, so $r = r'$.
:::

::: lean prop:pc-same-remainder
:::

::: definition def:residue-class (Residue classes)
Let $n \geq 1$. The **residue class** of an integer $a$ modulo $n$ is the set
$$ [a] = \{ b \in \mathbb{Z} : b \equiv a \pmod{n} \} = \{ \dots, a - 2n, a - n, a, a + n, a + 2n, \dots \} . $$
:::

::: lean def:residue-class
:::

The residue classes are the equivalence classes of congruence modulo $n$ (@def:equivalence-class). By @prop:pc-same-remainder there are exactly $n$ of them, $[0], [1], \dots, [n - 1]$, and they form the set $\mathbb{Z}_n$ of @ex:rel-integers-mod-n. Modulo 7 the class $[2]$ is $\{\dots, -12, -5, 2, 9, 16, \dots\}$: all the days that fall on a Thursday when day 0 is a Tuesday.

## Arithmetic with congruences

You may replace a number by a congruent one in sums, products and powers. Chapter 6 checked this for sums and products (@ex:rel-addition-mod-n). Here it is with powers added.

::: proposition prop:pc-congruence-arithmetic (Rules of congruences)
Let $a \equiv a' \pmod{n}$ and $b \equiv b' \pmod{n}$. Then

1. $a + b \equiv a' + b' \pmod{n}$;
2. $ab \equiv a'b' \pmod{n}$;
3. $a^k \equiv a'^k \pmod{n}$ for each $k \in \mathbb{N}$.
:::

::: proof
Write $a - a' = ns$ and $b - b' = nt$.

1. $(a + b) - (a' + b') = n(s + t)$.
2. $ab - a'b' = a(b - b') + (a - a')b' = n(at + sb')$.
3. By induction on $k$. For $k = 0$ both sides are 1. If $a^k \equiv a'^k$, then part 2, applied to this congruence and to $a \equiv a'$, gives $a^{k+1} \equiv a'^{k+1}$.
:::

::: lean prop:pc-congruence-arithmetic
:::

With these rules you can reduce at each step and keep the numbers small.

::: example ex:pc-last-digit (A last digit)
What is the last digit of $7^{100}$? The last digit is the remainder modulo 10. Compute the powers of 7 modulo 10: $7^1 \equiv 7$, $7^2 = 49 \equiv 9$, $7^3 \equiv 9 \cdot 7 = 63 \equiv 3$, and $7^4 \equiv 3 \cdot 7 = 21 \equiv 1$. So $7^{100} = (7^4)^{25} \equiv 1^{25} = 1 \pmod{10}$, and the last digit is 1. The number $7^{100}$ has 85 digits, and we never wrote it down.
:::

::: example ex:pc-powers-of-three (Powers of 3 modulo 7)
The powers of 3 modulo 7 are $1, 3, 2, 6, 4, 5$, and then $3^6 \equiv 1$, so they repeat. @fig:clock-mod-7 draws them on a clock with 7 hours. Since $100 = 16 \cdot 6 + 4$, we get $3^{100} = (3^6)^{16} \cdot 3^4 \equiv 3^4 \equiv 4 \pmod{7}$.
:::

::: figure fig:clock-mod-7 {fig=f1-clock-mod-7 width=0.45}
The integers modulo 7 on a clock. The arrows join the powers $3^0, 3^1, \dots, 3^5$, which are 1, 3, 2, 6, 4 and 5. The next step brings the walk back to 1, since $3^6 \equiv 1 \pmod{7}$. Every nonzero hour is on the walk.
:::

::: example ex:pc-casting-out-nines (The test for 9)
Since $10 \equiv 1 \pmod{9}$, also $10^k \equiv 1 \pmod{9}$ for each $k$. So a number with the decimal digits $d_k \dots d_0$ (@def:base-representation) satisfies
$$ d_k 10^k + \dots + d_1 10 + d_0 \equiv d_k + \dots + d_1 + d_0 \pmod{9} . $$
A number is congruent to the sum of its digits modulo 9. For example $2026 \equiv 2 + 0 + 2 + 6 = 10 \equiv 1 \pmod{9}$, and indeed $2026 = 9 \cdot 225 + 1$. In particular, $9 \mid n$ exactly when 9 divides the sum of the digits of $n$.
:::

::: pitfall pit:pc-no-division
Congruences can be added and multiplied, but not divided. From $2 \cdot 3 \equiv 2 \cdot 0 \pmod{6}$ you may not cancel the 2: $3 \not\equiv 0 \pmod{6}$. @sec:fermat-euler shows that you may cancel a factor that is coprime to $n$. Exponents cannot be reduced modulo $n$ either: $2^{10} = 1024 \equiv 2 \pmod{7}$, but $2^{3} = 8 \equiv 1 \pmod{7}$, though $10 \equiv 3 \pmod{7}$. Exponents modulo 7 are reduced modulo 6, as @sec:fermat-euler explains.
:::

::: check chk:pc-congruences
1. Which of these hold: $39 \equiv 4 \pmod{7}$, $-3 \equiv 11 \pmod{7}$, $100 \equiv 1 \pmod{11}$?
2. Find the remainder of $2^{20}$ on division by 7.
3. Find the last digit of $3^{2026}$.
4. Prove that $n^2 \equiv 0$ or $n^2 \equiv 1 \pmod{4}$ for each integer $n$.
:::
