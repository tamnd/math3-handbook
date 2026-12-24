---
title: Where to go next
---

You can now bound the tail of a sum, of a function of many variables and of a supremum. You know four ways to a supremum: a net, a comparison, a count of patterns and a chain. You also know that the last one gives the truth for Gaussian processes, up to a constant. These skills open several roads.

## P9 Random Matrices

Chapters 6 to 8 bounded the largest and the smallest singular value of a random matrix for each size. P9 asks for the limit of all eigenvalues together. It proves the semicircle law and the law of the largest eigenvalue at the edge, and its last chapters treat matrices with entries that need not be Gaussian. It needs N5 Complex Analysis as well.

## P15 High-Dimensional Statistics

Chapter 11 found a sparse vector from few measurements. P15 studies the estimate from noisy data with more unknowns than observations. It also shows what no estimate can do. It needs P7 Mathematical Statistics as well.

## C12 Mathematics of Machine Learning

A machine learns when its error on new data is close to its error on the sample. Chapter 9 bounded the difference for classes with a finite VC dimension. C12 builds the theory of learning from this point, with margins, kernels and neural networks. It needs C5 Data Analysis as well.

## C26 Randomized Numerical Linear Algebra

A large matrix can be replaced by a small random sketch of it. The bounds of Chapters 6 and 7 say how small the sketch can be. C26 uses this for least squares, for singular values and for low rank approximation. It needs C3 Numerical Linear Algebra as well.

## N46 and G42: convex bodies in high dimension

After a suitable linear map, a random section of low dimension of a convex body in high dimension is almost a ball. This is Dvoretzky's theorem, and its proof uses the concentration of Chapter 3 or the inequality of Gordon in Chapter 8. N46 is about normed spaces of finite dimension, and G42 is about volume. The milestone of G42 is the solution of Bourgain's slicing problem by Klartag and Lehec in 2024.

## P4 Stochastic Processes

This book bounds the supremum of a Gaussian process. P4 builds such processes, studies their paths and their stationary laws, and uses them as models. It needs P3 and not this book, so you can read it now.

## P14 and N21

The logarithmic Sobolev inequality of Chapter 5 also says how fast a Markov chain forgets its start. P14 is about this use. The transport of one law to another, from Section 5.8, has a geometry of its own, and N21 is the volume on it.

## Other books

Five books cover much of the ground of this one, each with its own order and taste.

- R. Vershynin, *High-Dimensional Probability*, is close to our Chapters 1 to 3 and 6 to 11, and to the matrix deviation inequality of Chapter 12. It has many uses in data science.
- S. Boucheron, G. Lugosi and P. Massart, *Concentration Inequalities*, goes deeper into the entropy method of Chapter 5 and into the inequalities of Chapter 4.
- M. Ledoux, *The Concentration of Measure Phenomenon*, shows the same fact in geometry, in Markov chains and in product spaces.
- M. J. Wainwright, *High-Dimensional Statistics*, applies the tools to estimation, with sharp rates.
- M. Talagrand, *Upper and Lower Bounds for Stochastic Processes*, continues Chapter 12 to processes that are not Gaussian.

Reread your own notes with one question in mind. For each theorem, which finite set stands in the place of the infinite one, and what does each point of it cost? A net pays the same for each point. A chain pays at each scale. In Chapter 12 the price depends on the point. A reader who can name the finite set and the price of each proof can find the proof again.
