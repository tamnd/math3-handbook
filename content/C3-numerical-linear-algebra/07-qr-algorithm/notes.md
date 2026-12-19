---
title: Notes
---

## History

Rutishauser's LR algorithm of 1958 factored $A_{k - 1} = L_k R_k$ and set $A_k = R_k L_k$ [@rutishauser1958]. It grew out of his quotient-difference algorithm, and it could break down without pivoting. Francis replaced the triangular $L_k$ by an orthogonal $Q_k$ [@francis1961]. In his second paper he added the Hessenberg form, deflation and the implicit double shift [@francis1962]. Kublanovskaya found the QR algorithm independently in the Soviet Union [@kublanovskaya1962].

Wilkinson analysed the rounding errors of the whole process in his book [@wilkinson1965], and proved the global convergence of the Wilkinson shift for symmetric tridiagonal matrices [@wilkinson1968]. The Fortran codes of the Handbook for Automatic Computation and of EISPACK carried the algorithm into practice. The exceptional shifts of @eq:qra-exceptional come from those codes.

Cuppen proposed divide and conquer in 1981 [@cuppen1981]. It became reliable when Gu and Eisenstat found the stable eigenvectors [@gu1995]. Braman, Byers and Mathias introduced aggressive early deflation and small bulge multishift steps [@bramanbyersmathias2002]. Dhillon and Parlett brought the method of multiple relatively robust representations [@dhillon2004].

## Where it goes

Chapter 10 restarts the Arnoldi process with QR steps on the small Hessenberg matrix (@thm:arn-implicit-restart). The Golub-Reinsch SVD algorithm of Chapter 5 (@alg:svdc-golub-reinsch) is the implicit symmetric QR step applied to $B^{\mathsf T} B$ without forming it. The generalized problem $A x = \lambda B x$ is solved by the QZ algorithm, a QR algorithm on two matrices at once.

## Other books

Watkins treats the QR algorithm as a family of bulge chasing methods, with full proofs [@watkins2007]. Golub and Van Loan give the algorithms in detail [@golubvanloan2013, Chapters 7 and 8]. Parlett is the classic on the symmetric case [@parlett1998]. Wilkinson's book is still the deepest account of the rounding errors [@wilkinson1965]. Trefethen and Bau give a short introduction [@trefethenbau1997, Lectures 28 to 30].
