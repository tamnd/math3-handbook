---
title: Iterated function systems
---

The Cantor set of Chapter 4 consists of two copies of itself, each one third as large. Many other sets are unions of smaller copies of themselves, and the contraction principle builds them all. The points of the space are now sets, so we first need a distance between sets.

## The Hausdorff distance

Let $(X, d)$ be a metric space, and let $\mathcal{K}(X)$ be the set of the nonempty compact subsets of $X$. For $A \subseteq X$ and $\varepsilon \ge 0$, let $A_\varepsilon = \{ x \in X : d(x, A) \le \varepsilon \}$ be the set of the points within $\varepsilon$ of $A$, where $d(x, A)$ is the distance from a point to a set (@def:ms-distance-to-set).

::: definition def:cmap-hausdorff-distance (Hausdorff distance)
The **Hausdorff distance** of $A, B \in \mathcal{K}(X)$ is
$$ d_H(A, B) = \max \Big( \sup_{a \in A} d(a, B), \ \sup_{b \in B} d(b, A) \Big) . $$
:::

::: lean def:cmap-hausdorff-distance
:::

So $d_H(A, B) \le \varepsilon$ exactly when $A \subseteq B_\varepsilon$ and $B \subseteq A_\varepsilon$. Each set must lie close to the other, and one inclusion is not enough. In @fig:cmap-hausdorff-distance the disc lies close to the segment, while one end of the segment is far from the disc.

::: figure fig:cmap-hausdorff-distance {fig=n3-cmap-hausdorff-distance width=0.7}
The unit disc $A$ and the segment $B$ from $(-0.8, 0)$ to $(2.8, 0)$, with the neighbourhoods $A_\varepsilon$ and $B_\varepsilon$ for $\varepsilon = 1.1$. The set $B_\varepsilon$ contains $A$, and $A_\varepsilon$ does not contain the right part of $B$, so $d_H(A, B) > 1.1$. The distance is $1.8$, the length of the dashed segment from the right end of $B$ to its nearest point of $A$.
:::

::: proposition prop:cmap-hausdorff-metric (The Hausdorff distance is a metric)
The Hausdorff distance is a metric on $\mathcal{K}(X)$.
:::

::: proof
Compact sets are bounded (@prop:cpt-closed-bounded), so $d_H(A, B)$ is finite. It is symmetric by its form. If $d_H(A, B) = 0$, then $d(a, B) = 0$ for each $a \in A$. So $a$ lies in the closure of $B$, which is $B$. In the same way $B \subseteq A$, so $A = B$.

For the triangle inequality, let $A, B, C \in \mathcal{K}(X)$ and $a \in A$. By @cor:mcont-nearest-point there is a $b \in B$ with $d(a, b) = d(a, B)$. Then
$$ d(a, C) \le d(a, b) + d(b, C) \le d_H(A, B) + d_H(B, C) . $$
The bound for $d(c, A)$ with $c \in C$ is the same, with the roles of $A$ and $C$ exchanged.
:::

::: lean prop:cmap-hausdorff-metric
:::

::: example ex:cmap-hausdorff-cantor (The stages of the Cantor set)
Let $C_n$ be the stages of the Cantor set $C$ (@def:cpt-cantor-set). Each point of $C_n$ lies in an interval of $C_n$ of length $3^{-n}$, whose end points lie in $C$, so $d(x, C) \le \tfrac12 3^{-n}$. Since $C \subseteq C_n$, this gives $d_H(C_n, C) \le \tfrac12 3^{-n}$, and $C_n \to C$ in $\mathcal{K}(\mathbb{R})$. On the other hand, $d_H(C_n, [0, 1]) = \tfrac16$ for each $n \ge 1$: the point $\tfrac12$ has the distance $\tfrac16$ from $C_n$, and no point of $[0, 1]$ is farther from it.
:::

Hausdorff defined this distance in his book of 1914 [@hausdorff1914]. Its main property is the one we need for the contraction principle.

::: theorem thm:cmap-hausdorff-complete (The compact sets form a complete space)
If $X$ is complete, then $\mathcal{K}(X)$ with the Hausdorff distance is complete.
:::

::: proof
Let $(A_n)$ be a Cauchy sequence in $\mathcal{K}(X)$. A Cauchy sequence with a convergent subsequence converges to the same limit, by the triangle inequality. So we may pass to a subsequence and assume $d_H(A_k, A_{k+1}) < 2^{-k}$ for each $k$. Then $d_H(A_k, A_j) < 2^{1-k}$ for $j > k$. Let
$$ A = \{ x \in X : d(x, A_k) \to 0 \text{ as } k \to \infty \} . $$

