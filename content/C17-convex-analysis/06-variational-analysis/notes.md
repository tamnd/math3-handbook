---
title: Notes
---

## History

Ioffe's survey of 2016 is our guide to the history of metric regularity [@ioffe2016]. He states the theorem of Lyusternik as a tangent space theorem and the theorem of Graves as an estimate of the image of a ball. He reports that Lyusternik proved his theorem in 1934 and Graves his in 1950, and that Graves apparently did not know of the earlier result [@graves1950]. @thm:vrnl-lyusternik-graves joins the two.

Ioffe reports that Clarke introduced his subdifferential, also called the generalized gradient, in his thesis of 1973, and that it first appeared in print in 1975 [@clarke1975]. Ioffe also reports that Kruger introduced the limiting Fréchet subdifferential in mimeographed notes of 1981. He describes an approach to optimization in which an extremal principle replaces convex separation. He reports that Mordukhovich announced the coderivative criterion in a book of 1988, in a somewhat different form, and he points also to the paper of 1993 [@mordukhovich1993].

Burke and Hoheisel report that epi-convergence of convex functions goes back to papers of Wijsman of 1964 and 1966, where it is called infimal convergence. They report that the term epi-convergence is due to Wets, and they credit Wijsman with the continuity of the conjugate under epi-convergence [@burkehoheisel2013; @wijsman1966].

Absil, Mahony and Andrews report that Curry first gave an intuitive example of a descent path that does not converge, in 1944. Its surface has a spiral gully that winds around the unit circle, and the path has every point of the circle as a limit point [@absil2005]. For functions definable in o-minimal structures, Kurdyka proved a form of the inequality of Łojasiewicz in 1998 [@kurdyka1998; @lojasiewicz1963]. Bolte, Daniilidis and Lewis proved the inequality for nonsmooth subanalytic functions in 2007, and Attouch, Bolte, Redont and Soubeyran cite this work for the semialgebraic case [@boltedaniilidislewis2007; @attouchbolteredontsoubeyran2010]. The scheme of @thm:vrnl-finite-length, with a sufficient decrease and a relative error, is the one of Attouch, Bolte and Svaiter [@attouchboltesvaiter2013].

## Where it goes

Chapter 7 proves Hoffman's error bound, a global estimate of the distance to the solutions of a system of linear inequalities by the residual. It is a form of metric regularity in which the constant does not depend on the right-hand side. In $\mathbb{R}^n$, C4 uses the Mangasarian-Fromovitz condition for the KKT conditions in its Chapter 3, and the KL inequality for gradient descent in its Chapter 12. @cor:vrnl-mfcq shows that the condition is exactly the regularity of the constraint system, and @thm:vrnl-finite-length extends the convergence proof to nonsmooth functions.

## Other books

Rockafellar and Wets treat variational analysis in $\mathbb{R}^n$, with normal cones, subgradients, epi-convergence and set-valued maps [@rockafellar1998]. Clarke's book develops his generalized gradient [@clarke1990]. Mordukhovich treats the extremal principle and coderivatives in Banach spaces [@mordukhovich2006]. Dontchev and Rockafellar treat implicit functions and solution maps, with metric regularity at the center [@dontchevrockafellar2014]. Ioffe's survey of 2000 treats metric regularity and the calculus of subdifferentials [@ioffe2000].
