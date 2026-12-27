---
title: Which primes are sums of two squares
---

A number $n$ is a **sum of two squares** if $n = x^2 + y^2$ for some integers $x$ and $y$. Zero is allowed, so every square is one. Since $(-x)^2 = x^2$, we may take $x, y \geq 0$ when we only ask whether $n$ is such a sum.

## Fermat's claim

In a letter to Mersenne of 25 December 1640, Fermat stated that every prime $p \equiv 1 \pmod 4$ is a sum of two squares in exactly one way [@weil1984]. He gave no proof. Euler found the first one, after years of work, around 1749. The primes $p \equiv 3 \pmod 4$ are never such sums, by a short argument modulo 4. A square is $0$ or $1$ modulo 4, so $x^2 + y^2$ is $0$, $1$ or $2$ modulo 4, and never $3$. @fig:sqs-two-squares-primes shows the split for $p < 200$.

::: figure fig:sqs-two-squares-primes {fig=t1-sqs-two-squares-primes width=0.85}
The primes $p = x^2 + y^2 < 200$ as points $(x, y)$ with $x \geq y \geq 1$, on or below the line $y = x$ and inside the circle of radius $\sqrt{200}$. They are 2 (orange) and the 21 primes $p \equiv 1 \pmod 4$. The 24 primes $p \equiv 3 \pmod 4$ below 200 have no point.
:::

## Thue's lemma

The proof below finds $x$ and $y$ by the pigeonhole principle. Its main step works for any prime and any multiplier $a$.

::: theorem thm:sqs-thue (Thue's lemma)
Let $p$ be a prime and let $a$ be an integer with $p \nmid a$. Then there are integers $x$ and $y$ with
$$
a x \equiv y \pmod p, \qquad 0 < |x| < \sqrt p, \qquad 0 < |y| < \sqrt p .
$$
:::

::: proof
Let $m = \lfloor \sqrt p \rfloor$. A prime is not a square, so $m < \sqrt p < m + 1$. Consider the $(m + 1)^2$ pairs $(u, v)$ with $0 \leq u, v \leq m$, and the residue of $a u - v$ modulo $p$ for each pair. There are $(m + 1)^2 > p$ pairs and only $p$ residues. By the pigeonhole principle (@cor:card-pigeonhole), two different pairs $(u_1, v_1)$ and $(u_2, v_2)$ give the same residue. Let $x = u_1 - u_2$ and $y = v_1 - v_2$. Then $a x \equiv y \pmod p$, and $|x|, |y| \leq m < \sqrt p$. If $x = 0$, then $p \mid y$ with $|y| < p$, so $y = 0$, and the two pairs are equal. If $y = 0$, then $p \mid a x$, so $p \mid x$ by Euclid's lemma, and again $x = 0$ and $y = 0$. So $x \neq 0$ and $y \neq 0$.
:::

This is **Thue's lemma**, named after the Norwegian mathematician Axel Thue. @fig:sqs-thue-box shows the box of pairs for $p = 13$ and $a = 5$.

::: figure fig:sqs-thue-box {fig=t1-sqs-thue-box width=0.6}
The 16 pairs $(u, v)$ with $0 \leq u, v \leq 3$ for $p = 13$ and $a = 5$, each labelled with $5u - v \bmod 13$. There are only 13 residues, so two pairs collide. The pairs $(0, 0)$ and $(3, 2)$ both give 0, so $x = 3$, $y = 2$ and $5 \cdot 3 \equiv 2 \pmod{13}$.
:::

## The theorem

::: theorem thm:sqs-two-squares-prime (Primes that are sums of two squares)
An odd prime $p$ is a sum of two squares if and only if $p \equiv 1 \pmod 4$. The prime $2 = 1^2 + 1^2$ is one too.
:::

::: proof
If $p \equiv 3 \pmod 4$, it is not a sum of two squares, by the argument modulo 4. Let $p \equiv 1 \pmod 4$. Then $-1$ is a square modulo $p$ (@sec:qres-minus-one-two), so there is an $a$ with $a^2 \equiv -1 \pmod p$, and $p \nmid a$. Thue's lemma gives $x$ and $y$ with $a x \equiv y \pmod p$ and $0 < |x|, |y| < \sqrt p$. Then
$$
x^2 + y^2 \equiv x^2 + a^2 x^2 = (1 + a^2) x^2 \equiv 0 \pmod p ,
$$
while $0 < x^2 + y^2 < 2p$. The only multiple of $p$ in this range is $p$, so $p = x^2 + y^2$.
:::

::: lean thm:sqs-two-squares-prime
:::

This result is the **two-square theorem**, or Fermat's two-square theorem. For $p = 13$, we take $a = 5$, since $5^2 = 25 \equiv -1$. The box of @fig:sqs-thue-box gives $x = 3$, $y = 2$, and indeed $13 = 3^2 + 2^2$.

The proof finds $x$ and $y$ by a search over about $p$ pairs, which is slow for large $p$. @sec:sqs-gaussian gives a fast method. Fermat's uniqueness claim also holds: apart from order and signs, $p = x^2 + y^2$ in only one way (@exr:sqs-uniqueness).

::: check chk:sqs-two-primes
1. Write 29, 37 and 41 as sums of two squares.
2. Run the proof for $p = 17$ with $a = 4$: find $x, y$ with $4x \equiv y \pmod{17}$ and $0 < |x|, |y| < \sqrt{17}$.
3. Where does the proof fail for $p \equiv 3 \pmod 4$?
:::
