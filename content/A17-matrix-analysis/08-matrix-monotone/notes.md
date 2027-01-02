---
title: Notes
---

## History

K. Löwner characterized the matrix monotone functions in 1934. He studied the functions that are monotone of a fixed order in detail, and his tools came from the theory of interpolation [@hansen2013, Section 1.1]. Hansen adds that Karel Löwner was a Czech who was known under his German name Karl Löwner. He fled the Nazis in 1939, moved to the United States and changed his name to Charles Loewner [@hansen2013, footnote 1 in Section 1.1]. This is why the book writes Loewner.

Many other proofs followed, and Hansen surveys them [@hansen2013, Section 1.1]. E. P. Wigner and J. von Neumann gave a proof by continued fractions, which Hansen says is almost never cited. J. Bendat and S. Sherman combined Löwner's analysis of a fixed order with the Hamburger moment problem. They also relied on F. Kraus to prove, in essence, that $f$ is operator convex if and only if the slopes of the secants of $f$ give operator monotone functions. A. Korányi used a variant of Löwner's analysis and the spectral theory of unbounded self-adjoint operators. The monograph of W. Donoghue follows Löwner's paper with simplifications, and J. Sparr combined Löwner's analysis of a fixed order with the theory of interpolation spaces. F. Hansen and G. K. Pedersen first found the extreme points of a set of operator monotone functions and then applied the theorem of Krein and Milman. Their methods are algebraic and rest on Jensen's inequality for operators, and other sources, among them Bhatia's book, use their proof. Y. Ameur combined the methods of Jensen type with the interpolation theory of Foiaş and Lions.

This chapter follows the short route of Hansen [@hansen2013, Sections 2 to 4]. His first step shows that a function on $(0, \infty)$ that is monotone of order $2n$ is concave of order $n$, and so continuous [@hansen2013, Theorem 2.1]. His Sections 3 and 4 give the rest of the route, and Sections 8.3 to 8.7 follow them with some changes. He also states Loewner's theorem in its classical form. A function on an open interval is operator monotone if and only if it has an analytic continuation to the upper half plane with values of imaginary part at least $0$. Hansen derives this from an integral formula for all operator monotone functions on $(0, \infty)$ together with the theory of Pick functions in Donoghue's monograph [@hansen2013, Theorems 5.2 and 5.4].

We could not open 11 more papers and 2 books, so we give only their titles:

- K. Löwner, *Über monotone Matrixfunktionen* [@loewner1934];
- F. Kraus, *Über konvexe Matrixfunktionen* [@kraus1936];
- M. Krein and D. Milman, *On extreme points of regular convex sets* [@kreinmilman1940];
- J. Bendat and S. Sherman, *Monotone and convex operator functions* [@bendatsherman1955];
- Ju. L. Daleckii and S. G. Krein, *Integration and differentiation of functions of Hermitian operators and applications to the theory of perturbations* [@daleckiikrein1965];
- E. H. Lieb, *Convex trace functions and the Wigner-Yanase-Dyson conjecture* [@lieb1973];
- T. Ando, *Concavity of certain maps on positive definite matrices and applications to Hadamard products* [@ando1979];
- F. Kubo and T. Ando, *Means of positive linear operators* [@kuboando1980];
- F. Hansen and G. K. Pedersen, *Jensen's inequality for operators and Löwner's theorem* [@hansenpedersen1982];
- F. Hansen and G. K. Pedersen, *Jensen's operator inequality* [@hansenpedersen2003];
- F. Hansen, G. Ji and J. Tomiyama, *Gaps between classes of matrix monotone functions* [@hansenjitomiyama2004];
- R. Bhatia, *Matrix Analysis* [@bhatia1997];
- B. Simon, *Loewner's Theorem on Monotone Matrix Functions* [@simon2019].

## Where it goes

Chapter 9 turns to the matrices whose minors are all positive. The volume P8 proves the second form of Lieb's concavity theorem, for the function $\operatorname{tr} e^{H + \log A}$ of @sec:mmon-uses. It uses this form for sums of random matrices. The volume N5 treats the analytic functions that map the upper half plane into itself, which give the classical form of Loewner's theorem in @sec:mmon-interval. The volume C3 computes matrix functions $f(A)$, and the Daleckii-Krein formula of @sec:mmon-derivatives measures how $f(A)$ changes when $A$ changes.

## Other books

Hansen's paper [@hansen2013] is a short and complete path to Loewner's theorem, and it is free on the arXiv. Section 1.1 of the paper is a guide to the older proofs. Bhatia's book [@bhatia1997] uses the proof of Hansen and Pedersen [@hansen2013, Section 1.1]. The book of B. Simon [@simon2019] is a whole book on Loewner's theorem.
