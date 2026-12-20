---
title: Notes
---

## History

W. Zachary watched a university karate club for three years, until it split into two clubs [@zachary1977]. He recorded the ties among its 34 members and predicted the split by a minimum cut between the instructor and the officer. His cut placed all members but one, member 9, with the club that they joined. The data of @sec:spc-opening are his.

W. Donath and A. Hoffman proposed in 1973 to partition a graph by its eigenvectors, and they bounded the cut by eigenvalues [@donath1973]. In the same year M. Fiedler called the second eigenvalue of the Laplacian the algebraic connectivity of the graph [@fiedler1973]. J. Cheeger proved in 1970 that the isoperimetric constant of a compact Riemannian manifold bounds the first nonzero eigenvalue of its Laplacian from below [@cheeger1970]. N. Alon and V. Milman proved the inequalities of this kind for graphs in 1985 [@alon1985]. A. Sinclair and M. Jerrum used the conductance in 1989 to bound how fast a Markov chain mixes, by the inequality of @thm:spc-cheeger for the transition matrix [@sinclair1989]. F. Chung built the theory of the normalized Laplacian in her book of 1997 [@chung1997].

J. Shi and J. Malik introduced the normalized cut in 2000 to segment images, with the eigenvectors of $L_{\mathrm{rw}}$ as its relaxation [@shimalik2000]. A. Ng, M. Jordan and Y. Weiss proposed the algorithm of @alg:spc-njw in 2002, and they explained its success by the ideal case and a perturbation bound [@ngjordanweiss2002]. U. von Luxburg compared the three Laplacians and the three graphs in her tutorial of 2007 [@vonluxburg2007].

## Where it goes

Chapter 11 of this volume reads the Gaussian weights as a kernel. The volume C12 Mathematics of Machine Learning uses graph Laplacians for learning on graphs and with few labels.

## Other books

F. Chung [@chung1997] proves the Cheeger inequality and many other bounds for the normalized Laplacian, with random walks as the main application. U. von Luxburg [@vonluxburg2007] gives a short survey of spectral clustering, with its three derivations from cuts, random walks and perturbation theory, and practical advice on the choice of the graph.
