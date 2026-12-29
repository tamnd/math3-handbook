---
title: Notes
---

## History

Heisenberg, Born and Jordan met the relation $pq - qp = \frac{h}{2\pi i}$ in the quantum mechanics of 1925, and Weyl studied pairs of operators with this relation in letters of 1925 and in a paper of 1927 [@scholz2006, section "Weyl at the backstage"]. D. E. Littlewood studied the algebra with generators $p, q$ and $[p, q] = 1$ in 1933, in a paper on the classification of algebras [@littlewood1933]. His Theorem XIV is a rule for the product of two monomials $p^i q^j$, of the same kind as @exr:weya-dpow-xpow, as J. Dixmier reports [@dixmier1968, 2.1]. Dixmier fixed the name in 1968. He called $A_n(k)$ the Weyl algebra of index $n$, after a suggestion of I. E. Segal, and he listed the basis, simplicity, the center $k$, the Noetherian property and the units as nearly immediate facts [@dixmier1968, Introduction]. His interest came from Lie theory: the primitive quotients of the enveloping algebra of a nilpotent Lie algebra over $\mathbb{C}$ are Weyl algebras. The same paper studies $A_1$ in depth, finds its automorphisms (@prop:weya-automorphisms), and asks in Problem 11.1 whether every endomorphism of $A_1$ is an automorphism.

O.-H. Keller raised the Jacobian question in 1939 [@keller1939], as [@gao2026, Section 1] records. J. T. Stafford proved @thm:weya-stafford in 1978 [@stafford1978]. Y. Tsuchimoto in 2005 [@tsuchimoto2005, Corollary 7.3], and A. Belov-Kanel and M. Kontsevich in 2007 [@belovkanelkontsevich2007], proved that the Jacobian conjecture in dimension $2n$ implies the Dixmier conjecture for $A_n$. The map of @prop:weya-alpoege-map was announced by L. Alpöge in July 2026 [@gao2026, Section 1]. A. F. Ramos, D. B. Hulak and R. de Queiroz checked it in Isabelle [@ramoshulakdequeiroz2026]. The check in this book, by hand and with `examples/A18/weyl`, is ours.

## Where it goes

Chapter 2 shows that $A_n(k)$ has a division ring of fractions, by the condition of Ore. Chapters 3 and 4 prove the theorem of Goldie, which replaces the Wedderburn picture of @rem:weya-not-wedderburn for Noetherian rings. Chapter 10 measures the growth of an algebra: the Bernstein filtration, with $\dim B_m = \binom{m + 2n}{2n}$, gives $A_n(k)$ the dimension $2n$. Chapter 11 proves Bernstein's inequality for modules over $A_n(k)$ and studies the holonomic modules. The rings $D(S)$ of @sec:weya-operators for the coordinate rings of curves and varieties are the start of the theory of $\mathcal{D}$-modules.

## Other books

[@coutinho1995] is a first course on the Weyl algebra. Its Chapters 1 to 4, 7 and 8 cover the ground of this chapter, with Chapter 4 on the Jacobian conjecture, and Chapters 9 to 11 lead to holonomic modules and characteristic varieties. [@mcconnellrobson2001] is the standard reference for Noetherian rings that are not commutative, and so for the later chapters of this volume. [@dixmier1968] is in French and open on Numdam. Mathlib has no Weyl algebra. It has the derivative `Polynomial.derivative`, the derivations `Derivation`, and the Hasse derivatives `Polynomial.hasseDeriv` of @exr:weya-hasse, with `Polynomial.factorial_smul_hasseDeriv` for the identity $c!\, \partial^{(c)} = \theta(\partial^c)$ [@mathlib2026].
