---
title: Fingerprints and polynomial identity testing
---

Are two long files equal? Is the product of two matrices equal to a third matrix? Does a formula with many variables give the zero polynomial when you expand it? Does a graph have a perfect matching? Each question has a slow exact answer. Each also has a fast random test. All the tests in this chapter use one idea: replace a large object by its value at a random point. This value is a fingerprint. A nonzero polynomial of low degree has few roots, so a random point shows with high probability that it is not zero. The chapter ends with the isolation lemma, which makes one perfect matching special by random weights, and with the parallel matching algorithm of Mulmuley, Vazirani and Vazirani. @fig:fing-alice-bob shows the first test of the chapter: two people compare two long files by sending $83$ bits.

::: figure fig:fing-alice-bob {fig=d15-fing-alice-bob width=0.85}
Alice and Bob each hold a file of $10^6$ bits. Alice sends two numbers of $41$ bits: a random point $r$ and the value $A(r) \bmod p$ of her polynomial. Bob compares this value with $B(r) \bmod p$ and sends back one bit.
:::

## Goals

After this chapter you can:

- check a product $AB = C$ of $n \times n$ matrices with about $3n^2$ multiplications, with an error probability of at most $\frac{1}{2}$, and show that $\frac{1}{2}$ is exact;
- decide whether two strings of $n$ bits are equal by sending about $4\log_2 n$ bits, with an error probability below $\frac{1}{n}$, and prove that every deterministic protocol needs $n + 1$ bits;
- test whether an arithmetic circuit computes the zero polynomial, with a random prime and the lemma of Schwartz and Zippel, and give every term of the error;
- decide whether a bipartite graph has a perfect matching by the determinant of its Edmonds matrix at a random point;
- prove the isolation lemma with the bound $1 - m/N$;
- find a perfect matching with determinants and minors of an integer matrix, in a way that a parallel machine can do quickly.

## Prerequisites

From D3 Chapter 10 you need the lemma of Schwartz and Zippel (@thm:gmx-schwartz-zippel), the [[tutte-matrix|Tutte matrix]] (@def:gmx-tutte-matrix) and its theorem (@thm:gmx-tutte-matrix). From D12 Chapter 10 you need the [[string-fingerprint|fingerprint]] of Rabin and Karp (@def:str-fingerprint, @thm:str-rabin-karp). From A1 Chapter 7 you need the [[determinant|determinant]] as a sum over permutations (@thm:det-formula) and its expansion by cofactors (@prop:cofactor-expansion). You need [[bipartite-graph|bipartite graphs]] and [[perfect-matching|perfect matchings]] from D1, the bounds for the central binomial coefficient (@prop:central-binomial-bounds), the factorization into primes (@thm:fundamental-theorem-arithmetic) and the union bound (@thm:union-bound). From Chapter 1 you need the [[monte-carlo-algorithm|Monte Carlo algorithm]] and one-sided error (@def:mcut-monte-carlo). The volumes D14 Computational Complexity and T1 Elementary Number Theory are named only in words.
