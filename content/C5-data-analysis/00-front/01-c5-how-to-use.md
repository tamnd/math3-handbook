---
title: How to use this book
---

The 150 iris flowers of Fisher and Anderson have four measurements each, in centimetres [@fisher1936; @anderson1935]. The sample covariance matrix of the four measurements has the eigenvalues $4.2282$, $0.2427$, $0.0782$ and $0.0238$. Their sum is the total variance $4.5729$, and the first eigenvalue holds $92.46$ percent of it. Standardize the four body measurements of the 342 Palmer penguins that have all four [@gorman2014], and the shares of the eigenvalues are $68.84$, $19.31$, $9.13$ and $2.71$ percent. Two components hold $88.16$ percent of the variance, and three hold $97.29$ percent. A random projection of $n$ points into $k$ dimensions keeps every squared distance between two of the points within a factor $1 \pm \varepsilon$, with a positive probability, when $k \ge 4 \ln n / (\varepsilon^2/2 - \varepsilon^3/3)$. This is the bound of Dasgupta and Gupta. For the $1797$ handwritten digits and $\varepsilon = 0.5$ the right side is $359.7$, so $k = 360$ dimensions are enough. The digits of $8$ by $8$ pixels have $64$ coordinates already, so there the bound gives nothing. Chapter 10 therefore uses the same digits as bitmaps of $32$ by $32$ pixels, where $360$ coordinates replace $1024$.

The programs of the book compute each of these numbers from the data files, and this book explains them. It treats a table of data as a matrix and applies the linear algebra, optimization and probability of its prerequisites to that matrix. It asks what a method finds in the data, when it finds the truth, and how to check it on data that the method did not see. Its milestone is the theorem of Eckart, Young and Mirsky: the truncated singular value decomposition gives the best approximation of lower rank in every unitarily invariant norm. @fig:c5-chapter-graph shows the four parts of the book and how they depend on each other.

::: figure fig:c5-chapter-graph {fig=c5-front-chapter-graph width=0.95}
The twelve chapters of this book in four parts, with short titles. Every part uses Part I, so Part I is drawn as a band under the others. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. In Part III, only Section 8.6 uses Part II.
:::

## Why read it

A1, P2, C3, C4 and D3 proved the theorems of least squares, principal components, the SVD, convex duality and graph spectra. This book takes these theorems to real tables of wines, tumours, digits and cars. Which columns matter? How many groups are in the rows? Does a model that fits the table also predict a new row?

When you finish the book, you can:

- load a table of data, encode its variables, centre and scale it, and choose a distance for it;
- fit a linear model with basis expansions, the Huber loss or a quantile loss, and read its diagnostics;
- compute principal components, choose their number, prove the theorem of Eckart, Young and Mirsky in every unitarily invariant norm, and place points from a table of distances by classical scaling;
- fit ridge regression and the lasso, follow the lasso path, and say when the lasso finds the true support;
- build a classifier by discriminant analysis, logistic regression or nearest neighbours, and measure it by a confusion matrix and a ROC curve;
- choose a model by cross-validation, Mallows's $C_p$, AIC or BIC, and explain the bias and the variance of each choice;
- cluster data by k-means, k-means++, hierarchical clustering, a Gaussian mixture fitted by EM, and the eigenvectors of a graph Laplacian;
- reduce the dimension of data by a random projection with a proved bound on the distortion, and solve least squares on a sketch;
- use a kernel to fit nonlinear regression, a support vector machine and kernel principal components;
- complete a matrix of low rank from a few of its entries by the nuclear norm.

## Who this book is for

The book is for students in the third year of university who have finished P2 Statistics, C3 Numerical Linear Algebra, C4 Optimization and D3 Graph Theory. Through them it uses A1, A2, C1, D1, F1, N1, N2, N3 and P1, and the school volumes. It is also for scientists, analysts and programmers who fit models with a library and want to know what its answer guarantees. C12 Mathematics of Machine Learning and C30 Topological Data Analysis start from this book. Take the test @sec:c5-are-you-ready first. It takes about 45 minutes, and each answer in @sec:c5-answers names the section of an earlier book that teaches the skill.

## The four rules and how to use them

1. Each method meets real data before it meets a theorem. @sec:c5-data gives the source, the licence and the size of the nine data sets. Where a theorem needs a known truth, the book uses simulated data, says so, and fixes the seed. Run the program of a section on its data before you read the proof.
2. Each theorem is followed by a check on data: the program prints the quantity that the theorem bounds and the bound. Say what the theorem predicts before you read the proof. When the two sides are far apart, ask which assumption is loose for this data.
3. Every claim about prediction is checked on data that the fit did not see, with the split and the seed given. Change the seed and run the program again. A result that moves much with the seed is weaker than it looks.
4. Every figure is drawn by a program in `figs/C5/`, and every number comes from a program in `examples/C5/`. Ask what each figure would look like if the method had failed.

