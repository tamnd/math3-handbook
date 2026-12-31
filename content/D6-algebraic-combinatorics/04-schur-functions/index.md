---
title: "Schur functions: tableaux and alternants"
---

Chapter 3 asked for an orthonormal $\mathbb{Z}$-basis of $\Lambda^n$. This chapter finds it. Its elements are the Schur functions $s_\lambda$, the sums of $x^T$ over the semistandard tableaux $T$ of shape $\lambda$. In $n$ variables the same function is a quotient of two alternating determinants, and in $\Lambda$ it is a determinant in the $h_k$. Each formula proves something that the others hide. The tableaux show that $s_\lambda$ has coefficients $\ge 0$, the quotient shows that the $s_\lambda$ are orthonormal, and the determinant counts paths. @fig:schf-tournaments shows the smallest example that is not trivial, with eight tableaux and eight tournaments.

::: figure fig:schf-tournaments {fig=d6-schf-tournaments width=0.97}
Top row: the eight tournaments on the players 1, 2, 3, with an arrow from the winner to the loser of each game. Bottom row: the eight semistandard tableaux of shape $(2, 1)$ with entries at most 3. Each tournament stands above a tableau with the same product, written between them.
:::

## Goals

After this chapter you can:

- compute a Schur polynomial $s_{\lambda/\mu}(x_1, \dots, x_n)$ from tableaux, from alternants and from a determinant;
- explain why the $s_\lambda$ with $\lvert \lambda \rvert = n$ are an orthonormal $\mathbb{Z}$-basis of $\Lambda^n$;
- multiply $s_\mu$ by $h_k$ or $e_k$ with Pieri's rules, and apply $\omega$ and the skewing operators to Schur functions;
- turn a tableau into a family of nonintersecting paths and back;
- evaluate $s_\lambda(1, q, \dots, q^{n-1})$ with hooks and contents, and count plane partitions in a box.

## Prerequisites

From Chapter 1 you need [[skew-tableau|skew tableaux]] (@def:ptab-skew-tableau), their strips (@lem:ptab-strips) and the involution of Bender and Knuth (@thm:ptab-bender-knuth). From Chapter 2 you need the ring $\Lambda$ (@def:symf-ring), the truncations (@prop:symf-truncation), the $h_k$ and $\omega$ (@thm:symf-omega), and the specializations (@def:symf-principal, @def:symf-ex). From Chapter 3 you need the Hall inner product (@def:hinn-hall-inner-product), @thm:hinn-dual-bases and the skewing operators (@def:hinn-skewing). From D2 you need the Vandermonde determinant (@eq:invol-vandermonde), the lemma on nonintersecting paths (@thm:lgv-lemma) and the [[q-integer|q-integers]] (@def:qan-q-integer). From A1 you need [[determinant|determinants]] (@thm:det-formula), and from A4 that $\mathbb{Z}[x_1, \dots, x_n]$ is a [[unique-factorization-domain|UFD]] (@cor:pring-z-ufd).
