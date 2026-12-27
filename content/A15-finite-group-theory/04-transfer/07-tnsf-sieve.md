---
title: The sieve of orders
---

Which numbers up to 1000 can be the order of a nonabelian simple group? A3 did this up to 60 with the Sylow theorems (@prop:syl-not-simple). Now we have stronger tests. Each test only needs the number, and not the group. So we can write the tests down as a program and see how far they go.

## The tests

Let $G$ be a nonabelian simple group of order $n$. For a prime $p$ that divides $n$ let $p^e$ be the largest power of $p$ in $n$, and let $n_p$ be the number of Sylow $p$-subgroups. A *candidate* for $p$ is a divisor $d$ of $n/p^e$ that is 1 modulo $p$. By @thm:syl-third $n_p$ is a candidate, and $n_p \ne 1$ since $G$ is simple.

There is one more condition. The group $G$ acts on its $d = n_p$ Sylow $p$-subgroups by conjugation. The action is transitive and $G$ is simple, so the homomorphism $G \to S_d$ is injective. Its image lies in $A_d$, since $G$ has no subgroup of index 2. Hence $n$ divides $d!/2$. The same holds for every subgroup of index $d > 1$ in $G$.

::: algorithm alg:tnsf-sieve (Sieve for the orders of simple groups) {lean="none: checked by the Go tests"}
Input: an integer $n > 1$. Output: "removed" with the number of a test, or "left". If $n$ is removed, there is no nonabelian simple group of order $n$.

1. *Prime powers.* If $n$ is a power of a prime, remove it.
2. *Sylow.* If for some prime $p$ the number 1 is the only candidate, remove $n$.
3. *Index.* For each $p$ keep only the candidates $d > 1$ such that $n$ divides $d!/2$. If for some $p$ no candidate is left, remove $n$.
4. *Transfer.* For each $p$ with $e = 1$ compute the greatest common divisors of $n/(dp)$ and $p - 1$, for all candidates $d$ that are left. For each $p$ with $e = 2$ do the same with $n/(dp^2)$ and $(p-1)(p^2-1)$. If for some $p$ all of them are 1, remove $n$.
5. *Two primes.* If $n$ has only two prime divisors, remove it.
6. Otherwise $n$ is left.
:::

Why is each step right? A group of prime power order has a nontrivial center, so step 1 is right. We have seen steps 2 and 3, and step 5 is Burnside's theorem on two primes, @thm:bpq-burnside. In step 4 let $P$ be a Sylow $p$-subgroup of order $p$ or $p^2$. It is abelian, so $P \le C_G(P)$. The index $|N_G(P) : C_G(P)|$ divides $|N_G(P) : P| = n/(dp^e)$, and it is prime to $p$. It also divides $|\operatorname{Aut}(P)|$, which is $p - 1$, $p(p-1)$ or $p(p-1)(p^2-1)$. If the greatest common divisor is 1 for each $d$, then $N_G(P) = C_G(P)$. By @thm:tnsf-burnside $G$ has a normal $p$-complement, and it is not simple.

## What the sieve leaves

The program of the chapter gives this result for the 999 numbers from 2 to 1000, see also @fig:tnsf-sieve. Each number is counted at the first test that removes it.

| Test | Numbers removed | First examples |
| --- | --- | --- |
| Prime powers | 193 | 2, 3, 4, 5, 7 |
| Sylow | 714 | 6, 10, 14, 15, 18 |
| Index | 33 | 12, 24, 36, 48, 72 |
| Transfer | 33 | 30, 56, 90, 105, 132 |
| Two primes | 5 | 288, 432, 576, 800, 864 |
| Left | 21 | 60, 120, 168, 180, 264 |

