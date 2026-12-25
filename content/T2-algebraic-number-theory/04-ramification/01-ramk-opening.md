---
title: A pattern modulo 20
---

We begin with two experiments. The first has a pattern that T1 can explain. The second has a pattern that no congruence explains, and it leads to the Galois group.

## The first experiment

Let $p$ be a prime other than $2$ and $5$. A solution of $x^2 \equiv -5 \pmod p$ gives a factorization of an ideal. If $r^2 \equiv -5 \pmod p$, then A7, @prop:dede-quadratic-primes, says that
$$ (p) = (p, \sqrt{-5} - r)\,(p, \sqrt{-5} + r) $$ {#eq:ramk-opening-split}
in $\mathbb{Z}[\sqrt{-5}]$, with two different primes of norm $p$. If there is no solution, then $(p)$ is a prime of norm $p^2$. So the filled points of @fig:ramk-opening are the primes $p$ for which $(p)$ has two factors. For example $4^2 = 16 \equiv -5 \pmod 7$, and $(7) = (7, \sqrt{-5} - 4)(7, \sqrt{-5} + 4)$. The squares modulo $11$ are $0, 1, 3, 4, 5, 9$, and $-5 \equiv 6$ is not among them, so $(11)$ is a prime ideal.

The table modulo $20$ is a consequence of T1. The number $-1$ is a square modulo $p$ exactly when $p \equiv 1 \pmod 4$. The number $5$ is a square modulo $p$ exactly when $p \equiv \pm 1 \pmod 5$ (T1, @prop:rcp-three-five). The product $-5 = (-1) \cdot 5$ is a square when both factors are squares or when both are not. The first case gives $p \equiv 1, 9 \pmod{20}$ and the second gives $p \equiv 3, 7 \pmod{20}$. So
$$ x^2 \equiv -5 \pmod p \text{ has a solution} \iff p \equiv 1, 3, 7, 9 \pmod{20} . $$ {#eq:ramk-mod-20}

This argument uses quadratic reciprocity, because the rule for $5$ does. It is correct, but it does not say what the number $20$ has to do with the field. We note two hints. The number $-20$ is the discriminant of $\mathbb{Q}(\sqrt{-5})$. And the classes $1, 3, 7, 9$ are a subgroup of $(\mathbb{Z}/20\mathbb{Z})^\times$, since $3 \cdot 7 \equiv 1$, $3^2 \equiv 7^2 \equiv 9$ and $9^2 \equiv 1 \pmod{20}$. A subgroup suggests a homomorphism with this kernel. We find it in @sec:ramk-frobenius, and then the reasoning goes in the other direction: the splitting of primes proves the reciprocity law.

## The second experiment

Now take $x^3 \equiv 2 \pmod p$. The number of solutions for the primes from $5$ to $43$ is as follows.

| $p$ | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 29 | 31 | 37 | 41 | 43 |
| ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| solutions | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 3 | 0 | 1 | 3 |

There are three kinds of primes now. One kind is easy. If $p \equiv 2 \pmod 3$, then $3$ is prime to the order $p - 1$ of the group $\mathbb{F}_p^\times$. So cubing is a bijection of $\mathbb{F}_p$, and there is one solution. If $p \equiv 1 \pmod 3$, then $\mathbb{F}_p$ contains three cube roots of $1$, and there are three solutions or none.

But which of the two? The primes $7, 13, 19, 37$ have none, and $31, 43, 109, 127, 157$ have three. Modulo $9$ the first list is $7, 4, 1, 1$ and the second is $4, 7, 1, 1, 4$. So the residue modulo $9$ does not decide. The primes $19$ and $109$ agree modulo $90$, and they are of different kinds. The reader may try other moduli. @sec:ramk-shapes explains why every modulus fails. It also gives a rule of another type. In the long run one sixth of all primes have three solutions, one half have one, and one third have none.

::: check chk:ramk-opening
1. Use @eq:ramk-mod-20 to decide if $x^2 \equiv -5 \pmod p$ has a solution for $p = 101$, $103$ and $1009$.
2. Find a solution of $x^2 \equiv -5 \pmod{29}$, and write the two primes of $\mathbb{Z}[\sqrt{-5}]$ over $29$.
3. How many solutions does $x^3 \equiv 2 \pmod p$ have for $p = 2$ and for $p = 3$?
:::
