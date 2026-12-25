---
title: Witt vectors
---

In $\mathbb{Z}_3$ we add $14$ and $5$. With the digits $0, 1, 2$ we have $14 = 2 + 1 \cdot 3 + 1 \cdot 9$ and $5 = 2 + 1 \cdot 3$. Chapter 4 has other digits, the Teichmüller representatives. For $p = 3$ they are $[0] = 0$, $[1] = 1$ and $[2] = -1$, and they give
$$ 14 = -1 - 3 - 9 + 27 , \qquad 5 = -1 - 3 + 9 . $$
@fig:lwit-opening shows the sum in both systems. In both systems there are carries, but the carries are not the same.

::: figure fig:lwit-opening {fig=t5-lwit-opening width=0.95}
The sum $14 + 5 = 19$ in $\mathbb{Z}_3$. The columns stand for $1, 3, 9, 27$. Left: ordinary digits, with a carry $1$ into the second and into the third column. Right: classes $a_i$ of the Teichmüller digits, where the digit $2$ means $[2] = -1$. The first two columns give $-2 = [1] + 3[2]$ and $-3 = [0] + 3[2]$, so the carries are $2$ and $2$.
:::

An ordinary carry is a comparison: is the sum of two digits larger than $p - 1$? This question makes no sense in a field like $\mathbb{F}_9$, which has no order. The Teichmüller carry has a better rule. Its $p$-th power is a polynomial in the digits with whole coefficients, and the same polynomial serves for all perfect residue fields of characteristic $p$. Witt found the polynomials for all columns at once.

The polynomials turn the sequences of elements of a ring $A$ into a new ring $W(A)$. From a perfect field $k$ of characteristic $p$ they make the ring of integers of a field of characteristic $0$ with the residue field $k$. So we obtain $\mathbb{Z}_p$ from $\mathbb{F}_p$ by pure algebra, without a limit of numbers. This finishes the classification that Chapter 4 began for equal characteristic. The same ring gives all cyclic extensions of degree $p^n$ in characteristic $p$, where no roots of unity of order $p$ exist.

## Goals

After this chapter you can:

- compute the first Witt polynomials for the sum and the product, and prove that all of them have whole coefficients;
- add and multiply in $W_n(A)$, and use ghost components without an error in characteristic $p$;
- work with $F$, $V$ and $[a]$, and say when $VF = p$ holds;
- recognize $W(A)$ for a perfect ring $A$, and lift maps to it;
- describe each complete discrete valuation ring of mixed characteristic with a perfect residue field $k$ by $W(k)$ and one Eisenstein polynomial;
- write down cyclic extensions of degree $p^n$ of a field of characteristic $p$.

## Prerequisites

From Chapter 4 you need the Teichmüller representatives (@thm:lcdv-teichmuller) and the basis in @prop:lcdv-larger-ring. From Chapter 6 you need [[unramified-extension|unramified extensions]] (@cor:lunr-each-degree) and [[eisenstein-polynomial|Eisenstein polynomials]] (@thm:lunr-eisenstein). @sec:lwit-artin-schreier uses finite Galois theory from A5. One exercise uses the upper numbering of Chapter 7, and @sec:lwit-view uses the field $\mathbb{C}_p$ of Chapter 5.

In this chapter $p$ is a prime number, and all rings are commutative with $1$. A ring $A$ has characteristic $p$ if $pA = 0$ and $A \neq 0$. Then $a \mapsto a^p$ is a [[ring-homomorphism]] $A \to A$, the [[frobenius-map|Frobenius map]]. The letters $F$ and $V$ are reserved for two operations on Witt vectors, so no field is called $F$ here.