The 21 numbers are
$$
\begin{gathered} \mathbf{60},\ 120,\ \mathbf{168},\ 180,\ 264,\ 336,\ \mathbf{360},\ 420,\ 480,\ \mathbf{504},\ 528, \\ 560,\ 612,\ \mathbf{660},\ 672,\ 720,\ 756,\ 760,\ 792,\ 840,\ 960 . \end{gathered}
$$ {#eq:tnsf-survivors}
For the five bold numbers there is a simple group: $A_5$, $\mathrm{PSL}_2(7)$, $A_6$, $\mathrm{PSL}_2(8)$ and $\mathrm{PSL}_2(11)$. Chapter 8 proves that the groups $\mathrm{PSL}_2(q)$ in this list are simple. The other 16 numbers are not orders of simple groups, but each needs an argument about the group. We do 120 below, and 264, 420 and 756 are exercises. The complete result up to 660 is due to Hölder and Cole [@holder1892; @cole1892; @cole1893]. Burnside went on from 660 to 1092 and found no further order in between [@burnside1895].

::: figure fig:tnsf-sieve {fig=a15-tnsf-sieve width=1.0}
The numbers from 1 to 1000 in twenty rows of fifty, the first row on top. Empty cells: prime powers and the number 1. Light cells: removed by Sylow. The marks stand for the index test, the transfer test, the test for two primes and the 21 numbers that are left.
:::

Nearly all numbers fall to the first two tests, and one sees in @fig:tnsf-sieve that the rest are numbers with many divisors. A number with many divisors has many candidates. That is why 60, 120, 180, 360, 420, 720 and 840 are hard.

::: example ex:tnsf-order-1092 (An order that is left with a reason)
For $n = 1092 = 4 \cdot 3 \cdot 7 \cdot 13$ the only candidate for $p = 13$ is $d = 14$, and for $p = 7$ it is $d = 78$. For $p = 13$ we get $n/(14 \cdot 13) = 6$. The greatest common divisor of 6 and 12 is 6, and the transfer test says nothing. For $p = 7$ we get $n/(78 \cdot 7) = 2$, and the greatest common divisor of 2 and 6 is 2. For $p = 3$ there are five candidates after the index test, and for $d = 13$ the number is 28, with greatest common divisor 2. For $p = 2$ and $d = 13$ we compare 21 with $1 \cdot 3$ and get 3. So 1092 passes all tests. It must pass, because $\mathrm{PSL}_2(13)$ is a simple group of this order. In it a Sylow 13-subgroup has 14 conjugates, with a normalizer of order 78.
:::

## Simple groups of small order

What remains between 60 and 168? One number of the list is 60, and there we want to know the group. The tool is a statement on the alternating groups.

::: lemma lem:tnsf-index-six (Subgroups of index n in the alternating group) {lean="none: not in Mathlib in this form"}
Let $n \ge 5$, and let $H$ be a subgroup of index $n$ in $A_n$. Then $H \cong A_{n-1}$.
:::

::: proof
Let $A_n$ act on the $n$ cosets of $H$. By @thm:alt-an-simple the group $A_n$ is simple, so the homomorphism $\rho : A_n \to S_n$ is injective. Its image has index 2 in $S_n$, so it is normal, and by @cor:alt-normal-sn it is $A_n$. The subgroup $H$ is the stabilizer of the coset $H$. So $\rho(H)$ is the stabilizer of one point in $A_n$, and this is a copy of $A_{n-1}$.
:::

::: theorem thm:tnsf-below-168 (Simple groups of order below 168) {lean="none: not in Mathlib"}
Let $G$ be a nonabelian simple group of order less than 168. Then $G \cong A_5$.
:::

::: proof
By @prop:syl-not-simple we have $|G| \ge 60$. From 60 to 167 the first two tests of @alg:tnsf-sieve leave thirteen numbers. The table gives for eleven of them a prime $p$ and the candidates $d > 1$ for this prime.

| $n$ | $p$ | $d$ | Reason |
| --- | --- | --- | --- |
| 72, 108 | 3 | 4 | $4!/2 = 12$ |
| 96 | 2 | 3 | $3!/2 = 3$ |
| 80, 160 | 2 | 5 | $5!/2 = 60$ |
| 112 | 2 | 7 | $7!/2 = 2520$ is not a multiple of 16 |
| 150 | 5 | 6 | $6!/2 = 360$ |
| 90 | 5 | 6 | $\lvert N_G(P) \rvert = 15$, and 3 is prime to 4 |
| 105 | 7 | 15 | $N_G(P) = P$ |
| 132 | 11 | 12 | $N_G(P) = P$ |
| 144 | 3 | 4, 16 | $4!/2 = 12$, and $N_G(P) = P$ for $d = 16$ |

In the first five rows $n$ does not divide $d!/2$. In the others, for the last $d$, the Sylow subgroup $P$ has order $p$ or $p^2$ and is central in its normalizer. So @thm:tnsf-burnside gives a normal $p$-complement. There are two numbers left.

*Order 120.* The only candidate for $p = 5$ is 6. So $G$ would be isomorphic to a subgroup of $A_6$, of index $360/120 = 3$. But $A_6$ is simple, and by @prop:act-coset-action a subgroup of index 3 would give an injective homomorphism $A_6 \to S_3$. This is impossible.

*Order 60.* Again there are 6 Sylow 5-subgroups. So $G$ is isomorphic to a subgroup of $A_6$, now of index $360/60 = 6$. By @lem:tnsf-index-six $G \cong A_5$.
:::

The number 168 is the first one where this kind of argument does not end with a familiar group. A simple group of order 168 exists, and Chapter 8 finds that it is unique up to isomorphism.

::: check chk:tnsf-sieve
1. Apply @alg:tnsf-sieve to $n = 495$ and to $n = 1001$. Which test removes them?
2. The number 56 is removed by the transfer test. Which prime does it?
3. Why does the index test use $d!/2$ and not $d!$? Find an $n$ among the numbers in the proof of @thm:tnsf-below-168 for which $d!$ would not be enough.
:::
