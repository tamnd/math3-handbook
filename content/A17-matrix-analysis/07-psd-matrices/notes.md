---
title: Notes
---

## History

I. Schur proved in 1911 that the product entry by entry of two positive semidefinite matrices is positive semidefinite [@beltonguillotkhareputinar2019, Theorem 2.12 and its proof]. G. Pólya and G. Szegő observed that this theorem and the closed cone give @prop:psdm-power-series, and they asked for all functions with this property. I. J. Schoenberg answered them in 1942 with @thm:psdm-positive-functions [@beltonguillotkhareputinar2019, Section 3.1]. Belton, Guillot, Khare and Putinar call his result a converse to the Schur product theorem.

Schoenberg's test for squared distances, @cor:psdm-distances, comes from his paper of 1935, which followed K. Menger [@beltonguillotkhareputinar2019, Corollary 2.2]. In 1938 he proved that a metric space embeds in Hilbert space if and only if the kernels $e^{-\lambda^2\rho(x, y)^2}$ are positive semidefinite. The same paper shows that the powers $\lVert x - y \rVert^\delta$ with $0 < \delta < 1$ are again Hilbert distances [@beltonguillotkhareputinar2019, Theorem 2.4 and Corollary 2.5]. @thm:psdm-schoenberg and @exr:psdm-distance-powers are the matrix forms of these results.

K. Löwner proved the inequality of @thm:psdm-loewner-heinz for matrices in 1934. E. Heinz proved it in 1951 for positive operators on a Hilbert space of any dimension, and G. K. Pedersen gave a shorter proof in 1972 [@moslehiannajafi2012, Section 1].

R. V. Kadison proved in 1952 that a unital positive map satisfies $\Psi(X^2) \succeq \Psi(X)^2$ for Hermitian $X$. M.-D. Choi later extended it to normal $X$ [@chruscinskikimuramukhamedov2024, Section 2]. The transpose is a unital positive map for which the stronger inequality $\Psi(X^*X) \succeq \Psi(X)^*\Psi(X)$ fails for some $X$. Choi characterized completely positive maps by their Choi matrix in 1975. Similar matrices appear earlier in the work of J. de Pillis (1967) and A. Jamiołkowski (1972), and the form $\sum_l V_l^*XV_l$ goes back to W. F. Stinespring (1955) and K. Kraus [@watrous2018, Section 2.5].

The geometric mean of two positive definite matrices seems to have first appeared in 1975, in a paper of W. Pusz and S. L. Woronowicz. T. Ando gave the first systematic account of its properties [@lawsonlim2021, Section 2]. Lawson and Lim list the Riccati equation of @exr:psdm-riccati, the symmetry, the congruence rule, the inverse rule and the inequality of the three means among its basic properties [@lawsonlim2021, Section 3].

We could not open 9 more papers and 2 books, so we give only their titles:

- I. J. Schoenberg, *Positive definite functions on spheres* [@schoenberg1942];
- I. J. Schoenberg, *Metric spaces and positive definite functions* [@schoenberg1938];
- E. Heinz, *Beiträge zur Störungstheorie der Spektralzerlegung* [@heinz1951];
- A. Oppenheim, *Inequalities connected with definite Hermitian forms* [@oppenheim1930];
- R. V. Kadison, *A generalized Schwarz inequality and algebraic invariants for operator algebras* [@kadison1952];
- M.-D. Choi, *Completely positive linear maps on complex matrices* [@choi1975];
- W. Pusz and S. L. Woronowicz, *Functional calculus for sesquilinear forms and the purification map* [@puszworonowicz1975];
- I. Schur, *Bemerkungen zur Theorie der beschränkten Bilinearformen mit unendlich vielen Veränderlichen* [@schur1911];
- K. Löwner, *Über monotone Matrixfunktionen* [@loewner1934];
- R. Bhatia, *Positive Definite Matrices* [@bhatia2007];
- F. Zhang (editor), *The Schur Complement and Its Applications* [@zhang2005].

## Where it goes

Chapter 8 studies the functions $f$ with $f(A) \preceq f(B)$ whenever $A \preceq B$. The powers $t^r$ with $0 \le r \le 1$ and the function $t/(1 + t)$ of @ex:psdm-t-over-1-plus-t are the first examples, and Löwner's theorem describes all of them. The block test of Section 7.2 and the Schur product return there.

Belton, Guillot, Khare and Putinar trace matrix positivity through distance geometry and harmonic analysis. They note that Schoenberg's results on positive definite functions are used in machine learning [@beltonguillotkhareputinar2019, Remark 2.13]. Lawson and Lim show that the geometric mean is the unique metric midpoint of $A$ and $B$ for a Riemannian distance on the positive definite matrices [@lawsonlim2021, Section 4]. They also treat means of more than two matrices, which serve to average data in statistics, radar and medical imaging [@lawsonlim2021, Section 2 and Section 5]. The volume C4 uses the cone of positive semidefinite matrices for semidefinite programs. In quantum information the completely positive maps with $\operatorname{tr}\Psi(X) = \operatorname{tr} X$ are the channels [@watrous2018, Section 2.2], and the volume C38 studies states and channels. The volume C1 uses the Schur complement for elimination, and the volume N7 treats positive operators on Hilbert spaces.

## Other books

Watrous gives the theory of completely positive maps with the Choi, Kraus and Stinespring forms and many examples, in a book that is free on the author's site [@watrous2018, Section 2.2]. He writes the Choi matrix with the factors in the other order, as the paragraph after @def:psdm-choi-matrix explains. The survey of Belton, Guillot, Khare and Putinar [@beltonguillotkhareputinar2019] is a long guide to the functions that keep positivity entry by entry. Our numbers of its theorems and sections are those of version 3 on arXiv. Lawson and Lim [@lawsonlim2021] give the geometric mean of two and of many matrices. Bhatia's book [@bhatia2007] and the book on the Schur complement edited by F. Zhang [@zhang2005] treat most of this chapter in more depth.