Work in a group if you can. Two friends run a program with two seeds and compare. After a proof, close the book, write the proof again, and explain it to a friend who asks where each assumption is used.

## How a chapter goes

1. A figure of a data set and a question that the chapter answers.
2. Goals, and the chapters of this book and of earlier books that the chapter uses.
3. Seven sections. The first asks the question on one data set. The later ones give definitions, methods, theorems with full proofs, and checks on data. A long proof starts with its plan in numbered steps. The last section says what the chapter did not cover and where that is treated.
4. Each method in pseudocode and as a program in Go.
5. "Check yourself" questions at the end of each section, with answers at the end of the chapter.
6. Notes, with the history of the ideas and other books, and a summary.
7. Eighteen exercises. One star (★) is a direct use of a section, two stars (★★) need two sections or a choice of method, three stars (★★★) need an idea, and four stars (★★★★) come from research papers. Exercises marked (Compute) ask you to run and change a program on a data set. One exercise is in Lean, which F1, Chapter 12 teaches you to read. Every exercise has a solution or a hint at the end of its chapter.

Sections 8.7 and 10.7 point to P3 Probability Theory, and Section 11.3 to N6 Measure. These are Link sections to books that are not prerequisites, and nothing later depends on them.

## Notation

The data matrix $X$ is $n$ by $p$, with one row for each case and one column for each variable. Its rows are $x_i^{\mathsf T}$ for $i = 1$ to $n$. A1 writes $N$ by $d$ for the same matrix. $X_c$ is the centred data, $y \in \mathbb{R}^n$ the response, and $\beta \in \mathbb{R}^p$ a vector of coefficients. A hat marks an estimate, as $\hat\beta$. $S = X_c^{\mathsf T} X_c / (n - 1)$ is the sample covariance matrix, as in A1. $H = X (X^{\mathsf T} X)^{-1} X^{\mathsf T}$ is the hat matrix of P2. For a fit that is linear in $y$, $S_\lambda$ is the smoother matrix with $\hat y = S_\lambda y$. $\lambda \ge 0$ is the weight of a penalty, as in the lasso objective $\lVert y - X\beta \rVert^2 / (2n) + \lambda \lVert \beta \rVert_1$. With an index, $\lambda_j$ is an eigenvalue, numbered from the largest for a covariance matrix and from the smallest for a Laplacian.

$\sigma_j$ is the $j$th singular value of a matrix, in decreasing order, and $\lVert A \rVert_* = \sum_j \sigma_j$ is the nuclear norm. $K$ is the Gram matrix of a kernel $k$, with the entries $K_{ij} = k(x_i, x_j)$. For a graph with the weight matrix $W$ and the diagonal matrix $D$ of degrees, $L = D - W$ is the Laplacian, $L_{\mathrm{sym}} = D^{-1/2} L D^{-1/2}$ the normalized Laplacian and $L_{\mathrm{rw}} = D^{-1} L$ the random walk Laplacian. $\varphi(G)$ is the conductance of the graph $G$. Other books of the series use $L$, $S$, $K$ and $\varphi$ for other things. A reference such as "P2, Theorem 10.2" points to a theorem of P2. The Go programs index arrays from 0.

## The four parts

Part I, Chapters 1 to 4, treats data and linear models. It turns a table into a matrix, fits linear models to the cars, proves the milestone, and shrinks the fit of the wines by ridge regression and the lasso. Part II, Chapters 5 and 6, treats prediction: classifiers for the tumours, and the choice of a model by bias and variance, criteria and cross-validation. Part III, Chapters 7 to 9, finds groups in data without labels: k-means and hierarchical clustering, mixtures fitted by EM, and spectral clustering. Part IV, Chapters 10 to 12, treats high dimensions: random projections, kernel methods and matrix completion.

## The programs

The Go programs are in `examples/C5`, in the module `github.com/tamnd/math3-handbook/examples`, with one package for each chapter and the package `dataset`, which reads the files in `examples/C5/data`. They use only the standard library of Go, and their tests check them against the theorems and against answers found by hand.

## Reading paths

You can read the book in order. The paths below are shorter, and each one is closed: every section on a path uses only sections on the same path.

- The core, for every reader: Chapters 1 to 6.
- To the milestone: Chapters 1 and 3.
- Prediction: the core, then Sections 11.1 to 11.6.
- Clustering: Chapters 1, 3 and 7, Sections 8.1 to 8.5 and 8.7, and Chapter 9. Section 8.6 uses the criteria of Chapter 6, so this path leaves it out.
- High dimensions: the core, then Chapters 10, 11 and 12.
- To C12 Mathematics of Machine Learning: all chapters. Chapters 5, 6, 10 and 11 matter most for C12.
- To C30 Topological Data Analysis: Chapters 1, 3, 7 and 9.
- A course of one semester: Chapters 1 to 7 and 9.
