---
title: Notes
---

## History

The Kronecker product is older than its name. J. G. Zehfuss proved the formula $\det(A \otimes B) = (\det A)^m (\det B)^n$ in 1858, and K. Hensel attributed the product to L. Kronecker, who used it in his lectures. H. V. Henderson, F. Pukelsheim and S. R. Searle tell how the name came to stay [@henderson1983]. The word tensor comes from W. Voigt's work on crystals around 1900, and the calculus of tensors of G. Ricci-Curbastro and T. Levi-Civita treated a tensor as a table of numbers that changes in a fixed way with the coordinates.

The definition by a universal property with no coordinates came later. H. Whitney defined the tensor product of two abelian groups in 1938 as a quotient of a free group by the relations of bilinearity [@whitney1938], the construction of @sec:tp-construction. N. Bourbaki made it the standard definition for modules in the 1940s, and S. Lang's *Algebra* gives it in this form [@lang2002, Chapter XVI].

F. L. Hitchcock defined the rank of a tensor with several indices in 1927 as the least number of products in a sum that gives it [@hitchcock1927]. J. Håstad proved in 1990 that the rank of a three-way table is hard to compute [@hastad1990].

V. Strassen's paper of 1969 has the title "Gaussian elimination is not optimal" [@strassen1969]: with fast matrix multiplication he also solved linear systems and inverted matrices in $O(n^{2.81})$ operations. S. Winograd proved in 1971 that seven products are necessary for $2 \times 2$ matrices [@winograd1971]. The search for $\omega$ that followed, from the approximate algorithms of D. Bini and others in 1979 to the bound of 2024 [@vassilevskawilliams2024], is the story of @fig:tp-omega-bounds.

## Where it goes

Chapter 12 builds the exterior algebra inside the tensor powers $V \otimes \dots \otimes V$, as the alternating tensors of @exr:tp-sym-alt, and gives the determinant as the action of an operator on the top exterior power. Chapter 14 uses the Kronecker structure of the matrices that arise from grids, as the Laplacian of @exr:tp-kronecker-eigen. Tensor products of modules over rings, where bases may not exist and the tensor product can kill elements, come in A4 and A6. The extension of scalars of @sec:tp-extension is the first case of base change, which algebraic geometry and number theory use everywhere.

The tensor fields of differential geometry are sections of tensor products of tangent and cotangent spaces. Quantum mechanics describes a system of two parts by the tensor product of their state spaces, and the states that are not pure tensors are the entangled states.

## Other books

S. Roman's *Advanced Linear Algebra* [@roman2008, Chapter 14] treats the tensor product of vector spaces in the same spirit as this chapter, with the universal property first, and goes on to tensor algebras. P. Halmos [@halmos1958] defines tensor products by bilinear forms, a route that works in finite dimension. J. M. Landsberg's *Tensors: Geometry and Applications* [@landsberg2012] is the book for the rank and border rank of tensors and for the complexity of matrix multiplication. G. Golub and C. Van Loan [@golubvanloan2013, Chapter 12] cover the Kronecker product and the vec identity in numerical computation, and N. Higham [@higham2002, Chapter 23] analyses the errors of fast matrix multiplication.
