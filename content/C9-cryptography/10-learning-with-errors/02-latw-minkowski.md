---
title: Short vectors
---

How short can a nonzero vector of a lattice be? In the running lattice we can search by hand. A point $(x, y)$ of length at most $\sqrt{13}$ has $\lvert x \rvert \le 3$. For each such $x$ the condition $y \equiv 3x \pmod{11}$ leaves a few values of $y$, and the short points among them are $\pm(1, 3)$, of squared length $10$, and $\pm(3, -2)$, of squared length $13$. Every other nonzero point is longer. In dimension $500$ no such search ends, and this section names the numbers and the problems that the rest of the chapter is about.

## The successive minima

::: definition def:latw-minima (Successive minima)
Let $L$ be a lattice of rank $k$ in $\mathbb{R}^n$, and let $\lvert x \rvert$ be the Euclidean length. For $i = 1, \ldots, k$, the $i$-th successive minimum $\lambda_i(L)$ is the least $r \ge 0$ such that the closed ball of radius $r$ about $0$ contains $i$ linearly independent vectors of $L$. In particular $\lambda_1(L)$ is the length of a shortest nonzero vector of $L$.
:::

The least $r$ exists because a ball holds only finitely many points of $L$. Let $L$ have full rank with the basis $B$. A point $v = aB$ of length at most $r$ has the coefficients $a = vB^{-1}$, and $\lvert a \rvert \le r \lVert B^{-1} \rVert$, where $\lVert B^{-1} \rVert$ is the largest factor by which $B^{-1}$ stretches a vector. Only finitely many integer vectors $a$ satisfy this. So two points of $L$ are at least $\lambda_1(L) > 0$ apart, which is what made $\mathbb{Z} + \sqrt 2\, \mathbb{Z}$ fail in @sec:latw-opening.

By definition $\lambda_1 \le \lambda_2 \le \cdots \le \lambda_k$. The search above gives $\lambda_1(L) = \sqrt{10} = 3.1623$ and $\lambda_2(L) = \sqrt{13} = 3.6056$ for the running lattice. Here the two vectors that reach the minima also form a basis. In dimension $5$ and higher this can fail: the lattice $\mathbb{Z}^5 + \mathbb{Z} \cdot \frac12 (1, 1, 1, 1, 1)$ has $\lambda_1 = \cdots = \lambda_5 = 1$, reached by the standard vectors, but they span only $\mathbb{Z}^5$, a sublattice of index $2$.

## Blichfeldt and Minkowski

Two theorems from number theory bound $\lambda_1$ by the determinant. T2 Chapter 5 proves both, and Section 10.10 says more. Here we state them in words and use them.

*Blichfeldt's lemma.* Let $L$ be a lattice of full rank in $\mathbb{R}^n$, and let $S$ be a set in $\mathbb{R}^n$ whose volume is larger than $\det L$. Then $S$ contains two different points $x \ne y$ whose difference $x - y$ lies in $L$.

The reason is the tiling of @sec:latw-opening. Cut $S$ into the pieces $S \cap (v + \mathcal{P})$, $v \in L$, where $\mathcal{P}$ is a cell, and move each piece by $-v$ into $\mathcal{P}$. The moved pieces have the total volume of $S$, more than the volume of $\mathcal{P}$, so two of them overlap. A point in the overlap comes from two points of $S$ that differ by a lattice vector. @fig:latw-blichfeldt shows the cutting.

::: figure fig:latw-blichfeldt {fig=c9-latw-blichfeldt width=0.86}
Blichfeldt's lemma for $\mathbb{Z}^2$. A disc of area $1.54$, more than the area $1$ of a cell, is cut by the grid into pieces (left). Moved into one cell, the pieces overlap (right, darker). A point of the overlap gives two points of the disc whose difference is an integer vector.
:::

*Minkowski's convex body theorem.* Let $L$ be a lattice of full rank in $\mathbb{R}^n$, and let $C$ be a convex set that is symmetric about the origin ($x \in C$ gives $-x \in C$). If the volume of $C$ is larger than $2^n \det L$, then $C$ contains a nonzero point of $L$.

It follows from Blichfeldt's lemma applied to $\frac12 C$, whose volume is larger than $\det L$. Two points $\frac12 x \ne \frac12 y$ of $\frac12 C$ differ by a point of $L$, and $\frac12 x - \frac12 y = \frac12 x + \frac12 (-y)$ lies in $C$ by symmetry and convexity. For a closed and bounded set $C$, volume equal to $2^n \det L$ is enough.

::: corollary cor:latw-shortest (A short vector exists)
Every lattice $L$ of full rank in $\mathbb{R}^n$ has a nonzero vector of length at most $\sqrt n \, (\det L)^{1/n}$. In other words, $\lambda_1(L) \le \sqrt n \, (\det L)^{1/n}$.
:::

