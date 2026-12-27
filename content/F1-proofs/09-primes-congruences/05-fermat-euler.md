---
title: Inverses, Fermat and Euler
---

Modulo 10, the number 3 has a partner: $3 \cdot 7 = 21 \equiv 1$. Multiplication by 7 undoes multiplication by 3, so 7 acts like $1/3$. The number 2 has no partner, because $2x$ is even and $2x - 1$ is odd, so 10 never divides $2x - 1$. This section finds out which numbers have partners, and then uses the partners to prove two old theorems about powers.

## Inverses modulo n

::: definition def:pc-inverse (Inverse modulo n)
Let $n \geq 2$. An integer $x$ is an inverse of $a$ modulo $n$ if $ax \equiv 1 \pmod{n}$. We call such an $x$ a **modular inverse** of $a$.
:::

::: lean def:pc-inverse
:::

::: proposition prop:inverse-mod-n (Inverses modulo n)
Let $n \geq 2$. An integer $a$ has an inverse modulo $n$ if and only if $\gcd(a, n) = 1$. The inverse is unique modulo $n$: if $ax \equiv 1$ and $ay \equiv 1$, then $x \equiv y \pmod{n}$.
:::

::: proof
Let $\gcd(a, n) = 1$. By Bézout's identity (@thm:bezout) there are integers $x$ and $y$ with $ax + ny = 1$. Then $ax - 1 = -ny$, so $ax \equiv 1 \pmod{n}$.

Conversely, let $ax \equiv 1 \pmod{n}$, so that $ax - 1 = nk$ for some $k$. Let $d = \gcd(a, n)$. Then $d$ divides $a$ and $n$, so $d$ divides $ax - nk = 1$. Thus $d = 1$.

For uniqueness, multiply $ay \equiv 1$ by $x$. Then $x \equiv x(ay) = (ax)y \equiv y \pmod{n}$ by @prop:pc-congruence-arithmetic.
:::

::: lean prop:inverse-mod-n
:::

The proof is a recipe: Euclid's algorithm, run backwards, gives the inverse. For example, find the inverse of 17 modulo 60. Euclid's algorithm gives $60 = 3 \cdot 17 + 9$, $17 = 1 \cdot 9 + 8$ and $9 = 1 \cdot 8 + 1$. Backwards, $1 = 9 - 8 = 9 - (17 - 9) = 2 \cdot 9 - 17 = 2(60 - 3 \cdot 17) - 17 = 2 \cdot 60 - 7 \cdot 17$. So $17 \cdot (-7) \equiv 1$, and the inverse is $-7 \equiv 53 \pmod{60}$. Check: $17 \cdot 53 = 901 = 15 \cdot 60 + 1$.

@fig:units-mod-10 shows the classes modulo 10 that have inverses. They are 1, 3, 7 and 9, the classes coprime to 10. Here 3 and 7 are inverses of each other, and 1 and 9 are their own inverses, since $9 \cdot 9 = 81 \equiv 1$.

::: figure fig:units-mod-10 {fig=f1-units-mod-10 width=0.4}
The ten classes modulo 10. Only 1, 3, 7 and 9, in colour, have inverses. The chord joins the inverse pair 3 and 7, and the loops mark that 1 and 9 are their own inverses. The hollow classes share a factor 2 or 5 with 10.
:::

With an inverse you can cancel. This repairs @pit:pc-no-division in the case where the factor is coprime to $n$.

::: corollary cor:pc-cancel (Cancelling a coprime factor)
If $\gcd(a, n) = 1$ and $ab \equiv ac \pmod{n}$, then $b \equiv c \pmod{n}$.
:::

::: proof
Let $x$ be an inverse of $a$ (@prop:inverse-mod-n). Multiply both sides by $x$: $b \equiv (xa)b = x(ab) \equiv x(ac) = (xa)c \equiv c \pmod{n}$.
:::

::: lean cor:pc-cancel
:::

## Fermat's little theorem

Look at the powers of 3 modulo 7 again: $3^6 \equiv 1$. Try 2: $2^6 = 64 = 9 \cdot 7 + 1$, so $2^6 \equiv 1$ too. Try 5: $5^2 = 25 \equiv 4$, $5^3 \equiv 20 \equiv 6$, and $5^6 \equiv 6^2 = 36 \equiv 1$. In 1640 Pierre de Fermat saw that this is a law.

