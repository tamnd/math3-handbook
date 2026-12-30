---
title: What is known
---

This section states results without proof. Each one comes from the paper cited with it.

Computing $f(x) = Gx/\sqrt k$ costs $kd$ steps, and $k = \lceil 4 \ln n/D \rceil$ is about $8\varepsilon^{-2} \ln n$ for small $\varepsilon$. Ailon and Chazelle made the map fast [@ailon2009]. Their fast Johnson-Lindenstrauss transform is $\Phi = PHD$, a product of three random matrices. Here $D$ is diagonal with random signs, $H$ is the Walsh-Hadamard matrix, and $P$ is a sparse random $k \times d$ matrix. The product $HD$ spreads out each vector, so that the sparse matrix $P$ can sample it, and $Hy$ costs $O(d \log d)$ steps by the fast transform. For $p = 1, 2$ they map into $\mathbb{R}^k$ with the $\ell_p$ norm in the time
$$ O\bigl(d \log d + \min\{d \varepsilon^{-2} \log n,
    \ \varepsilon^{p-4} \log^{p+1} n\}\bigr) . $$

The number of rows cannot be much smaller. Johnson and Lindenstrauss already showed that some sets of $n$ points need $\Omega(\log n)$ dimensions for $\varepsilon < \frac12$, as Larsen and Nelson report [@larsen2017]. The best bound for every map was then $\Omega(\varepsilon^{-2} \log n/\log(1/\varepsilon))$, due to Welch, Levenshtein and Alon. @exr:dimr-simplex-lower proves a weaker form: $k = \Omega(\log n)$ for each fixed $\varepsilon \le 1/6$. Its constant depends on $\varepsilon$, so it does not give $\Omega(\varepsilon^{-2} \log n)$ uniformly in $\varepsilon$. Larsen and Nelson closed the gap [@larsen2017]. For all $n, d \ge 2$ and $1/\min\{n, d\}^{0.4999} < \varepsilon < 1$, some set of $n$ points of $\mathbb{R}^d$ needs $k = \Omega(\varepsilon^{-2} \log n)$ for every map $f$ with @eq:dimr-jl, linear or not. So, as of 2026-12-29, the bound $k = O(\varepsilon^{-2} \log n)$ of @thm:dimr-jl is optimal for this range of $\varepsilon$, up to a constant factor.

For the Euclidean distance, Datar, Immorlica, Indyk and Mirrokni hash with $h(v) = \lfloor (\langle a, v \rangle + b)/w \rfloor$, where $a$ has independent standard normal entries, $b$ is uniform on $[0, w]$, and $w > 0$ is fixed [@dataretal2004]. Two points collide when their projections on the line of $a$ fall into the same piece of length $w$. They found by numerical computation that the exponent is below $1/c$ for $1 < c \le 10$. Andoni and Indyk reached $\rho = 1/c^2 + O(\log \log n/\log^{1/3} n)$ by projecting to a space of low dimension and cutting it with random balls [@andoniindyk2008]. For $c = 2$ the exponent tends to $\frac14$ for the Euclidean distance. For the Hamming distance, bit sampling gives at most $\frac12$, and by the lower bounds below no family does much better.

For a suitable radius $r$, lower bounds hold for every locality-sensitive family. Motwani, Naor and Panigrahy showed $\rho \ge (e^{1/c} - 1)/(e^{1/c} + 1) \ge 0.46/c$ in Hamming space, up to a term that tends to $0$, as O'Donnell, Wu and Zhou report [@odonnellwuzhou2014]. O'Donnell, Wu and Zhou improved this to $\rho \ge 1/c - o_d(1)$, if $p_2$ is not exponentially small in $d$ [@odonnellwuzhou2014]. Their bound gives $1/c^2$ for the Euclidean distance and $1/c$ for the Jaccard distance $1 - J$. These match the exponents of bit sampling, of the family of Andoni and Indyk, and of MinHash (@exr:dimr-minhash-rho). So, as of 2026-12-29, these three families are optimal among data-independent locality-sensitive families, up to terms that tend to $0$. Here data-independent means that the family is fixed before the points of $P$ are known. As of 2026-12-29, data-dependent hashing does better. Andoni and Razenshteyn choose the hash functions after they look at $P$. They reach the exponent $1/(2c^2 - 1)$ for the Euclidean distance and $1/(2c - 1)$ for the Hamming distance, up to a term that tends to $0$ [@andonirazenshteyn2015].

The proofs of this chapter bound the tails of a sum of independent squares directly. Concentration of measure gives a wider view: in a product of many probability spaces, almost every point lies near each set of probability $\frac12$. D4 proves one form of this, Talagrand's inequality (@thm:expo-talagrand), with the convex distance $d_T$. The volume P8 High-Dimensional Probability treats the subject at length.

## Where the chapter goes next

The next chapter returns to the local lemma of D4. There the lemma only proved that some good object exists; the next chapter finds one by an algorithm that draws again the variables of bad events.

::: check chk:dimr-known

1. For $c = 2$, compare $n^\rho$ for $n = 10^6$ with $\rho = \frac12$ and with $\rho = \frac14$.
2. Does the bound of Larsen and Nelson allow a nonlinear map to use fewer rows than @thm:dimr-jl, up to a constant factor?
:::
