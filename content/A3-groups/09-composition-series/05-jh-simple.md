---
title: Simple groups as building blocks
---

By @prop:jh-existence and @thm:jh-jordan-holder, every finite group has a well defined list of composition factors, and each factor is a simple group. The simple groups play the part of the primes, and a finite group is built from them in layers. So two questions come first: which finite groups are simple, and how can simple groups be put together?

## The simple groups met so far

An abelian group is simple exactly when it is cyclic of prime order (@sec:alt-simplicity). So the abelian composition factors are the groups $\mathbb{Z}/p$. The other simple groups met in this volume are the following.

1. The alternating groups $A_n$ for $n \geq 5$ (@thm:alt-an-simple). The smallest is $A_5$, of order 60.
2. The group $\mathrm{GL}_3(\mathbb{F}_2)$ of order 168 of @sec:syl-matrix. It is simple, though we do not prove it here. It is the symmetry group of the Fano plane, and it is isomorphic to the group $\mathrm{PSL}_2(\mathbb{F}_7)$ of $2 \times 2$ matrices of determinant 1 over $\mathbb{F}_7$, with $M$ and $-M$ identified.

A group whose composition factors are all of prime order is built from abelian pieces. Chapter 10 calls such groups solvable, and shows that $S_4$ is one and $S_5$ is not. The factor $A_5$ of $S_5$ is the obstacle, and Volume A5 uses it to show that the general equation of degree 5 cannot be solved by radicals.

## The classification

The finite simple groups are known. Every finite simple group is one of the following [@wilson2009]:

1. a cyclic group $\mathbb{Z}/p$ of prime order;
2. an alternating group $A_n$ with $n \geq 5$;
3. a group of Lie type, in one of 16 infinite families of groups of matrices over finite fields, such as the groups $\mathrm{PSL}_n(\mathbb{F}_q)$;
4. one of 26 sporadic groups, which fit in none of these families.

The proof of this classification fills many thousands of journal pages, by many authors, and we do not use it in this book. Its first two families are the ones of this volume. The group $\mathrm{GL}_3(\mathbb{F}_2)$ above lies in the third family, as $\mathrm{PSL}_3(\mathbb{F}_2)$.

## Putting the pieces together

The composition factors do not determine the group (@fig:jh-factor-bars). Even with two factors, the possibilities differ. The groups $\mathbb{Z}/4$ and $\mathbb{Z}/2 \times \mathbb{Z}/2$ both have the factors $\mathbb{Z}/2, \mathbb{Z}/2$. The groups $\mathbb{Z}/6$ and $S_3$ both have the factors $\mathbb{Z}/2, \mathbb{Z}/3$. And $S_5$ and $A_5 \times \mathbb{Z}/2$ both have the factors $\mathbb{Z}/2, A_5$.

So the study of finite groups has two parts: the simple groups, and the ways to build a group $G$ from a normal subgroup $N$ and a quotient $G/N$. Chapter 7 built such groups as direct and semidirect products. Chapter 12 lists all the groups of order at most 15, which takes both parts at a small scale.

::: check chk:jh-simple
1. Which finite groups have exactly one composition factor?
2. Find the composition factors of $S_5 \times \mathbb{Z}/6$.
3. Find two groups that are not isomorphic and both have the composition factors $\mathbb{Z}/3, \mathbb{Z}/3$.
:::
