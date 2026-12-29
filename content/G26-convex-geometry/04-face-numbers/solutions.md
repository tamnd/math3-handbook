---
title: Solutions
---

## Check yourself

::: answer chk:fltc-opening

1. The pyramid over a square has the $4$ corners of the square and the apex, the $4$ sides of the square and the $4$ edges to the apex, and the square with $4$ triangles. So $f = (5, 8, 5)$, and $5 - 8 + 5 = 2$.
2. A face of dimension $k$ of $[0, 1]^5$ frees $k$ coordinates and fixes each of the other $5 - k$ coordinates at $0$ or at $1$. So $f_k = \binom{5}{k} 2^{5 - k}$, with $f_0 = 32$ and $f_4 = 10$.
3. Each set of $j$ of the $5$ vertices spans a face, so $f_{j-1} = \binom{5}{j}$, and $f = (1, 5, 10, 10, 5, 1)$ from $f_{-1}$ to $f_4$. The sum is $1 - 5 + 10 - 10 + 5 - 1 = 0$.
:::

::: answer chk:fltc-lattice

1. The lattice has $\varnothing$, $4$ vertices, $4$ edges and the square, so $10$ elements. The intervals of length $2$ are $[\varnothing, E]$ for the $4$ edges $E$ and $[\{v\}, P]$ for the $4$ vertices $v$, so there are $8$. Each has $4$ elements.
2. The interval holds $\{0\}$, the two edges $[0, e_1]$ and $[0, e_2]$, and $G$ itself.
3. Here $Q$ has dimension $3 - 1 - 1 = 1$, so it is a segment. Its two vertices match the two squares of the cube that contain $E$.
:::

::: answer chk:fltc-shelling

1. The rows are $\pm x_1 \le 1$ and $\pm x_2 \le 1$, so the vectors $a_i$ are $\pm e_1$ and $\pm e_2$. With $c = (2, 1)$ the numbers are $t(x_+) = 2$, $t(y_+) = 1$, $t(y_-) = -1$ and $t(x_-) = -2$. They are different and not $0$, and the line shelling is $x_+, y_+, y_-, x_-$.
2. No. The edges $x_+$ and $x_-$ do not meet, so the second edge meets the first one in no endpoint.
3. The facet $y_-$ meets $z_+$, $x_+$ and $x_-$ in an edge each, and it does not meet $y_+$. These three edges are the top edge and the two sides of the square $y_-$, a path. In the order top, one side, the other side, bottom, each edge meets the earlier ones in endpoints. So the order is a shelling of the square, and the union is its beginning with $r_5 = 3$.
:::

::: answer chk:fltc-euler

1. By @thm:fltc-euler, $V - E + F = 2$, so $F = 2 - 10 + 15 = 7$.
2. By @lem:fltc-pyramid-prism with $f(Q) = (8, 12, 6)$ and $f_{-1}(Q) = f_3(Q) = 1$, the pyramid has $f = (9, 20, 18, 7)$ and the prism has $f = (16, 32, 24, 8)$. The sums are $9 - 20 + 18 - 7 = 0$ and $16 - 32 + 24 - 8 = 0$, and $1 - (-1)^4 = 0$.
3. The nodes are the square and the $4$ triangles. The square shares an edge with each triangle, and each triangle shares an edge with its two neighbours. The graph is connected, as @cor:fltc-facet-graph says.
:::

::: answer chk:fltc-h-vector

1. With $d = 3$ the equations are $f_3 = h_0$, $f_2 = 3 h_0 + h_1$, $f_1 = 3 h_0 + 2 h_1 + h_2$ and $f_0 = h_0 + h_1 + h_2 + h_3$, where $f_3 = 1$. So $h_0 = 1$, $h_1 = 5 - 3 = 2$, $h_2 = 9 - 3 - 4 = 2$ and $h_3 = 6 - 5 = 1$, and $h = (1, 2, 2, 1)$.
2. The vertex $(1, 1, 1)$. At a vertex $x$ the edge in the direction of $\pm e_k$ goes down if $x_k = 1$, since then it goes to $x - e_k$.
3. By the formula of @sec:fltc-h-vector, $f_0 = \binom{4}{1} h_0 + h_1 = 6$ and $f_3 = h_0 + \dots + h_4 = 9$.
:::