The proof applies Minkowski's theorem to a cube, and it is @exr:latw-shortest. In the plane a disc does better than a square. A disc of radius $r$ has area $\pi r^2$. If $\pi r^2 > 4 \det L$, it contains a nonzero lattice point. So $\lambda_1(L) \le r$ for every $r > 2 \sqrt{\det L / \pi}$, and
$$ \lambda_1(L) \le 2 \sqrt{\frac{\det L}{\pi}} \quad\text{for every lattice } L \text{ in } \mathbb{R}^2 . $$ {#eq:latw-disc}

::: example ex:latw-disc (The disc bound for the running lattice)
With $\det L = 11$ the disc bound is $2\sqrt{11/\pi} = \sqrt{44/\pi} = 3.742410$. The true value is $\lambda_1(L) = \sqrt{10} = 3.162278$. The bound of @cor:latw-shortest, from a square, gives $\sqrt 2 \cdot \sqrt{11} = 4.690416$. @fig:latw-minkowski shows the disc of area $44$ and the points $\pm(1, 3)$ inside it.
:::

::: figure fig:latw-minkowski {fig=c9-latw-minkowski width=0.7}
The running lattice and the disc of radius $3.7424$ about the origin, of area $44 = 4 \det L$. Minkowski's theorem puts a nonzero lattice point in it. The points $\pm(1, 3)$ at the distance $3.1623$ (accent) and $\pm(3, -2)$ at the distance $3.6056$ lie inside.
:::

Minkowski's theorem proves that a short vector exists. It does not say how to find one. The proof by Blichfeldt's lemma is a pigeonhole argument over infinitely many pieces, and it gives no algorithm. This gap between existence and search is the room in which lattice cryptography lives.

The bound is sharp up to a constant factor for most lattices, but not for all. The lattice with the basis $(\varepsilon, 0)$, $(0, 1/\varepsilon)$ has determinant $1$ and $\lambda_1 = \varepsilon$, far below the bound $2/\sqrt\pi$. A lattice can be much better than Minkowski's bound, never worse.

## The lattice problems

The input of each problem is a basis $B$ of a lattice $L$ of full rank in $\mathbb{R}^n$, with rational entries. The approximation factor $\gamma \ge 1$ may depend on $n$. For $\gamma = 1$ we drop it from the name.

::: definition def:latw-problems (Lattice problems)
- The **shortest vector problem** $\mathrm{SVP}_\gamma$: find a nonzero $v \in L$ with $\lvert v \rvert \le \gamma \lambda_1(L)$.
- The **closest vector problem** $\mathrm{CVP}_\gamma$: given also a target $t \in \mathbb{R}^n$, find $v \in L$ with $\lvert t - v \rvert \le \gamma \operatorname{dist}(t, L)$, where $\operatorname{dist}(t, L)$ is the least distance from $t$ to a point of $L$.
- The decision problem $\mathrm{GapSVP}_\gamma$: given also a number $d > 0$, with the promise that $\lambda_1(L) \le d$ or $\lambda_1(L) > \gamma d$, decide which one holds.
- The shortest independent vectors problem $\mathrm{SIVP}_\gamma$: find $n$ linearly independent vectors of $L$, each of length at most $\gamma \lambda_n(L)$.
- The **bounded distance decoding problem** $\mathrm{BDD}_d$, for a distance $d < \lambda_1(L)/2$: given a target $t$ with the promise $\operatorname{dist}(t, L) \le d$, find the point $v \in L$ closest to $t$.
:::

In BDD the closest point is unique. If $v \ne v'$ were both within $d$ of $t$, then $\lvert v - v' \rvert \le 2d < \lambda_1(L)$, which is impossible for a nonzero vector of $L$. CVP has no promise. Its target can lie anywhere, even halfway between two points.

The problems are related. An algorithm for $\mathrm{SVP}_\gamma$ decides $\mathrm{GapSVP}_\gamma$: find $v$, and answer that $\lambda_1 \le d$ exactly when $\lvert v \rvert \le \gamma d$. If $\lambda_1(L) \le d$, then $\lvert v \rvert \le \gamma \lambda_1(L) \le \gamma d$. If $\lambda_1(L) > \gamma d$, then $\lvert v \rvert \ge \lambda_1(L) > \gamma d$. So the decision problem is at most as hard as the search problem. In the other direction no such easy step is known for $\gamma > 1$.

What is known about their hardness? Exact CVP is NP-hard, and SVP is NP-hard under randomized reductions, also for small constant factors $\gamma$ [@miccianciogoldwasser2002, Chapters 3 and 4]. The best known algorithms for exact SVP, or for factors $\gamma$ that grow like a power of $n$, take time $2^{cn}$ for a constant $c > 0$, also on a quantum computer [@peikert2016]. In polynomial time the LLL algorithm of the next section reaches $\gamma = 2^{(n-1)/2}$. Cryptography uses the factors in between, polynomial in $n$, for which nobody knows anything better than exponential time. For factors near $\sqrt n$ the problems are probably not NP-hard [@miccianciogoldwasser2002]. So the security of this chapter does not rest on $\mathrm{P} \ne \mathrm{NP}$, but on the failure of decades of attempts to beat the exponential bound.

::: pitfall pit:latw-hard-instances (Hard on every lattice is not hard on a random lattice)
NP-hardness and the bounds above speak about the worst case: no algorithm solves every instance. A cipher needs instances that are hard on average, drawn at random by the key generation. Some random lattices are easy. A random basis of $\mathbb{Z}^n$ looks complicated, but the lattice is $\mathbb{Z}^n$, and its shortest vectors are the standard vectors. Sections 10.4 and 10.8 bridge the gap for two special families of lattices.
:::

::: check chk:latw-minkowski
1. Find $\lambda_1$ and $\lambda_2$ of the lattice with the basis $(2, 0)$, $(1, 3)$.
2. Is the disc bound @eq:latw-disc ever reached? Try the lattice spanned by $(1, 0)$ and $(\frac12, \frac{\sqrt 3}{2})$.
3. Why does $\mathrm{BDD}_d$ ask for $d < \lambda_1(L)/2$?
:::