*Step 1: each point of $A_k$ is close to $A$.* Let $x_k \in A_k$. Since $d(x_k, A_{k+1}) < 2^{-k}$, there is an $x_{k+1} \in A_{k+1}$ with $d(x_k, x_{k+1}) < 2^{-k}$. Go on in the same way. By @prop:cmpl-geometric-steps the sequence $(x_j)_{j \ge k}$ is a Cauchy sequence, and it has a limit $x$ with $d(x_k, x) \le 2^{1-k}$. Since $d(x, A_j) \le d(x, x_j) \to 0$, the point $x$ lies in $A$. So $A$ is not empty, and $d(y, A) \le 2^{1-k}$ for each $y \in A_k$.

*Step 2: each point of $A$ is close to $A_k$.* Let $x \in A$ and $j > k$. For a point $z \in A_j$ nearest to $x$, $d(z, A_k) \le d_H(A_j, A_k) < 2^{1-k}$, so $d(x, A_k) \le d(x, A_j) + 2^{1-k}$. Let $j \to \infty$: $d(x, A_k) \le 2^{1-k}$. With Step 1, $d_H(A_k, A) \le 2^{1-k}$ once we know that $A$ is compact.

*Step 3: $A$ is compact.* The function $x \mapsto d(x, A_k)$ is a Lipschitz function with the constant $1$ (@prop:ms-distance-to-set-lipschitz). Let $y_m \in A$ with $y_m \to y$. Then $d(y, A_k) \le d(y, y_m) + d(y_m, A_k) \le d(y, y_m) + 2^{1-k}$ by Step 2, so $d(y, A_k) \to 0$, and $y \in A$. So $A$ is closed, and complete by @thm:cmpl-closed-subspace. Given $\varepsilon > 0$, take $k$ with $2^{1-k} < \varepsilon$, and a finite $\varepsilon$-net $N$ of the compact set $A_k$. Each point of $A$ lies within $2^{1-k}$ of $A_k$ by Step 2, so within $2\varepsilon$ of $N$. So $A$ is totally bounded, and compact by @cor:cpt-closed-totally-bounded. By Steps 1 and 2, $d_H(A_k, A) \le 2^{1-k} \to 0$.
:::

::: lean thm:cmap-hausdorff-complete
:::

## Iterated function systems

::: definition def:cmap-ifs (Iterated function system)
Let $X$ be a complete metric space. An **iterated function system** on $X$ is a finite list $f_1, \dots, f_m$ of contractions of $X$. Its Hutchinson operator sends a set $A \subseteq X$ to
$$ H(A) = f_1(A) \cup f_2(A) \cup \cdots \cup f_m(A) . $$
:::

::: lean def:cmap-ifs
:::

