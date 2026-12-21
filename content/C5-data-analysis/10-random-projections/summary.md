---
title: Summary
---

- A Gaussian random projection is the map $f(x) = Gx/\sqrt{k}$, where the $k \times d$ matrix $G$ has independent standard normal entries (@def:jll-random-projection, @alg:jll-gaussian). It keeps each squared length on average.
- A random variable is sub-Gaussian with the variance proxy $\sigma^2$ when its moment generating function is at most $e^{\sigma^2 t^2/2}$ (@def:jll-subgaussian). Normal and bounded variables with the mean 0 are sub-Gaussian (@prop:jll-gaussian-bounded). The tails fall as $2e^{-s^2/(2\sigma^2)}$ (@prop:jll-subgaussian-tail), and the proxies of independent terms add (@thm:jll-subgaussian-sum). Hoeffding's inequality follows.
- For a fixed $x$, $\lVert Gx \rVert^2 / \lVert x \rVert^2$ has the law $\chi^2(k)$, and $P(\lvert Q/k - 1 \rvert \ge \varepsilon) \le 2 e^{-k(\varepsilon^2/2 - \varepsilon^3/3)/2}$ (@thm:jll-chi-squared). Sign matrices and sparse sign matrices satisfy the same bound (@prop:jll-signs, @alg:jll-signs).
- The Johnson-Lindenstrauss lemma: $k \ge 4 \ln n / (\varepsilon^2/2 - \varepsilon^3/3)$ rows keep all the squared distances of $n$ points within $1 \pm \varepsilon$ with probability at least $1/n$, in any dimension (@thm:jll-lemma). For the 1797 bitmaps and $\varepsilon = 0.5$ it asks for 360 rows, and one draw needed 310. No map can do better than $c \, \varepsilon^{-2} \ln n$ in general (@prop:jll-lower-bound).
- The principal components keep the distances of the bitmaps better than a random map, but only the random map has a guarantee for every set of points.
- A $\rho$-net of the sphere $S^{d-1}$ with at most $(1 + 2/\rho)^d$ points exists (@thm:jll-net). With @lem:jll-net-norm it shows that $m$ of the order $(d + \ln(1/\delta))/\varepsilon^2$ Gaussian rows embed a whole subspace of dimension $d$ (@def:jll-subspace-embedding, @thm:jll-subspace).
- Sketch-and-solve replaces $\min \lVert Xb - y \rVert$ by $\min \lVert S(Xb - y) \rVert$. If $S$ embeds the column space of $[X \ y]$, the squared residual is within the factor $(1 + \varepsilon)/(1 - \varepsilon)$ of the least one (@def:jll-sketch, @thm:jll-sketch, @alg:jll-sketch-ls). The sketch also gives a preconditioner.
- The range finder of the randomized SVD projects the rows of $A$ at random. Nearest neighbours in the projected space are nearest up to the factor $(1 + \varepsilon)/(1 - \varepsilon)$, but on the bitmaps the principal scores recover more of the 10 nearest neighbours (@alg:jll-knn-recall).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $G$ | the $k \times d$ standard normal matrix of a random projection | @sec:jll-opening |
| $\varepsilon$ | the distortion: squared lengths stay within the factors $1 \pm \varepsilon$ | @sec:jll-opening |
| $\operatorname{subG}(\sigma^2)$ | the sub-Gaussian random variables with the variance proxy $\sigma^2$ | @sec:jll-subgaussian |
| $\chi^2(k)$ | the chi-squared distribution with $k$ degrees of freedom | @sec:jll-norm |
| $S$ | a sketch matrix, random with $m$ rows and $n$ columns | @sec:jll-subspace |
