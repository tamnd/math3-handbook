---
title: Projections and tables with gaps
---

Two methods of data science in C5 use the same ideas.

## Random projections and matrix completion {#sec:cpsr-c5-link link=C5}

*Random projections.* The lemma of Johnson and Lindenstrauss (@thm:jll-lemma) maps $n$ points of $\mathbb{R}^d$ to a space of small dimension by a random matrix and keeps all distances up to a factor $1 \pm \varepsilon$. Its proof uses the tail bound of @lem:cpsr-concentration, written there for a chi-squared variable (@thm:jll-chi-squared), and then the union bound over the pairs of points. There the vectors are the finitely many differences of the points. Here they are the infinitely many sparse vectors, so we need a net as a third tool. C5 has the same net argument for one subspace in @thm:jll-subspace, with the rows $\frac{24}{\varepsilon^2} (d \log 9 + \log \frac2\delta)$. @thm:cpsr-gaussian is this bound for $\binom Ns$ subspaces at once. The logarithm of the number of subspaces is the new term $s \log \frac{eN}{s}$. Random signs work in both places (@prop:jll-signs).

*Matrix completion.* A table of ratings has many gaps, and we want to fill them. If the full table is a matrix $M$ of small rank, it has few degrees of freedom, as a sparse vector has. The singular values of $M$ form a sparse vector, and the number of nonzero ones is the rank. The sum of the singular values, the [[nuclear-norm|nuclear norm]] (@def:mcp-nuclear), takes the place of the 1-norm. The recovery problem is to find the matrix of smallest nuclear norm that agrees with the known entries.

| | Sparse vectors | Matrices of small rank |
| --- | --- | --- |
| what is small | $\lVert x \rVert_0$ | $\operatorname{rank} M$ |
| the convex problem | smallest $\lVert z \rVert_1$ | smallest $\lVert Z \rVert_*$ |
| the data | $m$ random products | $m$ random entries |
| what can go wrong | sparse vectors in the null space | matrices with one large entry |
| the number of data | $C k \log \frac Nk$ | $C r (n_1 + n_2) \log^2 n_2$ |

One difference is important. The entries of a matrix are not random mixtures. The matrix with a single $1$ has rank $1$, and we learn nothing about it until we see that entry (@prop:mcp-unrecoverable). So the measurements do not have a restricted isometry property for all matrices of small rank. The theorem of C5 (@thm:mcp-recovery) needs a further condition on $M$, the incoherence (@def:mcp-incoherence). The same happens for vectors: if we measure single entries of $x$, we find a sparse $x$ only by luck. This is why the scanner is fortunate. It measures Fourier coefficients, and each of them is a mixture of all points of the picture.

::: check chk:cpsr-link-c5
1. How many differences does the lemma of Johnson and Lindenstrauss control for $n$ points?
2. An $n \times n$ matrix of rank $r$ has $r(2n - r)$ degrees of freedom. Compare this number for $n = 1000$ and $r = 5$ with the number of entries.
3. Which vector plays the role of the matrix with a single $1$ when we measure Fourier coefficients?
:::