::: theorem thm:cmap-hutchinson (Hutchinson's theorem)
Let $f_1, \dots, f_m$ be an iterated function system on a complete metric space $X$, with the contraction constants $L_1, \dots, L_m$, and let $L = \max_i L_i$. Then $H$ maps $\mathcal{K}(X)$ into itself, and
$$ d_H(H(A), H(B)) \le L \, d_H(A, B) \qquad (A, B \in \mathcal{K}(X)) . $$
So there is exactly one nonempty compact set $F$ with $H(F) = F$, and $H^n(B) \to F$ in the Hausdorff distance for each $B \in \mathcal{K}(X)$.
:::

::: proof
Each $f_i(A)$ is compact by @thm:mcont-compact-image, and a finite union of compact sets is compact. So $H(A) \in \mathcal{K}(X)$. Let $d_H(A, B) = r$, and let $y \in H(A)$, say $y = f_i(a)$ with $a \in A$. There is a $b \in B$ with $d(a, b) \le r$, and then $d(y, f_i(b)) \le L_i r \le Lr$ with $f_i(b) \in H(B)$. So $d(y, H(B)) \le Lr$. The same holds with $A$ and $B$ exchanged, and this proves the bound. The rest follows from @thm:cmap-banach and @thm:cmap-hausdorff-complete.
:::

::: definition def:cmap-attractor (Attractor)
The set $F$ of @thm:cmap-hutchinson is the **attractor** of the iterated function system.
:::

The attractor of the two maps $x/3$ and $x/3 + \tfrac23$ on $\mathbb{R}$ is the Cantor set (@exr:cmap-cantor-ifs). The three maps $f_i(x) = \tfrac12 (x + v_i)$ of the plane, for the corners $v_1, v_2, v_3$ of a triangle, have the Sierpiński triangle as their attractor. The theorem lets us start the iteration from any nonempty compact set. @fig:cmap-sierpinski starts from a square, which is not even inside the triangle.

::: figure fig:cmap-sierpinski {fig=n3-cmap-sierpinski width=1}
The sets $B$, $H(B)$, $H^2(B)$, $H^3(B)$ and $H^5(B)$ for the three maps $x \mapsto \tfrac12 (x + v_i)$ with the corners $v_i$ of a triangle, from the square $B$. Each step replaces each copy by three copies of half the size. The sets converge in the Hausdorff distance to the Sierpiński triangle, whatever the start.
:::

Affine maps $x \mapsto Ax + b$ of the plane give many shapes. The constant of such a map is the norm $\lVert A \rVert$ of the matrix for the Euclidean norm. Four affine maps, with the constants $0.16$, $0.85$, $0.34$ and $0.38$, give the fern of Barnsley in @fig:cmap-fern [@barnsley1993]. The largest map sends the whole fern onto the fern without its lowest pair of leaves. The two maps of size about $0.35$ send the fern onto these two leaves, and the last one flattens it onto the stem.

::: figure fig:cmap-fern {fig=n3-cmap-fern width=0.45}
The attractor of Barnsley's four affine maps, drawn by the chaos game with $50\,000$ points, each of which marks a small square. The whole fern, each leaf and each small leaf of a leaf are copies of one another.
:::

## Drawing an attractor

Two algorithms draw an attractor. The first follows one point, and applies a map chosen at random at each step.

::: algorithm alg:cmap-chaos-game (The chaos game)
1. given contractions $f_1, \dots, f_m$ with probabilities $p_1, \dots, p_m > 0$, a point $x_0$, and numbers $N$ and $s$
2. for $k = 1, \dots, N + s$
3. | choose an index $i$ at random, with the probability $p_i$
4. | set $x_k = f_i(x_{k-1})$
5. return $x_{s+1}, \dots, x_{s+N}$
:::

```go file=examples/N3/ifs/ifs.go region=chaos
i := s.pick(rng)
x = s.Maps[i].Apply(x)
if k > skip {
    out = append(out, x)
}
```

Each point approaches the attractor $F$. Since $f_i(F) \subseteq F$,
$$ d(f_i(x), F) \le d \big( f_i(x), f_i(F) \big) \le L \, d(x, F) , $$
because the point of $F$ nearest to $x$ has its image in $f_i(F)$. So $d(x_k, F) \le L^k d(x_0, F)$, and after the first $s$ steps the points lie within a pixel of $F$. That they fill $F$ is a theorem of probability: with probability $1$ the points come close to each point of $F$. @fig:cmap-chaos-game shows the first thousand points for the Sierpiński triangle. Barnsley and Demko introduced this random iteration [@barnsleydemko1985].

::: figure fig:cmap-chaos-game {fig=n3-cmap-chaos-game width=0.55}
The first $1000$ points of the chaos game for the Sierpiński triangle, from a start outside the triangle. The first few points, joined by a dashed line, approach the triangle and halve their distance to it at each step. The later points spread over the whole triangle.
:::

The second algorithm iterates the Hutchinson operator on a set of pixels.

::: algorithm alg:cmap-set-iteration (Iteration of sets)
1. given contractions $f_1, \dots, f_m$, a window divided into pixels, and a set $S_0$ of pixels
2. for $n = 0, 1, 2, \dots$
3. | let $S_{n+1}$ be the set of the pixels that contain a point $f_i(c)$, for an index $i$ and the centre $c$ of a pixel of $S_n$
4. | stop and return $S_{n+1}$ if $S_{n+1} = S_n$
:::

```go file=examples/N3/ifs/ifs.go region=sets
for j := 0; j < g.NY; j++ {
    for i := 0; i < g.NX; i++ {
        if !g.On[j*g.NX+i] {
            continue
        }
        c := g.Centre(i, j)
        for _, f := range s.Maps {
            next.Mark(f.Apply(c))
        }
    }
}
```

Let $\delta$ be half the diagonal of a pixel, and identify a set of pixels with the set of their centres. Step 3 computes $H(S_n)$ and moves each point by at most $\delta$, so $d_H(S_{n+1}, H(S_n)) \le \delta$. By the triangle inequality and @thm:cmap-hutchinson,
$$ d_H(S_{n+1}, F) \le \delta + L \, d_H(S_n, F) , \qquad \text{so} \qquad d_H(S_n, F) \le L^n d_H(S_0, F) + \frac{\delta}{1 - L} . $$
The iteration of sets is a contraction computed with an error of $\delta$ at each step, and the errors add up to at most $\delta/(1 - L)$. The tests use the Sierpiński triangle with the corners $(0, 0)$, $(1, 0)$ and $(0, 1)$ on a grid of $2^k \times 2^k$ pixels. They check that the iteration stops at the $3^k$ pixels $(i, j)$ with no common binary digit $1$ in $i$ and $j$. For $k = 8$ it stops after $9$ steps.

::: check chk:cmap-fractals
1. Find $d_H(\{ 0 \}, [0, 1])$ and $d_H([0, 1], [0, 2])$ in $\mathbb{R}$.
2. Find the attractor of the system $f_1(x) = x/2$, $f_2(x) = x/2 + \tfrac12$ on $\mathbb{R}$.
3. Find the fixed points of the three maps of the Sierpiński triangle, and show that they lie in the attractor.
:::
