---
title: Notes
---

## History

Andrei Markov introduced the chains that carry his name in 1906 [@markov1906]. He wanted to show that the law of large numbers holds for quantities that depend on each other, and not only for independent ones. He proved that the averages of a chain with two states settle down, as the shares in @ex:mk-city do. In a later paper of 1913 he counted the vowels and consonants in the first 20,000 letters of the poem Eugene Onegin by Pushkin, and treated the text as a chain with two states. That count was one of the first statistical studies of a text.

Oskar Perron proved in 1907 that a matrix with positive entries has a positive eigenvalue that is larger in size than all the others, with an eigenvector of positive entries [@perron1907]. For a stochastic matrix this eigenvalue is 1, and the eigenvector is the steady state of @thm:perron-positive. Georg Frobenius extended the theorem between 1908 and 1912 to matrices with entries at least 0, such as the link matrix of a web. Volume A2 proves the theorem of Perron and Frobenius.

Gustav Kirchhoff studied the currents in a network of wires in 1847, as a student [@kirchhoff1847]. He wrote the laws of the currents and voltages with what we now call the incidence matrix, and he solved the equations by counting the spanning trees of the network, the result of @exr:lap-matrix-tree. The Laplacian matrix of a graph is the matrix of his equations. Much later, in 1973, Miroslav Fiedler called the second smallest eigenvalue of the Laplacian the algebraic connectivity of the graph, and proved that it is positive exactly when the graph is connected [@fiedler1973]. Its eigenvector, now called the Fiedler vector, became a standard tool to cut graphs into pieces.

In 1998 Sergey Brin and Lawrence Page, then students at Stanford, described their search engine Google [@brin1998]. Its rank of the pages is the steady state of a Markov chain with damping, the matrix $G$ of @eq:mk-google, computed by the power method on a web of millions of pages. The idea that the importance of a node depends on the importance of its neighbours is older, and had appeared in the study of citations and of social networks.

Systems of linear differential equations with constant coefficients go back to the eighteenth century, to Leonhard Euler and Joseph-Louis Lagrange and their studies of vibrations and of the orbits of the planets. Aleksandr Lyapunov wrote his thesis on the stability of motion in 1892, and his test for a system near an equilibrium uses the real parts of the eigenvalues of @prop:stability. The textbook of Morris Hirsch and Stephen Smale, now with Robert Devaney [@hirsch2013], made the language of phase portraits and the trace-determinant plane standard in teaching. Cleve Moler and Charles Van Loan compared the methods that compute $e^A$ in 1978, and again twenty-five years later [@molervanloan2003]. Scaling and squaring, the method of @alg:expm, came out as one of the best.

## Where it goes

Chapter 12 proves the spectral theorem for symmetric matrices, which gives the Laplacian its basis of perpendicular eigenvectors and its real eigenvalues. Chapter 13 uses the same ideas for the singular value decomposition. Volume A2 proves the theorem of Perron and Frobenius in full, and gives the Jordan form, which computes $e^{tA}$ for each matrix, also when $A$ is not diagonalizable.

Markov chains are a large part of probability theory. They are the basis of Markov chain Monte Carlo, which samples from a distribution by running a chain whose steady state is that distribution, and of the hidden Markov models of speech recognition. The Laplacian is the starting point of spectral graph theory and of spectral clustering, which groups data points by the eigenvectors of a graph that joins similar points. The equation $\mathbf{x}' = A\mathbf{x}$ is the linear part of each system of differential equations near an equilibrium, and the stability of a nonlinear system near the equilibrium often follows from the eigenvalues of that linear part. The study of stiff systems leads to the implicit methods of numerical analysis, which stay stable for large steps.

## Other books

[@strang2023, Chapter 6] treats differential equations and the exponential of a matrix at the level of this chapter, next to the eigenvalues they come from, with many examples. [@hirsch2013, Chapters 2 to 6] develops linear systems of differential equations with their phase portraits, and the exponential of a matrix, with many pictures. For Markov chains, any introduction to probability has a chapter on them. For PageRank, the paper [@brin1998] is short and readable.