::: answer chk:fltc-steinitz

1. For $(7, 12, 7)$: $7 - 12 + 7 = 2$ and $24 \ge 21$ twice, so yes. For $(5, 7, 4)$: $2E = 14 < 15 = 3V$, so no.
2. Here $V = F = 6$ and $m = 2V - F - 1 = 5$, with $F - V = 0$ stackings. So the proof gives the pyramid over a pentagon, with $f = (6, 10, 6)$.
3. Euler's relation gives $E = 8 + 6 - 2 = 12$. Then $2E = 24 = 4F$, and the sum of the $8$ degrees is $24$ with each degree at least $3$. So each vertex has degree $3$, and the polytope has the regular type $(4, 3)$ of the cube.
:::

::: answer chk:fltc-cyclic

1. For $S = \{1, 2, 4, 5\}$ the numbers outside $S$ are $3, 6, 7$. Between $3$ and $6$ lie $4, 5$, between $3$ and $7$ lie $4, 5$, and between $6$ and $7$ none. All counts are even, so $S$ is a facet. For $S = \{1, 3, 4, 6\}$ the numbers $5$ and $7$ are outside $S$, and only $6$ lies between them. So $S$ is not a facet.
2. For $d = 4$ the number is $n(n - 3)/2 = 10 \cdot 7 / 2 = 35$.
3. By @prop:fltc-neighborly each set of at most $d/2 = 2$ vertices spans a face. The face $[v_2, v_9]$ has dimension $1$, so it is an edge.
:::

::: answer chk:fltc-upper-bound

1. Here $n = 8$ and $d = 4$. By parts 1 and 2, $(k + 1) h_{k+1} + (4 - k) h_k = \sum_F h_k(F) \le 8 h_k$, so $(k + 1) h_{k+1} \le (4 + k) h_k$. With $h_0 = 1$ this gives $h_1 \le 4$ and $2 h_2 \le 5 h_1 \le 20$, so $h_2 \le 10$.
2. By @thm:fltc-upper-bound, $f_1 \le f_1(C(9, 4)) = \binom{9}{2} = 36$, since $C(9, 4)$ is neighborly.
3. $g_0 = 1$, $g_1 = 4 - 1 = 3$ and $g_2 = 10 - 4 = 6$, so $g = (1, 3, 6)$. For $k = 2$, $6 = \binom{4}{2}$ gives $\partial^2(6) = \binom{3}{1} = 3 \le g_1 = 3$. The condition holds, with equality.
:::

::: answer chk:fltc-graphs

1. $f^{O_\ell} = 1 \cdot 1 + 4 \cdot 2 + 4 \cdot 4 + 1 \cdot 8 = 33$. The prism has $f = (10, 15, 7)$ and the face $P$ itself, so it has $10 + 15 + 7 + 1 = 33$ nonempty faces, as @thm:fltc-kalai says.
2. The three neighbours $(1, 0, 0)$, $(0, 1, 0)$ and $(0, 0, 1)$ of $0$. After their removal no link joins $0$ to the four other vertices.
3. A connected graph in which each node has degree $1$ has exactly two nodes and one link. So the sets are the pairs of ends of the $12$ edges.
:::

## Exercises

::: solution exr:fltc-prisms
Let $G$ be an $m$-gon in $\mathbb{R}^2$, so $f(G) = (m, m)$, since a polygon has as many edges as vertices by @thm:fltc-euler. By @lem:fltc-pyramid-prism with $f_{-1}(G) = f_2(G) = 1$, the pyramid has $f = (m + 1, m + m, m + 1) = (m + 1, 2m, m + 1)$, and the prism $G \times [0, 1]$ has $f = (2m, 2m + m, 2 + m) = (2m, 3m, m + 2)$.

