---
title: Notes
---

## History

Y. Saad and M. H. Schultz published GMRES in 1986 [@saad1986], with the Arnoldi basis and the rotations of @sec:gmr-algorithm. Earlier minimal residual methods for nonsymmetric matrices, such as those studied by H. C. Elman in his thesis [@elman1982], used truncated or restarted recurrences; the bound of @thm:gmr-elman comes from that work. For symmetric indefinite matrices C. C. Paige and M. A. Saunders had given MINRES in 1975 [@paige1975].

The two-sided methods are older. C. Lanczos described the biorthogonalization in 1950 [@lanczos1950], and R. Fletcher [@fletcher1976] wrote it as BiCG in 1976. P. Sonneveld [@sonneveld1989] gave CGS in 1989, H. A. van der Vorst [@vandervorst1992] gave BiCGSTAB in 1992, and R. W. Freund and N. M. Nachtigal [@freund1991] gave QMR with look-ahead in 1991. V. Faber and T. Manteuffel [@faber1984] showed in 1984 that no method can have both the optimality of GMRES and a short recurrence for all matrices.

The view of GMRES as polynomial approximation, and its limits, came later. N. M. Nachtigal, S. C. Reddy and L. N. Trefethen [@nachtigal1992] showed by examples that no method wins on all problems. A. Greenbaum, V. Pták and Z. Strakoš [@greenbaum1996] proved @thm:gmr-any-curve in 1996, and M. Arioli, Pták and Strakoš [@arioli1998] described all such matrices. Pseudospectra entered through the work of Trefethen and M. Embree [@trefethen2005]. Paige, M. Rozložník and Strakoš [@paige2006] proved the backward stability of MGS-GMRES in 2006, twenty years after the method appeared.

## Where it goes

Chapter 12 treats conjugate gradients and LSQR, the symmetric relatives of this chapter. Chapter 13 studies preconditioners, which decide in practice how fast GMRES and BiCGSTAB converge. Iterative refinement in mixed precision with GMRES as the inner solver (@sec:luc-refinement) uses the backward stability of @thm:gmr-mgs-stable. Chapter 6 develops the field of values and the pseudospectra used in @sec:gmr-polynomial.

## Other books

Saad [@saad2003] gives all the methods of this chapter with their algorithms and many variants. Greenbaum [@greenbaum1997] is short and proves the convergence results with care. Liesen and Strakoš [@liesen2013] develop the theory of Krylov methods, including the Faber-Manteuffel theorem in full. Trefethen and Embree [@trefethen2005] treat pseudospectra and GMRES for nonnormal matrices. Carson, Liesen and Strakoš [@carson2022] explain the behaviour of CG and GMRES through computed examples, many of them like the ones of this chapter. Golub and Van Loan [@golubvanloan2013] and Trefethen and Bau [@trefethenbau1997] give shorter accounts.
