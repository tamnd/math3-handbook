---
title: Notes
---

## History

The study of spectral decompositions that depend on a parameter began with a paper of F. Rellich of 1937 [@parusinskirainer2023, Section 1]. Parusiński and Rainer state his theorem on analytic curves of Hermitian matrices in the form of @thm:pert-rellich [@parusinskirainer2023, Theorem 2.1]. They also give his example with two parameters [@parusinskirainer2023, Section 2.3].

A. J. Hoffman and H. W. Wielandt proved @thm:pert-hoffman-wielandt in 1953 [@tang2026, Section 1 and reference 9]. L. Mirsky asked whether the constant $1$ works in the operator norm for normal matrices. J. A. R. Holbrook found a counterexample of size $3$ with a computer, and G. Krause gave an explicit example with the same two numbers as @ex:pert-krause. R. Bhatia, C. Davis and A. McIntosh proved that some constant that does not depend on $n$ works, as in @thm:pert-normal-operator-norm. Q. Tang reports all of this in Section 1 of his paper [@tang2026, Section 1]. For $3 \times 3$ matrices, his preprint of 2026 (arXiv version 2) claims the constant $\sqrt 2$ [@tang2026, Theorem 1.1].

F. L. Bauer and C. T. Fike published their bound in 1960 [@muellerhermesszehr2015, reference 1]. Müller-Hermes and Szehr state it in the form $1/\lVert X - Y \rVert \le \lVert (zI - X)^{-1} \rVert$ for each eigenvalue $z$ of $Y$ that is not an eigenvalue of $X$ [@muellerhermesszehr2015, Section 2.1]. The proof of @thm:pert-bauer-fike uses the same inverse. L. Elsner proved in 1985 that $|\det(zI - X)| \le \lVert X - Y \rVert \, (\lVert X \rVert + \lVert Y \rVert)^{n - 1}$ for each eigenvalue $z$ of $Y$ [@muellerhermesszehr2015, Section 2.1]. This inequality is the core of @thm:pert-elsner. The finer bound after @cor:pert-matching comes from an argument of R. Bhatia, L. Elsner, G. Krause and D. Phillips [@muellerhermesszehr2015, Section 2.1].

C. Davis and W. M. Kahan published their "$\sin\theta$" theorem in 1970 [@yuwangsamworth2015]. Yu, Wang and Samworth state it for real symmetric matrices in the form that statisticians use [@yuwangsamworth2015, Theorem 1]. For the equation $AX - XB = Y$ with Hermitian $A$ and $B$ whose spectra are $\delta$ apart, Albeverio and Motovilov report that the constant $\pi/2$ of @thm:pert-sylvester-pi-half goes back to B. Sz.-Nagy and A. Strausz, and that R. McEachin proved that it is sharp for operators on Hilbert spaces [@albeveriomotovilov2013, Remark 3.3].

We could not open 7 more papers, so we give only their titles:

- F. Rellich, *"Störungstheorie der Spektralzerlegung. I. Mitteilung: Analytische Störung der isolierten Punkteigenwerte eines beschränkten Operators"* [@rellich1937];
- A. J. Hoffman and H. W. Wielandt, *The variation of the spectrum of a normal matrix* [@hoffman1953];
- F. L. Bauer and C. T. Fike, *Norms and exclusion theorems* [@bauerfike1960];
- C. Davis and W. M. Kahan, *The rotation of eigenvectors by a perturbation. III* [@daviskahan1970];
- R. Bhatia, C. Davis and A. McIntosh, *Perturbation of spectral subspaces and solution of linear operator equations* [@bhatiadavismcintosh1983];
- L. Elsner, *An optimal bound for the spectral variation of two matrices* [@elsner1985];
- J. A. R. Holbrook, *Spectral variation of normal matrices* [@holbrook1992].

## Where it goes

In statistics, the theorem of Davis and Kahan compares the eigenvectors of a covariance matrix with those of its sample version. Yu, Wang and Samworth prove a variant in which the condition on the gap involves only the eigenvalues of the first matrix [@yuwangsamworth2015, Section 2]. The volume P8 treats such uses. The volume C1 measures the sensitivity of one eigenvalue by its condition number, and C3 has the principal angles and pseudospectra for numerical work. For an operator on a Hilbert space, the projection onto a part of the spectrum comes from a contour integral of the resolvent. The resolvent is the inverse of $zI - A$ as a function of $z$, and N12 goes that way. For curves of matrices that are not analytic, with several parameters, or that are only smooth, the roots and the eigenvalues can behave much worse. Parusiński and Rainer survey what is known [@parusinskirainer2023].

## Other books

Tang points to Bhatia's book *Perturbation Bounds for Matrix Eigenvalues* for the explicit example of G. Krause [@tang2026, Section 1]. Müller-Hermes and Szehr point to Chapter VIII of Bhatia's *Matrix Analysis* [@bhatia1997] for the argument along the segment from $A$ to $B$ [@muellerhermesszehr2015, Section 2.1]. The survey of Parusiński and Rainer [@parusinskirainer2023] is a long guide to the regularity of roots and eigenvalues, from analytic curves to curves with a finite number of derivatives.
