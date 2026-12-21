---
title: Random projections and the Johnson-Lindenstrauss lemma
---

@fig:jll-opening takes the 1797 handwritten digits of Chapter 1 as bitmaps of 32 by 32 pixels, points of $\mathbb{R}^{1024}$ [@alpaydin1998]. A matrix of random normal numbers maps them to $\mathbb{R}^k$, with $k$ much smaller than 1024.

::: figure fig:jll-opening {fig=c5-jll-opening width=0.95}
The 1797 bitmaps as points of $\mathbb{R}^{1024}$, mapped to $\mathbb{R}^k$ by $x \mapsto Gx/\sqrt{k}$ with a matrix $G$ of independent standard normal numbers (seed 10). Each panel is a histogram of the ratio of the squared distance after the map to the squared distance before it, for 2000 random pairs of bitmaps (seed 12). From left to right $k = 10$, $40$ and $160$. The ratios have the standard deviations 0.399, 0.218 and 0.119, close to $\sqrt{2/k} = 0.447$, $0.224$ and $0.112$.
:::

The map does not look at the data, yet the ratios gather around 1, and closer as $k$ grows. With $k = 160$ every one of the 2000 ratios lies between 0.673 and 1.515.

This chapter explains why. The squared length of a projected vector is a sum of $k$ independent squares, so it concentrates around its mean. A tail bound for one vector and a union bound over the pairs give the lemma of Johnson and Lindenstrauss. A random map to $O(\varepsilon^{-2} \log n)$ dimensions keeps all the squared distances of $n$ points within the factors $1 \pm \varepsilon$, whatever the dimension $d$ is.

With a net in place of the finite set, the argument keeps the lengths of all vectors of a subspace. This gives least squares on a sketch, and explains the randomized SVD of C3.

The programs are in `examples/C5/sketch/`.

## Goals

After this chapter you can:

- project data with Gaussian and sign matrices, and measure the distortion of all the pairwise distances;
- define sub-Gaussian random variables, and prove their tail bound and the bound for their weighted sums;
- prove the tail bound of the chi-squared mean and the Johnson-Lindenstrauss lemma, and compute its number of rows;
- build a net of the sphere, and prove that $O(d/\varepsilon^2)$ random rows embed a subspace of dimension $d$;
- solve least squares on a sketch, and bound its residual;
- read the randomized SVD of C3 as a random projection, and compare random projections with principal components for nearest neighbours.

## Prerequisites

From P1 you need the [[moment-generating-function|moment generating function]] (@def:mgf, @prop:mgf-normal, @thm:mgf-sum-independent), Markov's inequality and the bound of Chernoff (@thm:markov-inequality, @thm:chernoff-bound), the union bound (@thm:union-bound), and Hoeffding's lemma and inequality (@lem:lln-hoeffding-lemma, @thm:hoeffding). You also need the [[standard-normal-distribution|standard normal distribution]] and its affine maps (@thm:normal-affine). From P2 you need the [[chi-squared-distribution|chi-squared distribution]] and its moment generating function (@prop:sdist-chi-squared-mgf). From N3 you need [[epsilon-net|nets]] (@def:cpt-epsilon-net). From A1 you need [[least-squares-solution|least squares]] (@thm:normal-equations, @thm:least-squares-qr), [[singular-value|singular values]], the theorem of Rayleigh (@thm:rayleigh) and the [[condition-number|condition number]] (@def:condition-number). From C1 you need the [[preconditioner|preconditioner]] (@def:itm-preconditioner), and from C3 the [[randomized-svd|randomized SVD]] (@alg:svdc-randomized, @prop:svdc-randomized). From Chapter 1 of this volume you need squared distances and the Gram matrix (@def:dmx-gram, @thm:dmx-gram-distance), and from Chapter 3 the [[principal-score|principal scores]] and the best approximation of low rank (@def:eym-scores, @thm:eym-mirsky-approximation).
