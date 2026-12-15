---
title: Notes
---

## History

The Kronecker product is older than its name. J. G. Zehfuss proved the formula $\det(A \otimes B) = (\det A)^m (\det B)^n$ in 1858, and K. Hensel attributed the product to L. Kronecker, who used it in his lectures. H. V. Henderson, F. Pukelsheim and S. R. Searle tell how the name came to stay [@henderson1983]. In geometry and physics, products of vectors with several indices appear in the work of W. Voigt on crystals around 1900, where the word tensor comes from, and in the absolute differential calculus of G. Ricci-Curbastro and T. Levi-Civita that Einstein used for general relativity. There a tensor was a table of numbers that changes in a fixed way when the coordinates change.

The definition by a universal property with no coordinates came later. H. Whitney defined the tensor product of two abelian groups in 1938 as a quotient of a free group by the relations of bilinearity [@whitney1938], the construction of @sec:tp-construction. N. Bourbaki made it the standard definition for modules in the 1940s, and S. Lang's *Algebra* gives it in this form [@lang2002, Chapter XVI].

F. L. Hitchcock defined the rank of a tensor with several indices in 1927 as the least number of products in a sum that gives it [@hitchcock1927]. The idea was revived in psychology in the 1970s, where three-way tables of data are decomposed into a few products, and is now used in signal processing and data analysis. J. Håstad proved in 1990 that the rank of a three-way table is hard to compute [@hastad1990].

V. Strassen's paper of 1969 has the title "Gaussian elimination is not optimal" [@strassen1969]: with fast matrix multiplication he also solved linear systems and inverted matrices in $O(n^{2.81})$ operations. S. Winograd proved in 1971 that seven products are necessary for $2 \times 2$ matrices [@winograd1971]. The search for $\omega$ that followed is the story of @fig:tp-omega-bounds: the approximate algorithms of D. Bini and others in 1979, the asymptotic theory of A. Schönhage and of Strassen in the 1980s, the method of D. Coppersmith and S. Winograd in 1990, and the refinements since 2010 by A. Stothers, V. Vassilevska Williams, F. Le Gall and others, up to the bound of 2024 [@vassilevskawilliams2024]. In 2022 a program trained by reinforcement learning found new decompositions of small matrix multiplication tensors [@fawzi2022].

## Where it goes

Chapter 12 builds the exterior algebra inside the tensor powers $V \otimes \dots \otimes V$, as the alternating tensors of @exr:tp-sym-alt, and gives the determinant as the action of an operator on the top exterior power. Chapter 14 uses the Kronecker structure of the matrices that arise from grids, as the Laplacian of @exr:tp-kronecker-eigen. Tensor products of modules over rings, where bases may not exist and the tensor product can kill elements, come in A4 and A6. The extension of scalars of @sec:tp-extension is the first case of base change, which algebraic geometry and number theory use everywhere.

In analysis and geometry, the tensor fields of differential geometry are sections of tensor products of the tangent and cotangent spaces, and contraction is the operation of the last section in a point of a manifold. Quantum mechanics describes a system of two parts by the tensor product of their state spaces, and the states that are not pure tensors are the entangled states. In computing, the rank of matrix multiplication tensors connects with the complexity theory of C1 and C3, and tensor decompositions are a tool of data analysis and machine learning.

## Other books

S. Roman's *Advanced Linear Algebra* [@roman2008, Chapter 14] treats the tensor product of vector spaces in the same spirit as this chapter, with the universal property first, and goes on to tensor algebras. P. Halmos's *Finite-Dimensional Vector Spaces* [@halmos1958] defines tensor products by bilinear forms, a classical route that works in finite dimension. S. Lang's *Algebra* [@lang2002, Chapter XVI] is the standard reference for tensor products of modules. J. M. Landsberg's *Tensors: Geometry and Applications* [@landsberg2012] is the book for the rank and border rank of tensors and for the complexity of matrix multiplication. G. Golub and C. Van Loan [@golubvanloan2013, Chapter 12] cover the Kronecker product and the vec identity in numerical computation, and N. Higham [@higham2002, Chapter 23] analyses the errors of fast matrix multiplication.
