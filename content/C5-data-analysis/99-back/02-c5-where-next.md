---
title: Where to go next
---

You can now turn a table of data into a matrix, fit and check a linear model, and compute principal components with the proof that the truncated SVD is the best approximation of lower rank. You can shrink a fit by ridge regression or the lasso, build a classifier and measure it on held-out data, and choose a model by cross-validation. You can cluster data by k-means, by EM or by the eigenvectors of a graph Laplacian. You can project data into fewer dimensions with a proved bound, fit a model with a kernel, and complete a matrix from a few of its entries. These skills open several roads.

## C12 Mathematics of Machine Learning

This book checked every claim about prediction on data that the fit did not see. C12 asks when a proof can replace that check, for the classifiers of Chapter 5 and the choice of a model in Chapter 6. It bounds the error of a classifier on new data by its error on the training data plus a term for the size of the sample and the richness of the class. Its milestone is the fundamental theorem of PAC learning: a class of classifiers can be learned from a finite sample exactly when its VC dimension is finite. C12 goes on to Rademacher complexity, margins, the reproducing kernel Hilbert spaces of Chapter 11, stability, where the ridge penalty of Chapter 4 explains why a method generalizes, boosting and neural networks. C12 needs P8 High-Dimensional Probability as well as this book.

## C30 Topological Data Analysis

Chapters 7 and 9 looked for groups, which are the simplest shapes in data. Points sampled near a circle form one group with a loop that no clustering sees. C30 measures such shape by persistent homology. It builds a complex on the data at every scale and records when each component, loop or void is born and dies, in a barcode. In dimension $0$ the barcode is single linkage clustering: the components die at the lengths of the edges of the minimum spanning tree of Section 7.5. The milestone of C30 is the isometry theorem: the interleaving distance between two persistence modules equals the bottleneck distance between their barcodes. So a small change in the data changes the barcode by a small amount. C30 needs G5 Algebraic Topology and P3 Probability Theory as well as this book.

## C26 Randomized Numerical Linear Algebra

Chapter 10 solved least squares on a sketch, and Section 10.7 read the randomized SVD of C3 as a random projection. C26 makes sketches the main tool for large matrices. Its milestone is the bound of Halko, Martinsson and Tropp for the randomized range finder. With a Gaussian sketch and a few extra columns, its expected error is within a small factor of the best error of rank $k$. C26 also builds sparse embeddings, preconditions least squares by a sketch, and estimates the trace of a matrix from its products with vectors. Its Nyström approximation compresses the Gram matrices of Chapter 11. C26 needs C3 Numerical Linear Algebra and P8 High-Dimensional Probability.

## P3 Probability Theory

The proofs of Chapter 10 rest on bounds for the tail of a sum of independent variables. P3 builds probability on measure and puts these bounds in place. Its Section 8.5 proves Cramér's theorem, the exact exponential rate of such tails, of which the chi-squared bound of Section 10.3 is an upper bound. Its Section 8.6 proves Sanov's theorem with the relative entropy, which in Chapter 8 is the gap between the log-likelihood and the lower bound that EM raises. Its Section 10.8 proves the inequality of Azuma and Hoeffding for martingales with bounded steps. P3 needs P1 Probability and N6 Measure.

## N7 Functional Analysis

Chapter 11 built a Hilbert space of functions from a kernel. N7 is the theory of such spaces. Its Chapter 2 proves the theorem of orthogonal projection in a Hilbert space, the step behind the representer theorem. Its Chapter 10 proves the spectral theorem for compact self-adjoint operators, and its Section 10.6 proves Mercer's theorem. A continuous positive definite kernel on a compact set is a uniformly convergent sum of products of the eigenfunctions of its integral operator. This sum writes the feature map of Chapter 11 as a sequence of coordinates, and kernel principal components approximate the eigenfunctions at the data points. N7 needs N6 Measure and A2 Advanced Linear Algebra.

## Other books

The Elements of Statistical Learning of Hastie, Tibshirani and Friedman [@hastie2009] treats most methods of this book with more examples, and it is free on the web. Foundations of Data Science by Blum, Hopcroft and Kannan [@blumhopcroftkannan2020] treats high dimensions, random projections, the SVD and clustering from the side of computer science. Strang's Linear Algebra and Learning from Data [@strang2019] puts the linear algebra of Chapters 3 and 12 in front. Bishop's Pattern Recognition and Machine Learning [@bishop2006] treats mixtures, EM and kernels from the Bayesian side. Wainwright's High-Dimensional Statistics [@wainwright2019] proves the rates of the lasso, concentration and the recovery of low-rank matrices in full.
