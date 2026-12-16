---
title: "Lagrange inversion and the enumeration of trees"
---

There are 16 trees on the vertices $1, 2, 3, 4$. Twelve of them are paths and four are stars, as @fig:lgi-opening shows. D1 counted the trees on $n$ labelled vertices with the Prüfer code and found $n^{n-2}$. Chapter 8 found the equation $T = x \, e^{T}$ for the series of the rooted trees, but it took the count $n^{n-1}$ from D1. This chapter reads the count off the equation itself. A formula of Lagrange gives
$$ [x^n] \, T = \frac{1}{n} [w^{n-1}] \, e^{n w} = \frac{n^{n-1}}{n!} , $$
and each tree has $n$ choices of a root, which gives $n^{n-2}$ again.

::: figure fig:lgi-opening {fig=d2-lgi-opening width=1.0}
The 16 trees on the vertices $1, 2, 3, 4$. The 12 paths are coloured in the first colour and the 4 stars in the second. A path is an order of the four vertices up to reversal, so there are $4!/2 = 12$ paths, and a star is fixed by its centre.
:::

Many classes of trees have an equation of the form $T = x \, \phi(T)$. A tree is a root and a sequence or a set of subtrees, and $\phi$ records how many subtrees a node may have. The plane trees of Chapter 7 have $\phi(w) = 1/(1 - w)$, the ternary trees have $\phi(w) = (1 + w)^3$, and the rooted labelled trees have $\phi(w) = e^w$. Lagrange's formula solves all these equations at once. It also solves the inverse problem for series: given $y = f(x)$, find $x$ as a series in $y$.

We prove the formula twice. The first proof is algebra with formal Laurent series. The second proof is a count of trees with the cycle lemma of Chapter 1, and it shows why the factor $1/n$ appears. A Link section with P1 reads the same formula as a statement about the size of a random family tree.

## Goals

After this chapter you can:

- solve an equation $T = x \, \phi(T)$ for a formal power series, by iteration and by Lagrange's formula;
- find the coefficients of the powers $T^k$ and of a function $H(T)$;
- prove Lagrange's formula by formal residues and by the cycle lemma;
- count plane trees with given numbers of children, and get the Catalan and Fuss-Catalan numbers;
- count rooted labelled trees, forests with given roots, and trees with given degrees, and prove Cayley's formula a second time;
- use the Lagrange-Bürmann formula for the mappings of $[n]$, Abel's identity and the Lambert $W$ function;
- sample a uniform random plane tree, and read the size of a Galton-Watson tree from Lagrange's formula.

## Prerequisites

From D1 you need [[formal-power-series|formal power series]], the [[catalan-number|Catalan numbers]], [[multinomial-coefficient|multinomial coefficients]] and the [[pruefer-code|Prüfer code]] of Chapter 11. From this book you need the [[cycle-lemma|cycle lemma]] and the [[plane-tree|plane trees]] of Chapter 1, the [[combinatorial-class|combinatorial classes]] of Chapter 7, and the [[exponential-generating-function|exponential generating functions]] and [[functional-graph|functional graphs]] of Chapter 8. The Link section on random trees uses Stirling's formula from Chapter 11 and the branching processes of P1.