For the bipyramid let $G'$ be an $m$-gon with $0 \in \operatorname{int} G'$ and $B = \operatorname{conv}((G' \times \{0\}) \cup \{ \pm e_3 \})$. The polar $G = G'^{\circ}$ is an $m$-gon by @prop:pltp-polar-faces, and $G = \{ y : \langle v, y \rangle \le 1 \}$ for the vertices $v$ of $G'$ by @thm:pltp-polar, part 1. So $G \times [-1, 1]$ has the rows $\langle (v, 0), x \rangle \le 1$ and $\pm x_3 \le 1$, and $0$ is an interior point. By @thm:pltp-polar, part 3, its polar is $B$. The prism $G \times [-1, 1]$ is an affine image of $G \times [0, 1]$, so @prop:pltp-polar-faces gives $f(B) = (m + 2, 3m, 2m)$.

Euler's relation holds in all three cases: $(m + 1) - 2m + (m + 1) = 2$, $2m - 3m + (m + 2) = 2$ and $(m + 2) - 3m + 2m = 2$. Our program finds these vectors for $m = 3, \dots, 7$.
:::

::: solution exr:fltc-cube-euler
Use induction on $d$. For $d = 1$ the segment has $f_0 = 2 = \binom{1}{0} 2^1$. For $d \ge 2$, $[0, 1]^d = [0, 1]^{d-1} \times [0, 1]$, and @lem:fltc-pyramid-prism, part 2, gives $f_0 = 2 \cdot 2^{d-1} = 2^d$ and, for $1 \le k \le d - 1$,
$$ f_k = 2 \binom{d - 1}{k} 2^{d - 1 - k} + \binom{d - 1}{k - 1} 2^{d - k} = 2^{d - k} \Bigl( \binom{d - 1}{k} + \binom{d - 1}{k - 1} \Bigr) = \binom{d}{k} 2^{d - k}, $$
by Pascal's rule (@def:binomial-coefficient). For $k = d - 1$ the first term uses $f_{d-1}([0, 1]^{d-1}) = 1$, which is the formula $\binom{d - 1}{d - 1} 2^0$.

By @thm:binomial-theorem, $\sum_{k=0}^{d} (-1)^k \binom{d}{k} 2^{d - k} = (2 - 1)^d = 1$. The term $k = d$ is $(-1)^d$, so $\sum_{k=0}^{d-1} (-1)^k f_k = 1 - (-1)^d$, as @thm:fltc-euler says. For $d = 3$ this is $8 - 12 + 6 = 2$.
:::

::: solution exr:fltc-cube-h
The rows of the cube are $x_k \le 1$ and $-x_k \le 0$. At a vertex $x$, for each $k$ exactly one of the two rows for $k$ is active, so $x$ lies in exactly $d$ facets and the cube is simple. In @lem:fltc-simple-vertex the active row for $k$ is $\langle e_k, x \rangle \le 1$ if $x_k = 1$, with $w_k = -e_k$, and $\langle -e_k, x \rangle \le 0$ if $x_k = 0$, with $w_k = e_k$. So $\ell(w_k) = -1$ if $x_k = 1$ and $\ell(w_k) = 1$ if $x_k = 0$. Hence $\ell$ is general, and $\delta(x)$ is the number of coordinates of $x$ that are $1$. There are $\binom{d}{i}$ such vertices with $\delta = i$, so $h_i = \binom{d}{i}$. For $d = 3$ this is $(1, 3, 3, 1)$, as in @sec:fltc-h-vector.
:::

::: solution exr:fltc-edges
The answer is $E = 6$ and each $E \ge 8$. The tetrahedron has $6$ edges, and Section 4.6 shows that no polytope of dimension $3$ has $7$ edges. For $E = 2m$ with $m \ge 4$ the pyramid over an $m$-gon has $f = (m + 1, 2m, m + 1)$ (@exr:fltc-prisms). For $E = 2m + 3$ with $m \ge 3$ take $(V, E, F) = (m + 2, 2m + 3, m + 3)$. It has $V - E + F = 2$, $2E = 4m + 6 \ge 3m + 9 = 3F$ since $m \ge 3$, and $2E \ge 3m + 6 = 3V$. So @thm:fltc-three-vectors gives a polytope. Its proof gives a pyramid on a triangle of the pyramid over an $m$-gon. Our program builds these polytopes for $E = 6, 8, 9, \dots, 15$.
:::

::: solution exr:fltc-gale-six
A *run* of $S$ is a largest set of consecutive numbers in $S$. Gale's condition says that each run that lies strictly between two numbers outside $S$ has an even length, since the counts between two numbers outside $S$ are sums of such lengths. Runs that contain $1$ or $6$ can have any length. Let $|S| = 3$.

- If $1, 6 \notin S$, then all runs have even length and the sum $3$ is odd. So no such $S$ is a facet.
- If $1 \in S$ and $6 \notin S$, then the run of $1$ has odd length $1$ or $3$. This gives $\{1, 2, 3\}$, $\{1, 3, 4\}$ and $\{1, 4, 5\}$.
- If $6 \in S$ and $1 \notin S$, then in the same way $\{4, 5, 6\}$, $\{3, 4, 6\}$ and $\{2, 3, 6\}$.
- If $1, 6 \in S$, then the third number must touch $1$ or $6$. This gives $\{1, 2, 6\}$ and $\{1, 5, 6\}$.

So $C(6, 3)$ has the $8$ facets above, in agreement with $f(C(6, 3)) = (6, 12, 8)$. Our program finds the same $8$ sets from the coordinates.
:::

::: solution exr:fltc-compute-gale
A program runs through the $\binom{n}{d}$ sets $S$. For each pair $i < j$ of numbers outside $S$ it counts the elements of $S$ between them, and it keeps $S$ if all counts are even. The function `Gale` below walks once through $1, \dots, n$ and counts the elements of $S$ since the last number outside $S$. It is enough to test next numbers outside $S$, since each count between two numbers outside $S$ is a sum of such counts.

```go file=examples/G26/faces/faces.go region=gale
// Gale reports whether the set S of numbers in 1, ..., n satisfies Gale's
// evenness condition: between any two numbers outside S lies an even
// number of elements of S.
func Gale(n int, S Set) bool {
    in := make([]bool, n+1)
    for _, s := range S {
        in[s] = true
    }
    last, count := 0, 0
    for i := 1; i <= n; i++ {
        switch {
        case in[i]:
            count++
        case last > 0 && count%2 == 1:
            return false
        default:
            last, count = i, 0
        }
    }
    return true
}

// GaleFacets lists the sets of d numbers in 1, ..., n that satisfy Gale's
// condition. By Gale's theorem they are the facets of C(n, d).
func GaleFacets(n, d int) []Set {
    var out []Set
    subsets(n, d, func(S Set) {
        if Gale(n, S) {
            out = append(out, append(Set{}, S...))
        }
    })
    return out
}
```

The sum of the entries of $H$ from @thm:fltc-upper-bound is $f_{d-1}(C(n, d))$, by the formula there with $j = d$. The test `TestGaleCounts` in `examples/G26/faces` uses `UpperBoundF` for the formula and compares the two numbers for $2 \le d \le 8$ and $d + 1 \le n \le 14$, and they agree in all $63$ cases. For example $C(12, 6)$ has $112$ facets and $C(11, 5)$ has $56$. Both counts also agree with the closed forms of @exr:fltc-facet-count.
:::

::: solution exr:fltc-small-facet
Suppose that each facet has at least $6$ edges. Each edge lies in exactly two facets by @prop:pltp-ridge, so $2E \ge 6F$. Each vertex lies in at least $3$ edges, as in Section 4.6, so $2E \ge 3V$. Then $V - E + F \le \frac{2}{3} E - E + \frac{1}{3} E = 0$, which is false by @thm:fltc-euler. The dodecahedron shows that $5$ cannot be replaced by $4$.
:::

::: solution exr:fltc-vertex-figure
Let $P$ be simple of dimension $d$ and $v$ a vertex. A vertex figure $Q$ at $v$ has dimension $d - 1$, and its vertices match the edges of $P$ at $v$ (Section 4.2). There are exactly $d$ such edges by @lem:fltc-simple-vertex, part 3. A polytope is the convex hull of its vertices (@prop:pltp-faces, part 4), so $d$ points span an affine space of dimension $d - 1$. Hence they are affinely independent, and $Q$ is a simplex.

Now let $d = 3$, and let each vertex have degree $3$. A vertex figure $Q$ at $v$ is a polygon with $3$ vertices, so it has $3$ edges by @thm:fltc-euler. Its edges are its facets, and they match the facets of $P$ that contain $v$. So $v$ lies in exactly $3$ facets, and $P$ is simple.
:::

::: solution exr:fltc-lean-h-to-f
By @thm:fltc-h-vector and @thm:binomial-theorem,
$$ \sum_{k=0}^{d} f_k y^k = \sum_{i=0}^{d} h_i \sum_{k} \binom{d - i}{k} y^k = \sum_{i=0}^{d} h_i (1 + y)^{d - i}. $$
Put $y = x - 1$. Then $\sum_k f_k (x - 1)^k = \sum_i h_i x^{d - i}$. Expand $(x - 1)^k$ by @thm:binomial-theorem and compare the coefficients of $x^{d - i}$:
$$ h_i = \sum_{k \ge d - i} (-1)^{k - d + i} \binom{k}{d - i} f_k. $$
For $d = 3$ this is $h_0 = f_3$, $h_1 = f_2 - 3 f_3$, $h_2 = f_1 - 2 f_2 + 3 f_3$ and $h_3 = f_0 - f_1 + f_2 - f_3$. The cube with $f = (8, 12, 6, 1)$ gives $h = (1, 3, 3, 1)$.

In Lean we state the map from $h$ to $f$ for $d = 3$ as four hypotheses, and prove the four formulas. The tactic `subst` puts the hypotheses in, and `ring` checks each identity of polynomials. The code below runs on our test machine with Mathlib.

```lean
import Mathlib.Tactic.Ring

theorem h_of_f (h₀ h₁ h₂ h₃ f₀ f₁ f₂ f₃ : ℤ)
    (e₀ : f₀ = h₀ + h₁ + h₂ + h₃) (e₁ : f₁ = 3 * h₀ + 2 * h₁ + h₂)
    (e₂ : f₂ = 3 * h₀ + h₁) (e₃ : f₃ = h₀) :
    h₀ = f₃ ∧ h₁ = f₂ - 3 * f₃ ∧ h₂ = f₁ - 2 * f₂ + 3 * f₃ ∧
      h₃ = f₀ - f₁ + f₂ - f₃ := by
  subst e₀ e₁ e₂ e₃
  exact ⟨by ring, by ring, by ring, by ring⟩

theorem f_of_h (h₀ h₁ h₂ h₃ f₀ f₁ f₂ f₃ : ℤ)
    (e₀ : h₀ = f₃) (e₁ : h₁ = f₂ - 3 * f₃) (e₂ : h₂ = f₁ - 2 * f₂ + 3 * f₃)
    (e₃ : h₃ = f₀ - f₁ + f₂ - f₃) :
    f₀ = h₀ + h₁ + h₂ + h₃ ∧ f₁ = 3 * h₀ + 2 * h₁ + h₂ ∧
      f₂ = 3 * h₀ + h₁ ∧ f₃ = h₀ := by
  subst e₀ e₁ e₂ e₃
  exact ⟨by ring, by ring, by ring, by ring⟩
```

The two theorems say that the two maps are inverse to each other.
:::

::: solution exr:fltc-simplicial-four
Each facet is a simplex of dimension $3$ with $4$ facets of dimension $2$. These are faces of $P$ by @lem:fltc-faces-of-face, and each face of dimension $2$ of $P$ lies in exactly two facets by @prop:pltp-ridge. Count the pairs of a face of dimension $2$ and a facet that contains it: $4 f_3 = 2 f_2$. Euler's relation for $d = 4$ is $f_0 - f_1 + f_2 - f_3 = 0$. With $f_2 = 2 f_3$ it gives $f_3 = f_1 - f_0$ and $f_2 = 2 (f_1 - f_0)$. For $C(7, 4)$ this is $f_3 = 21 - 7 = 14$ and $f_2 = 28$. Our program checks the rule on $C(6, 4)$, $C(7, 4)$, $C(8, 4)$ and the cross-polytope with $f = (8, 24, 32, 16)$.
:::

::: solution exr:fltc-permutahedron-h
By @prop:pltp-permutahedron, part 2, a vertex $x$ is the ordered partition into the singletons $\{p_1\}, \dots, \{p_n\}$, where $p_k$ is the position of the value $k$ in $x$. The face of $(B_1, \dots, B_r)$ contains $x$ exactly if $B_k = \{ p_j : s_{k-1} < j \le s_k \}$ for each $k$. The facets at $x$ are $(\{p_1, \dots, p_s\}, \{p_{s+1}, \dots, p_n\})$ for $s = 1, \dots, n - 1$. So $x$ lies in exactly $n - 1 = \dim \Pi_n$ facets, and $\Pi_n$ is simple. The edges at $x$ have one block $\{p_k, p_{k+1}\}$, so the edge at $x$ for $k$ goes to the vertex $x'$ that exchanges the values $k$ and $k + 1$.

Map $\operatorname{aff} \Pi_n$ onto $\mathbb{R}^{n-1}$ by an affine bijection $\varphi$, as in Section 4.3. It keeps faces, and $\ell \circ \varphi^{-1}$ is a linear function plus a constant, with the same differences along edges. Take $\ell(x) = \sum_i i x_i$. Then $\ell(x') - \ell(x) = p_k (k + 1) + p_{k+1} k - p_k k - p_{k+1} (k + 1) = p_k - p_{k+1}$. This is not $0$, so $\ell$ is general, and the edge goes down if and only if $p_k < p_{k+1}$. So $\delta(x)$ is the number of ascents of the word $p_1 \dots p_n$. As $x$ runs over all permutations, so does this word, and the reversed word turns ascents into descents. Hence $h_i$ is the number of permutations with $i$ descents.

For $n = 4$ only $1234$ has no descent and only $4321$ has $3$. By @thm:fltc-dehn-sommerville $h_1 = h_2$, and the sum is $24$, so $h = (1, 11, 11, 1)$. Our program finds $h(\Pi_5) = (1, 26, 66, 26, 1)$ by counting, and checks that @thm:fltc-h-vector then gives the f-vector of ordered partitions.
:::

::: solution exr:fltc-octahedron
The cube $[-1, 1]^3$ is $\{ \pm x_k \le 1 \}$ and the hull of the $8$ sign vectors $s \in \{\pm 1\}^3$. By @thm:pltp-polar, parts 1 and 3, its polar is the octahedron $P = \{ x : \langle s, x \rangle \le 1 \text{ for all } s \}$. This is the normal form at $0$, with the facets $F_s = \operatorname{conv}\{ s_1 e_1, s_2 e_2, s_3 e_3 \}$ and $t_s = \langle s, c \rangle$.

For $c = (4, 2, 1)$ the numbers $t_s = 4 s_1 + 2 s_2 + s_3$ are $\pm 1, \pm 3, \pm 5, \pm 7$, all different and not $0$. The order by decreasing $t_s$ is $+++$, $++-$, $+-+$, $+--$, $-++$, $-+-$, $--+$, $---$, and it is a shelling by @thm:fltc-line-shelling. For $c = (1, 2, 4)$ the order is $+++$, $-++$, $+-+$, $--+$, $++-$, $-+-$, $+--$, $---$, a second shelling.

An order that starts with $F_{+++}$ and $F_{---}$ is not a shelling. A point of both would have $\langle s, x \rangle = 1$ and $\langle -s, x \rangle = 1$. So $F_{---} \cap F_{+++} = \varnothing$, but in @def:fltc-shelling the right side is not empty, since $r_2 \ge 1$.
:::

::: solution exr:fltc-eight
Let $V_k$ be the number of vertices of degree $k$ and $F_k$ the number of facets with $k$ edges, for $k \ge 3$. Each edge has two ends and lies in two facets (@prop:pltp-ridge), so $\sum_k k V_k = 2E = \sum_k k F_k$. Then by @thm:fltc-euler
$$ 8 = 4V - 4E + 4F = \sum_k (4 - k) V_k + \sum_k (4 - k) F_k. $$
So $V_3 + F_3 = 8 + \sum_{k \ge 5} (k - 4)(V_k + F_k) \ge 8$. The cube has $8 + 0$, the octahedron $0 + 8$ and the square pyramid $4 + 4$.
:::

::: solution exr:fltc-only-ds
Let $e = \lfloor d/2 \rfloor$ and let $L$ be the set of $h \in \mathbb{R}^{d+1}$ with $h_0 = 1$ and $h_i = h_{d-i}$ for all $i$. By @thm:fltc-dehn-sommerville each h-vector of a simple polytope lies in $L$. A vector in $L$ is given by $h_1, \dots, h_e$, so $L$ is an affine subspace of dimension $e$.

For $n = d + 1, \dots, d + 1 + e$, put $0$ into the interior of $C(n, d)$. Its polar is simple by @prop:pltp-simple-simplicial, with $h_i = \binom{n - d - 1 + i}{i}$ for $i \le e$, by the proof of @thm:fltc-upper-bound. With $m = n - d - 1$ this is $p_i(m) = \binom{m + i}{i}$, a polynomial in $m$ of degree $i$. Suppose $\sum_{i=0}^{e} \lambda_i p_i(m) = 0$ for $m = 0, \dots, e$. A polynomial of degree at most $e$ with $e + 1$ roots is $0$, and the coefficient of $m^e$ gives $\lambda_e = 0$, then $\lambda_{e-1} = 0$, and so on. So the square matrix $(p_i(m))$ is invertible, and its $e + 1$ rows are independent. Their first entries are $1$, so their affine hull has dimension $e$. Hence the h-vectors of simple polytopes affinely span $L$.

Let $\varphi(h) = \langle c, h \rangle - c_0$ vanish at all these h-vectors. Then $\varphi = 0$ on $L$. Write $L = \{ h : M h = b \}$ for the matrix $M$ of the relations $h_0 = 1$ and $h_i - h_{d-i} = 0$. Then $c$ is orthogonal to the kernel of $M$, so $c = M^{\mathsf{T}} \lambda$ for some $\lambda$, and $c_0 = \langle c, h \rangle = \langle \lambda, b \rangle$ for $h \in L$. So $\varphi(h) = \langle \lambda, M h - b \rangle$ is a combination of the relations. Our program checks that the matrix has rank $e + 1$ for $d \le 10$.
:::

::: solution exr:fltc-stacked
A simplex $\Delta$ of dimension $d$ has $f_{j-1} = \binom{d+1}{j}$, since each set of vertices spans a face. By @thm:binomial-theorem,
$$ \sum_{j=0}^{d} \binom{d + 1}{j} (x - 1)^{d - j} = \frac{x^{d+1} - 1}{x - 1} = 1 + x + \dots + x^d, $$
so the formula of @sec:fltc-h-vector gives $h(\Delta) = (1, \dots, 1)$.

Let $P$ be simplicial with $0 \in \operatorname{int} P$, let $T$ be a facet, and let $P'$ come from @lem:fltc-stacking. The facet $T$ is a simplex with $d$ vertices, so its faces with $j - 1$ vertices number $\binom{d}{j-1}$. The new faces are $\{p\}$ and $\operatorname{conv}(H \cup \{p\})$, which has one vertex more than $H$, and $T$ goes away. The new facets $\operatorname{conv}(H \cup \{p\})$ for the facets $H$ of $T$ are simplices, so $P'$ is simplicial. The change of $f_{j-1}$ is $\binom{d}{j-1}$ for $1 \le j \le d$, minus $1$ for $j = d$. So
$$ \sum_{j=1}^{d} \binom{d}{j - 1} (x - 1)^{d - j} - 1 = \frac{x^d - 1}{x - 1} - 1 = x + x^2 + \dots + x^{d-1}. $$
By the formula of @sec:fltc-h-vector, $h_i$ grows by $1$ for $1 \le i \le d - 1$, and $h_0 = h_d = 1$ stay. After $n - d - 1$ steps there are $n$ vertices and $h = (1, n - d, \dots, n - d, 1)$. Our program checks this for $d = 3, 4$ and up to three steps.
:::

::: solution exr:fltc-zero-one
We show more. If the vertices of $P$ lie in $\{0, 1\}^d$ and agree outside a set $J$ of $k$ coordinates, then any two vertices have distance at most $k$. We use induction on $k$. For $k = 0$ there is one vertex. Let $k \ge 1$, and let $u \ne w$ be vertices.

- If $u_i = w_i$ for some $i \in J$, let $F = F(P, e_i)$ if $u_i = 1$ and $F = F(P, -e_i)$ if $u_i = 0$. Since $0 \le x_i \le 1$ on $P = \operatorname{conv} \operatorname{vert} P$, the face $F$ holds the vertices with $x_i = u_i$. Its vertices agree outside $J \setminus \{i\}$, so by induction a path in $G(F)$ of at most $k - 1$ links joins $u$ to $w$. It is a path in $G(P)$ (Section 4.9).
- If $u_i \ne w_i$ for all $i \in J$, then by @lem:fltc-up-edge, part 2, $u$ has a neighbour $u'$. It differs from $u$ in some $i \in J$, so $u'_i = w_i$. By the first case $u'$ and $w$ have distance at most $k - 1$, so $u$ and $w$ have distance at most $k$.

Take $J = \{1, \dots, d\}$. For the cube, the solution of @exr:fltc-cube-h and @lem:fltc-simple-vertex, part 3, show that each edge at $x$ has the direction $\pm e_k$ for some $k$. So the two ends of an edge differ in one coordinate, and along an edge the number of coordinates $0$ changes by $1$. It is $d$ at $0$ and $0$ at $(1, \dots, 1)$, so each path between them has at least $d$ links. Hence the diameter is $d$. Our program checks the bound on $54$ random polytopes of this kind in dimensions $3$ and $4$.
:::

::: solution exr:fltc-facet-count
By the formula of @sec:fltc-h-vector with $j = d$, the number of facets is $h_0 + \dots + h_d$, and $h(C(n, d)) = H$ by the proof of @thm:fltc-upper-bound. Let $m = n - d$. By Pascal's rule (@def:binomial-coefficient) and induction on $r$,
$$ \sum_{i=0}^{r} \binom{m - 1 + i}{i} = \binom{m + r}{r}. $$
For $d = 2e$ the entries $H_i$ with $i < e$ occur twice and $H_e$ once, so the number is
$$ 2 \binom{m + e - 1}{e - 1} + \binom{m + e - 1}{e} = \binom{n - e}{e} + \binom{n - e - 1}{e - 1} = \frac{n}{n - e} \binom{n - e}{e}, $$
since $m + e - 1 = n - e - 1$ and $\binom{n - e - 1}{e - 1} = \frac{e}{n - e} \binom{n - e}{e}$. For $d = 2e + 1$ each $H_i$ with $i \le e$ occurs twice, so the number is $2 \binom{m + e}{e} = 2 \binom{n - e - 1}{e}$. For example $C(7, 4)$ has $\frac{7}{5} \binom{5}{2} = 14$ facets and $C(6, 3)$ has $2 \binom{4}{1} = 8$.
:::

::: solution exr:fltc-centrally-symmetric
This solution is an outline. It takes the inequality $g_i \ge \binom{d}{i} - \binom{d}{i-1}$ from Theorem 17.3.9 of [@billerabjorner2017] and does not prove it. The rest is complete.

For $1 \le i \le \lfloor d/2 \rfloor$ the sum telescopes:
$$ h_i = h_0 + \sum_{j=1}^{i} g_j \ge 1 + \sum_{j=1}^{i} \Bigl( \binom{d}{j} - \binom{d}{j - 1} \Bigr) = \binom{d}{i}. $$
For $i > d/2$, @thm:fltc-dehn-sommerville for the polar gives $h_i = h_{d - i} \ge \binom{d}{d - i} = \binom{d}{i}$. The number of facets is $h_0 + \dots + h_d \ge \sum_i \binom{d}{i} = 2^d$ by @thm:binomial-theorem. The cross-polytope $\operatorname{conv}\{ \pm e_1, \dots, \pm e_d \}$ is centrally symmetric and simplicial with $2^d$ facets (@exr:pltp-cross-facets), so the bound is the best possible. Our program finds $h = \binom{d}{i}$ for it in dimensions $3$ and $4$.
:::