::: theorem thm:fermat-little (Fermat's little theorem)
Let $p$ be a prime, and let $a$ be an integer with $p \nmid a$. Then $a^{p-1} \equiv 1 \pmod{p}$.
:::

::: lean thm:fermat-little
:::

The proof rests on one observation, which @fig:multiplication-mod-7 shows for $p = 7$. Each row of the multiplication table modulo 7 holds the numbers $1, 2, \dots, 6$, each once, in a new order.

::: figure fig:multiplication-mod-7 {fig=f1-multiplication-mod-7 width=0.42}
The multiplication table modulo 7 on the classes 1 to 6. The shade shows the value. Each row is a permutation of $1, \dots, 6$. The framed row of 3 reads 3, 6, 2, 5, 1, 4.
:::

::: proof
Since $p$ is prime and $p \nmid a$, $\gcd(a, p) = 1$. Look at the $p - 1$ numbers
$$ a \cdot 1, \; a \cdot 2, \; \dots, \; a \cdot (p - 1) . $$
None of them is $\equiv 0$, since $p \nmid a$ and $p \nmid k$ for $1 \leq k \leq p - 1$ (@thm:euclid-lemma). No two of them are congruent: if $ak \equiv al$, then $k \equiv l$ by @cor:pc-cancel, and so $k = l$. So their remainders are $p - 1$ different numbers from $1, \dots, p - 1$, which means all of them, in some order. Multiply the two lists:
$$ a^{p-1} \cdot (p - 1)! \equiv (p - 1)! \pmod{p} . $$
The factor $(p - 1)!$ is a product of numbers that $p$ does not divide, so $p \nmid (p-1)!$ by Euclid's lemma. Cancel it with @cor:pc-cancel, and $a^{p-1} \equiv 1$ remains.
:::

This is **Fermat's little theorem**. Multiply both sides by $a$ to get a form that holds for every integer $a$, also when $p \mid a$:
$$ a^p \equiv a \pmod{p} . $$
There is a second proof of this form, by counting. Make strings of $p$ beads, each bead in one of $a$ colours. There are $a^p$ strings. Exactly $a$ of them use one colour only. Join the two ends of each other string into a ring, and turn the ring. When $p$ is prime, a ring that uses two or more colours looks different in each of its $p$ positions, so the other strings fall into groups of $p$. Thus $p \mid a^p - a$. @fig:necklaces shows the groups for $a = 2$ and $p = 3$ or $p = 5$. @exr:pc-necklace-proof asks you to write the proof in full.

::: figure fig:necklaces {fig=f1-necklaces width=0.95}
Strings of beads in two colours, $a = 2$. (a) The $2^3 = 8$ strings of three beads. One is all hollow and one is all in colour. The other six fall into two groups of three rotations. (b) For five beads, $2^5 - 2 = 30$ strings fall into six groups of five. Each ring stands for its group.
:::

## Euler's theorem

Fermat's theorem needs a prime modulus. Leonhard Euler found the form for any $n$. In it, $p - 1$ becomes the number of classes that have inverses.

::: definition def:euler-phi (Euler's phi function)
For $n \geq 1$, let $\varphi(n)$ be the number of integers $k$ with $1 \leq k \leq n$ and $\gcd(k, n) = 1$. This is **Euler's phi function**.
:::

::: lean def:euler-phi
:::

For example $\varphi(10) = 4$, counting 1, 3, 7 and 9, and $\varphi(12) = 4$, counting 1, 5, 7 and 11. For a prime $p$, each of $1, \dots, p - 1$ is coprime to $p$, so $\varphi(p) = p - 1$. By @prop:inverse-mod-n, $\varphi(n)$ is the number of classes modulo $n$ that have an inverse.

::: proposition prop:euler-theorem (Euler's theorem)
Let $n \geq 2$ and $\gcd(a, n) = 1$. Then $a^{\varphi(n)} \equiv 1 \pmod{n}$.
:::

::: proof
Repeat the proof of Fermat's theorem with fewer numbers. Let $r_1, \dots, r_m$, with $m = \varphi(n)$, be the numbers from 1 to $n$ that are coprime to $n$. The numbers $ar_1, \dots, ar_m$ are coprime to $n$ too (@thm:euclid-lemma). No two of them are congruent, by @cor:pc-cancel. So their remainders are $r_1, \dots, r_m$ in some order, and
$$ a^m \cdot r_1 \cdots r_m \equiv r_1 \cdots r_m \pmod{n} . $$
The product $r_1 \cdots r_m$ is coprime to $n$, so we can cancel it, and $a^m \equiv 1$ remains.
:::

::: lean prop:euler-theorem
:::

This is **Euler's theorem**. For $n = p$ prime it is Fermat's theorem. For $n = 10$ it says that $a^4 \equiv 1 \pmod{10}$ when $a$ is odd and not a multiple of 5. That is why the last digit of $7^{100}$ in @ex:pc-last-digit is 1. Now @pit:pc-no-division makes sense: when $\gcd(a, n) = 1$, exponents of $a$ can be reduced modulo $\varphi(n)$, not modulo $n$.

## Computing large powers

Euler's theorem does not help when the exponent is smaller than $\varphi(n)$, or when $\gcd(a, n) > 1$. A computer then uses repeated squaring. To find $3^{100} \bmod 7$, square again and again: $3^2 \equiv 2$, $3^4 \equiv 4$, $3^8 \equiv 2$, $3^{16} \equiv 4$, $3^{32} \equiv 2$, $3^{64} \equiv 4$. Since $100 = 64 + 32 + 4$, we get $3^{100} = 3^{64} \cdot 3^{32} \cdot 3^4 \equiv 4 \cdot 2 \cdot 4 = 32 \equiv 4 \pmod{7}$, as in @ex:pc-powers-of-three. The binary digits of the exponent tell which squares to multiply.

::: algorithm alg:modpow (Square and multiply)
1. given integers $a \geq 0$, $k \geq 0$ and $n \geq 2$
2. let $r = 1$ and $s = a \bmod n$
3. while $k > 0$
4. | if $k$ is odd, replace $r$ with $rs \bmod n$
5. | replace $s$ with $s^2 \bmod n$, and $k$ with $\lfloor k/2 \rfloor$
6. return $r$, which is $a^k \bmod n$
:::

::: lean alg:modpow
:::

At each step $r \cdot s^k \bmod n$ stays the same, and at the end $k = 0$, so $r$ is the answer. The loop runs once for each binary digit of $k$, so a 600-digit exponent needs about 2000 steps, not $10^{600}$. In Go the products can exceed 64 bits, so the program uses a 128-bit product for each step.

```go file=examples/F1/modpow/modpow.go region=modpow
// Pow returns a^k mod n for n >= 1. It reads the bits of k from the right:
// each step squares the power a^(2^i), and multiplies it into the result
// when bit i of k is 1. So it makes about 2 log2(k) multiplications.
func Pow(a, k, n uint64) uint64 {
    result := 1 % n
    a %= n
    for k > 0 {
        if k&1 == 1 {
            result = mulMod(result, a, n)
        }
        a = mulMod(a, a, n)
        k >>= 1
    }
    return result
}
```

::: pitfall pit:pc-fermat-converse
The converse of Fermat's theorem is false. If $a^{n-1} \equiv 1 \pmod{n}$, then $n$ need not be prime. The smallest case with $a = 2$ is $n = 341 = 11 \cdot 31$, where $2^{340} \equiv 1 \pmod{341}$. Worse, $561 = 3 \cdot 11 \cdot 17$ satisfies $a^{560} \equiv 1 \pmod{561}$ for every $a$ coprime to 561. Such numbers are called Carmichael numbers. A test based on Fermat's theorem can prove that a number is composite, but it cannot prove that a number is prime.
:::

::: check chk:pc-fermat
1. Find the inverse of 4 modulo 9.
2. Which classes modulo 12 have inverses? What is the inverse of each?
3. Find $5^{100} \bmod 13$.
4. Compute $\varphi(15)$.
:::
