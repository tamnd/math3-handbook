---
title: Half the pixels
---

The digits form the matrix $X \in \mathbb{R}^{1797 \times 64}$, one image of 8 by 8 grey levels from 0 to 16 in each row. It has 115008 entries. We hide entries by a fixed rule. Let $u_1, u_2, \dots$ be the uniform numbers of the generator SplitMix64 with the seed 12, the generator of the earlier chapters. Entry $(i, j)$, counted from 0, is observed when $u_{64 i + j + 1} < f$, for a chosen fraction $f$. For $f = \frac12$ this keeps 57646 entries, 50.1 percent. The masks are nested: an entry observed at $f = 0.3$ is also observed at $f = 0.5$.

The rule does not look at the values, so the entries are missing completely at random in the sense of @def:dmx-missing-mechanisms. A first guess fills each hidden entry with the mean of the observed entries of its column, as in @prop:dmx-mean-imputation. We measure a guess $\hat X$ by the relative error on the hidden entries,
$$ \frac{\lVert P_{\Omega^\perp}(\hat X - X) \rVert_F}{\lVert P_{\Omega^\perp}(X) \rVert_F} , $$ {#eq:mcp-test-error}
where $P_{\Omega^\perp}$ keeps the hidden entries and sets the others to zero. The column means give 0.555 at $f = \frac12$. They ignore the other pixels of the same image, which say much about the hidden ones.

## Low rank

The images are alike. The principal components of Chapter 3 showed that a few directions hold much of their spread. So we expect $X$ to be close to a matrix of low rank. A matrix of rank $r$ and size $n \times p$ is $A B^{\mathsf T}$ with $A$ of size $n \times r$ and $B$ of size $p \times r$, and it has $r(n + p - r)$ free numbers (@exr:mcp-degrees). For the digits and $r = 20$ this is 36820, less than the 57646 numbers that we observe. Counting does not prove that the hidden entries are fixed, but it makes the hope reasonable.

**Matrix completion** is the problem of finding the hidden entries of a matrix from the observed ones, under the assumption that the matrix has low rank or is close to a matrix of low rank. @fig:mcp-error compares the column means with soft-impute of @sec:mcp-soft-impute, run on the centred columns. At $f = 0.3, 0.5$ and $0.7$ soft-impute has the errors 0.458, 0.406 and 0.367, and the column means 0.559, 0.555 and 0.554.

::: figure fig:mcp-error {fig=c5-mcp-error width=0.8}
The relative error @eq:mcp-test-error on the hidden entries of the digits against the fraction observed, for the column means (dashed) and for soft-impute at the last penalty of its path.
:::

The digits are not exactly of low rank. The centred matrix has rank 61, and its singular values decrease slowly after the first few. So completion helps, but it does not reproduce the hidden pixels. In @sec:mcp-soft-impute a simulated matrix of exact rank 5 is completed to a relative error below $10^{-4}$.

The best known application has no pictures. A service for films has a matrix with one row for each user and one column for each film. An entry is the rating that a user gave a film. Each user rates few films, so almost all entries are missing, and they are not missing at random. The service recommends the films with the highest completed entries. The low rank model says that a few tastes explain the ratings.

::: check chk:mcp-opening
1. At $f = \frac12$, how many entries of the digits are hidden? Three pixels are 0 in every image. What does the column mean put in their hidden entries?
2. How many free numbers has a $1797 \times 64$ matrix of rank 5?
3. Why are the ratings of a film service not missing completely at random?
:::
