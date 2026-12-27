---
title: Notes
---

## History

Sturm read his memoir on the numerical solution of equations to the Paris Academy in 1829, and it appeared in 1835 [@sturm1835]. It counts the real roots of a polynomial in an interval by the changes of sign of a sequence of polynomials. This is @thm:rcfm-sturm, and the sequence has his name.

Hilbert wrote in 1888 on the representation of definite forms as sums of squares of forms [@hilbert1888]. The polynomial of Motzkin in @prop:rcfm-motzkin is a definite polynomial of this kind that is no sum of squares of polynomials. Hilbert's seventeenth problem asks if squares of rational functions are enough.

In 1927 Artin and Schreier wrote on the algebraic construction of real fields [@artinschreier1927]. Sections 6.2 to 6.5 treat this subject. In the same volume, Artin wrote on the decomposition of definite functions into squares [@artin1927b], and @thm:rcfm-hilbert is his theorem. A second paper of Artin and Schreier in the same volume has a title that names a characterization of the real closed fields [@artinschreier1927b]. @exr:rcfm-artin-schreier proves a characterization of the real closed fields.

Tarski found a procedure that decides each statement of elementary algebra and geometry over the real numbers. It appeared as a RAND report in 1948, and the second edition is of 1951 [@tarski1951]. Seidenberg published a new decision method for elementary algebra in 1954 [@seidenberg1954]. Cohen gave decision procedures for the real and the $p$-adic fields in 1969 [@cohen1969].

Collins introduced the cylindrical algebraic decomposition in 1975 [@collins1975]. Chapter 13 cuts definable sets into cells in a more general setting. Davenport and Heintz showed in 1988 that real quantifier elimination is doubly exponential [@davenportheintz1988], which is @thm:rcfm-doubly-exponential.

Pfister wrote in 1967 on the representation of definite functions as sums of squares [@pfister1967]. @thm:rcfm-pfister states his bound, $2^n$ squares for $n$ variables.

Is the theory of the field $\mathbb{R}$ with the exponential function decidable? This question is often credited to Tarski. The method of this chapter does not answer it: by @prop:rcfm-growth the exponential function is not semialgebraic. Macintyre and Wilkie proved in 1996 that the theory is decidable if Schanuel's conjecture holds [@macintyrewilkie1996], and Wilkie returned to this link in 1997 [@wilkie1997]. A preprint of OpenAI, dated December 9, 2026 and not refereed, claims a proof of the conjecture [@openai2026j]. Independent checks of its Lean proof do not settle whether the formal statement says what the preprint claims [@sutherland2026schanuel].

## Where it goes

Chapter 13 gives the geometry of the definable sets of this chapter in a more general setting, the o-minimal structures. It starts from @cor:rcfm-line. The planned volume C32 finds sums of squares of polynomials by semidefinite programs. Section 6.8 says what this method can do for Motzkin's polynomial. The planned volume F18 studies larger structures on $\mathbb{R}$, such as the field with the exponential function.

## Other books

- [@marker2002, Section 3.3 and Appendix B]: real closed fields and the elimination of quantifiers in a graduate text on model theory, with the algebra of ordered fields in the appendix.
- [@bochnakcosteroy1998, Chapters 1, 2, 5 and 6]: ordered fields and real closed fields, semialgebraic sets, the Tarski-Seidenberg theorem as a tool of transfer, and Hilbert's seventeenth problem.
- [@basupollackroy2006, Chapter 2]: real closed fields with a view to algorithms.
- [@mathlib2026]: the classes `IsFormallyReal` and `IsRealClosed`, and the sequence `Polynomial.sturmSeq` in the file `Mathlib/Algebra/Polynomial/Sturm/Sequence.lean`. That file has lemmas about the sequence. It has no form of @thm:rcfm-sturm, and no other file of this version uses `sturmSeq`.
