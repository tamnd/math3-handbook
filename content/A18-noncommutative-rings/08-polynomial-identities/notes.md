---
title: Notes
---

## History

The idea of a polynomial identity first appeared in the 1920s, in an article of M. Dehn of 1922 on the foundations of projective geometry. The identity @eq:plyi-wagner of the $2 \times 2$ matrices appeared in 1937 in an article of W. Wagner [@kassel2010].

In a paper of 1941, A. G. Kurosh posed problems on rings that are linked with the Burnside problem for periodic groups [@procesi2014b]. At the end of the 1940s, N. Jacobson, I. Kaplansky and J. Levitzki solved the bounded form of the Kurosh problem. Procesi states the theorem of @sec:plyi-kaplansky as Kaplansky's theorem, and he lists Kaplansky's paper "Rings with a polynomial identity" of 1948 [@procesi2014b].

S. A. Amitsur and J. Levitzki published their theorem in 1950, with a direct proof. Later proofs came from B. Kostant (1958), who used the cohomology of Lie algebras, and from R. G. Swan (1963), who used graphs. E. Formanek derived the theorem from the Cayley-Hamilton theorem, and S. Rosset gave a short proof with Grassmann variables in 1976 [@procesi2014]. @sec:plyi-amitsur-levitzki follows Rosset's route. Procesi gives a proof of the same kind with the Cayley-Hamilton identity for a matrix over a Grassmann algebra [@procesi2014, Section 2]. @exr:plyi-trails is the first step of Swan's route.

W. Specht asked the finite basis problem for associative algebras in 1950 [@drensky2026]. A. R. Kemer solved it in characteristic $0$ [@drensky2026, Theorem 4.15]; his paper on the finite basis property appeared in 1987. The first varieties with no finite basis in positive characteristic came from A. Belov in 1999, and at almost the same time from A. V. Grishin in characteristic $2$ and from V. V. Shchigolev [@drensky2026, Section 9].

Belov and Kharitonov date Shirshov's theorem on height to 1958 [@belovkharitonov2012]. Procesi writes that the work of A. I. Shirshov was not known in the West at that time [@procesi2014b]. The classical proof shows that the words that are not $d$-divisible have bounded height over the short words [@belovkharitonov2012, Section 1.1]. Bell, Drensky and Sharifi prove Shirshov's lemma by a close variant of the route of @sec:plyi-shirshov, through uniformly recurrent words and the number of factors of one length, and they follow a proof of G. Pirillo [@belldrenskysharifi2013, Theorem 2.4].

In 1964 E. S. Golod and I. R. Shafarevich published their work, and Golod built the nil algebras of @thm:plyi-golod [@ershov2012, Theorem 2.4]. Golod also built infinite finitely generated $p$-torsion groups [@ershov2012, Theorem 2.5]. Ershov writes that the Golod-Shafarevich groups gave the first counterexamples to the general Burnside problem [@ershov2012].

At the end of the 1980s Amitsur conjectured that $\sqrt[n]{c_n(A)}$ has an integer limit for each associative PI-algebra $A$ over a field of characteristic $0$. A. Giambruno and M. Zaicev proved this in papers of 1998 and 1999 [@repovszaicev2020].

## Where it goes

Chapter 9 studies central polynomials of $M_n(k)$ and proves Posner's theorem on prime PI-algebras. The open questions on central polynomials and on the identities of Lie algebras are in @sec:plyi-next.

## Other books

Procesi's survey [@procesi2014b] gives a short history of the theory. Drensky's survey [@drensky2026] treats the finite basis problem for associative, Lie and other algebras. Ershov's survey [@ershov2012] gives the Golod-Shafarevich inequality and its uses in group theory. Belov and Kharitonov [@belovkharitonov2012] give bounds for the height in Shirshov's theorem. Kassel's survey [@kassel2010] links polynomial identities with Hopf algebras.

Mathlib has `FreeAlgebra.lift`, the map from the free algebra that gives the values of a polynomial. It has `Algebra.TensorProduct.tmul_mul_tmul`, the Cayley-Hamilton theorem `Matrix.aeval_self_charpoly`, and `ExteriorAlgebra`. It has no polynomial identities and no primitive rings [@mathlib2026].
