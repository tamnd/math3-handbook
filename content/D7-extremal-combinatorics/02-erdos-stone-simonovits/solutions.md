---
title: Solutions
---

## Check yourself

::: answer chk:esst-opening
1. It has $3t$ vertices, $3t^2$ edges and $t^3$ triangles.
2. No. An octahedron uses 6 of the 7 vertices. Remove any vertex. At least two edges of the 4-cycle stay missing, and they share a vertex. So the other 6 vertices do not contain an octahedron by @ex:esst-six.
3. Step 1. With one edge above $\lfloor n^2/4 \rfloor$ there can be as few as $\lfloor n/2 \rfloor$ triangles, for example if we add one edge to $T_2(n)$. This is not a positive part of the $\binom{n}{3}$ triples.
:::

::: answer chk:esst-density
1. By @eq:esst-average, $\operatorname{ex}(8, \mathcal{H}) \le 8 \cdot 20/5 = 32$. By @prop:esst-density-exists, $\pi(\mathcal{H}) \le 20/35 = 4/7$.
2. An $m$-set with $m < v$ contains no copy of $\mathcal{H}$. Then $\operatorname{ex}(m, \mathcal{H}) = \binom{m}{k}$, and there are no rich sets that give a copy.
3. A copy is given by the images of the $v(H)$ vertices, so there are at most $n^{v(H)}$ copies. This holds for every graph on $n$ vertices, with $c = 1$. So supersaturation gives the largest possible order.
:::

::: answer chk:esst-partite
1. It has $4^3 = 64$ edges. The density is $64/\binom{12}{3} = 64/220 = 16/55 \approx 0.291$.
2. If $S$ is in a pair with $T$, then $S \cup \{x\}$ is an edge with $k$ vertices for each $x \in T$. So $x \notin S$.
3. The hypergraph $K^{(k)}(1)$ is one edge, with $k$ classes of one vertex.
:::

::: answer chk:esst-blowup
1. It has $4 \cdot 3 = 12$ vertices and $2 \cdot 3^3 = 54$ edges.
2. In the last step. The class $W_i$ takes the part of the vertex $i$ of $\mathcal{H}$, so each color must belong to exactly one class. Without this, one vertex of $\mathcal{H}$ could have no class at all.
3. The diagonal and two edges of the face form a triangle, so $\chi(H) \ge 3$. The cube is bipartite. Give one end of the diagonal a third color. So $\chi(H) = 3$ and $\pi(H) = \frac{1}{2}$.
:::

::: answer chk:esst-logarithm
1. In the step of the new class. The vertex $u_i$ is adjacent to each vertex of each $R_j$ with $j \in I$. So it is adjacent to all vertices of the copy of $K_{s-1}(a)$, and we do not need cliques with vertices from different $R_j$.
2. The number of sets of indices can be about $2^{2 \log n} = n^{2 \log 2} > n$. Then there are more sets than vertices in $L$, and perhaps no set $I$ occurs more than one time.
3. For $\varepsilon \ge \frac{1}{r}$ the condition asks for at least $\frac{n^2}{2}$ edges, which is more than $\binom{n}{2}$. No graph has so many edges.
:::

::: answer chk:esst-second-term
1. The edge between the two middle vertices. The ends of the first path, the ends of the second path and the two middle vertices are then the three pairs that are not adjacent.
2. It gives $36 + 7 + 3 = 46$.
3. The theorem says that $\frac{n^2}{4} + \varepsilon n^2$ edges are enough for large $n$. Since $n^{3/2} = n^{-1/2} \cdot n^2$, the extra term is below $\varepsilon n^2$ for large $n$.
:::

::: answer chk:esst-tetrahedron
1. The class after $V_2$ is $V_0$. So the triples with two vertices in $V_2$ and one in $V_0$ are edges, that is, $xyz$ and $xyw$. The triples $xzw$ and $yzw$ are not edges.
2. When each set $A \cup \{v\}$, with an edge $A$ and a vertex $v \notin A$, contains exactly one triple that is not an edge. So each set of 4 vertices with an edge has exactly 3 edges.
3. For $(3, 3, 1)$ it is $9 + 3 \cdot 3 + 3 \cdot 1 + 0 = 21$. For $(3, 2, 2)$ it is $12 + 3 \cdot 2 + 1 \cdot 2 + 1 \cdot 3 = 23$.
:::

::: answer chk:esst-jumps
1. It is the open interval from 0 to $\frac{5!}{5^5} = \frac{120}{3125} = 0.0384$.
2. No for $0.09$: by @prop:esst-jump-zero the number 0 is a jump for $k = 4$ with $c = \frac{3}{32} = 0.09375$, and @prop:esst-jump-gap excludes all Turán densities between 0 and $c$. The number $0.1$ is above $\frac{3}{32}$, and the results of this section do not decide the question.
3. Then the definition holds for every $\alpha$. By @eq:esst-mean some set of $m$ vertices has density at least $\alpha + \varepsilon > \alpha$. The number of edges is whole, so the density is one of finitely many numbers above $\alpha$. The smallest of them gives a $c$ for this $m$.
:::

::: answer chk:esst-computing
1. The chain is $2$, $\lfloor \frac{4 \cdot 2}{2} \rfloor = 4$, $\lfloor \frac{5 \cdot 4}{3} \rfloor = 6$, $\lfloor \frac{6 \cdot 6}{4} \rfloor = 9$, $\lfloor \frac{7 \cdot 9}{5} \rfloor = 12$. These are the numbers $\lfloor n^2/4 \rfloor$, so the chain proves Mantel's theorem for these $n$.
2. A copy of $\mathcal{H}$ in the hypergraph would be a copy in the complete hypergraph in which no edge is missing.
3. A copy is known from its three opposite pairs, so there are $5 \cdot 3 \cdot 1 = 15$ copies. By @ex:esst-six the smallest set of missing edges has $\tau = 15 - 13 = 2$ edges.
:::

## Exercises

::: solution exr:esst-three-densities
The Petersen graph has chromatic number 3: it contains a 5-cycle, and the outer 5-cycle and the inner one have a common proper coloring with 3 colors. For example, color the outer vertices $1, 2, 1, 2, 3$ in order, and the inner vertices at the same places $2, 1, 3, 3, 2$. The inner vertex at place $i$ is adjacent to the places $i + 2$ and $i - 2$, and the five inner edges join the colors $2,3$ and $1,3$ and $3,2$ and $3,2$ and $2,1$. So its Turán density is $\frac{1}{2}$. The cube is bipartite, so its Turán density is 0. The graph $K_7$ has Turán density $1 - \frac{1}{6} = \frac{5}{6}$.

For each $\varepsilon > 0$ and all large $n$, a graph with $n$ vertices and density at least $\frac{1}{2} + \varepsilon$, $\varepsilon$ or $\frac{5}{6} + \varepsilon$ contains the Petersen graph, the cube or $K_7$.
:::

::: solution exr:esst-five
1. A triple lies in exactly 2 of the five sets of 4 vertices. Each of the five sets needs a missing triple. With at most 2 missing triples we reach at most 4 sets, so at least 3 triples are missing.
2. Replace a triple by the pair of the two other vertices, and a set of 4 vertices by the one vertex outside. The triple lies in the 4-set exactly when the vertex outside the 4-set is in the pair. So we look for 3 pairs that cover all 5 vertices. Three edges on 5 vertices without an isolated vertex form a path with 3 vertices and a separate edge. Indeed, a graph with 5 vertices and 3 edges has at least 2 components, and sizes 2 and 3 are the only way without an isolated vertex. There is one such set up to a new naming, and $\binom{5}{2} \cdot 3 = 30$ in all.
:::

::: solution exr:esst-turan-ten
The number is $4 \cdot 3 \cdot 3 + \binom{4}{2} \cdot 3 + \binom{3}{2} \cdot 3 + \binom{3}{2} \cdot 4 = 36 + 18 + 9 + 12 = 75$. The density is $75/120 = 0.625$. The quotient $\operatorname{ex}(n, K_4^{(3)})/\binom{n}{3}$ falls to its limit from above (@pit:esst-below-limit). So the values for finite $n$ are at least $\pi(K_4^{(3)}) \ge \frac{5}{9}$, and the conjecture is about the limit.
:::

::: solution exr:esst-partite-density
The density is $a^3/\binom{3a}{3}$. It is $1$, $\frac{8}{20} = 0.4$, $\frac{27}{84} \approx 0.321$ and $\frac{1000}{4060} \approx 0.246$. Since $\binom{3a}{3} = \frac{27}{6} a^3 + O(a^2)$, the limit is $\frac{6}{27} = \frac{2}{9}$.

The Turán density of $K^{(3)}(a)$ is 0 by @cor:esst-partite-zero. The two numbers answer different questions. The first is the density of the hypergraph itself. The second is the density that a large host needs before it must contain a copy of this fixed hypergraph.
:::

::: solution exr:esst-c4-quotient
1. The quotients are $\frac{4}{6} \approx 0.667$, $\frac{6}{10} = 0.6$, $\frac{7}{15} \approx 0.467$, $\frac{9}{21} \approx 0.429$ and $\frac{11}{28} \approx 0.393$. They fall.
2. The bound is $\lfloor \frac{(n+1) \operatorname{ex}(n, C_4)}{n - 1} \rfloor$. From $n = 4$: $\lfloor 20/3 \rfloor = 6$, which is met. From $n = 5$: $\lfloor 36/4 \rfloor = 9$, and the truth is 7. From $n = 6$: $\lfloor 49/5 \rfloor = 9$, which is met. From $n = 7$: $\lfloor 72/6 \rfloor = 12$, and the truth is 11.
3. $\operatorname{ex}(9, C_4) \le \lfloor 99/7 \rfloor = 14$, and $\pi(C_4) \le \frac{11}{28}$. The true Turán density is 0, since $C_4$ is bipartite. Averages from one small case do not show this.
:::

::: solution exr:esst-bipartite
1. Let $H$ have the sides $X$ and $Y$, and let $t = \max(\lvert X \rvert, \lvert Y \rvert, 1)$. Then $H$ is contained in $K_{t,t}$. By @thm:tur-kst a graph without $K_{t,t}$ has at most $\frac{1}{2} (t-1)^{1/t} n^{2 - 1/t} + \frac{1}{2}(t-1) n$ edges. Divided by $n^2$ this tends to 0. So it is less than $\delta$ for all $n \ge n_0$, and a graph with $\delta n^2$ edges contains $K_{t,t}$ and $H$.
2. The 6-cycle is contained in $K_{3,3}$. For $t = 3$ the bound divided by $n^2$ is $\frac{1}{2} \cdot 2^{1/3} n^{-1/3} + \frac{1}{n}$. This falls with $n$. For $n = 300$ we have $n^{1/3} > 6.69$, since $6.69^3 < 299.5$, so it is less than $0.63/6.69 + 0.0034 < 0.0976 < \frac{1}{10}$.
:::

::: solution exr:esst-delta-triangle
1. We need $\lfloor m^2/4 \rfloor \le 0.55 \binom{m}{2}$. For $m = 3, \dots, 10$ the left sides are $2, 4, 6, 9, 12, 16, 20, 25$ and the right sides $1.65, 3.3, 5.5, 8.25, 11.55, 15.4, 19.8, 24.75$. So the condition fails. For $m = 11$ it is $30 \le 30.25$. So $m = 11$.
2. At least $\frac{\varepsilon}{2} = \frac{1}{20}$ of the 11-sets are rich, and each has a triangle. A triangle lies in $\binom{n-3}{8}$ of the 11-sets. So the number of triangles is at least $\frac{1}{20} \binom{n}{11}/\binom{n-3}{8} = \frac{1}{20} \binom{n}{3}/\binom{11}{3} = \binom{n}{3}/3300$.
3. The number of edges is $e \ge \frac{3}{10} n(n-1)$. The bound $\frac{e(4e - n^2)}{3n}$ grows with $e$ for $e \ge n^2/4$, and this holds here for $n \ge 6$. So there are at least
$$ \frac{\frac{3}{10} n (n-1) \cdot \left( \frac{6}{5} n(n-1) - n^2 \right)}{3n} = \frac{n(n-1)(n-6)}{50} = \frac{3}{25} \cdot \frac{n-6}{n-2} \binom{n}{3} $$
triangles. For large $n$ this is about 396 times the bound of part 2.
:::

::: solution exr:esst-finite-family
1. A graph that contains no member of $\mathcal{F}$ is $H$-free for each $H \in \mathcal{F}$. So $\pi(\mathcal{F}) \le \pi(H)$ for each $H$. For the other inequality let $r + 1 \ge 2$ be the least chromatic number in $\mathcal{F}$. The Turán graph $T_r(n)$ contains no member of $\mathcal{F}$. So $\pi(\mathcal{F}) \ge 1 - \frac{1}{r}$, and this is the least $\pi(H)$ by @eq:esst-chromatic.
2. Yes. The chromatic numbers are positive integers, so there is a least one also in an infinite family, and the proof is the same.
3. The inequality $\pi(\mathcal{F}) \le \min \pi(H)$ holds for every $k$. The second part uses that one sequence of graphs, the $T_r(n)$, is free of all members and has the largest density at the same time. For $k \ge 3$ the good hosts for the single members can be different hypergraphs.
:::

::: solution exr:esst-unequal-parts
Let $\beta < 1$, and choose $\eta$ with $0 < \eta < 1 - \beta$ and $\eta \le \frac{1}{3}$. By @thm:esst-supersaturation the graph has at least $\alpha n^{r+1}$ cliques with $r + 1$ vertices, where $0 < \alpha \le 1$ depends on $r$ and $\varepsilon$. Let $\mathcal{M}$ be the set of these cliques, and follow the induction step in the proof of @lem:esst-covered with $s = r + 1$ and with $c' \le \eta$.

The proof gives disjoint cliques $R_j$ with $r$ vertices for $j \in I$, with $\lvert I \rvert = a \ge \frac{\alpha}{4} c' \log n$, which form a copy of $K_r(a)$. It also gives a set $W$ of vertices such that $R_j \cup \{v\}$ is a clique for each $v \in W$ and $j \in I$. So each $v \in W$ is outside the $R_j$ and is adjacent to all their vertices. There are at most $2^m \le 2 n^{c' \log 2} \le 2 n^{\eta}$ sets of indices, so
$$ \lvert W \rvert \ge \frac{\alpha n/4}{2 n^{\eta}} = \frac{\alpha}{8} n^{1 - \eta} \ge n^{\beta} $$
for large $n$. The $r$ classes of $K_r(a)$ and the set $W$ are the parts. For $\beta = \frac{1}{2}$ we can take $\eta = \frac{1}{3}$, as in @eq:esst-last-part. We did not say that $W$ has no edges inside, and we do not need it.
:::

::: solution exr:esst-inside-edges
1. Let $G$ contain an octahedron with the vertex set $X$. If $\lvert X \cap A \rvert \ge 4$, then $G_A$ contains $C_4$, as in the proof of @thm:esst-octahedron. The same holds for $B$. In the last case $\lvert X \cap A \rvert = \lvert X \cap B \rvert = 3$. Among three vertices of the octahedron at most one pair is not adjacent. So each of the two sets contains a path with 3 vertices. Now let $G_A$ contain a 4-cycle $x y x' z$, and let $b, b' \in B$. The pairs $\{x, x'\}$, $\{y, z\}$ and $\{b, b'\}$ are the opposite pairs of an octahedron. If both graphs contain a path with 3 vertices, use @pit:esst-both-parts.
2. The parts have at least 4 vertices. By part 1 the 4 edges are a 4-cycle inside one part, or a path with 3 vertices in each part.
:::

::: solution exr:esst-decaen-five
1. Let $Q$ be a copy and $v \notin Q$. The five vertices $Q \cup \{v\}$ do not form a $K_5^{(3)}$, so some triple $\{v, x, y\}$ with $x, y \in Q$ is not an edge. Two of the sets of 4 vertices in $Q \cup \{v\}$ contain this triple. They are not copies, and each meets $Q$ in 3 vertices. Different $v$ give different sets $Q'$. So there are at least $2 (n - 4) q$ pairs. For an edge $T$ let $c(T)$ be the number of copies of $K_4^{(3)}$ that contain $T$. Then $\sum_T c(T) = 4q$. The common triple $T = Q \cap Q'$ of a pair is an edge, and $n - 3$ sets of 4 vertices contain it. So the number of pairs is
$$ \sum_T c(T) (n - 3 - c(T)) \le 4 (n - 3) q - \frac{16 q^2}{e} . $$
If $q > 0$, we divide by $q$ and get $\frac{16 q}{e} \le 4(n - 3) - 2(n - 4) = 2(n - 2)$.
2. Look at the pairs of an edge $A$ and a vertex $v \notin A$. There are $(n - 3) e$ of them. In $4q$ of them $A \cup \{v\}$ is a copy of $K_4^{(3)}$. Each other pair gives a triple $B$ that is not an edge, as in the proof of @thm:esst-decaen.
3. With the upper bound for $\lvert P \rvert$ in that proof,
$$ (n - 3) e - \frac{n - 2}{2} e \le (n - 3) e - 4q \le 3(n-2) e - \frac{9 e^2}{\binom{n}{2}} . $$
So $9e \le \left( 3(n - 2) - (n - 3) + \frac{n-2}{2} \right) \binom{n}{2} = \frac{5n - 8}{2} \binom{n}{2}$. Since $\binom{n}{2} = \frac{3}{n-2} \binom{n}{3}$, we get $e \le \frac{5n - 8}{6(n - 2)} \binom{n}{3}$, and $1 - \frac{n-4}{6(n-2)} = \frac{5n - 8}{6(n-2)}$. The factor tends to $\frac{5}{6}$.
:::

::: solution exr:esst-linear
1. Each edge contains 3 pairs, and no pair is counted two times. So $3 e(\mathcal{G}) \le \binom{n}{2}$. In the Fano plane each two points lie on exactly one line, so equality holds: $7 = \frac{7 \cdot 6}{6}$.
2. By @cor:esst-jump it is enough to show that the Fano plane is not 3-partite. Suppose that $V_1$ is one of three classes such that each line has one point in each class. Each point is on 3 lines, and each line has exactly one point in $V_1$. So the number of lines is $3 \lvert V_1 \rvert$. But 7 is not a multiple of 3. So the Turán density is at least $\frac{2}{9}$. A small number of edges in $\mathcal{H}$ does not make $\pi(\mathcal{H})$ small. What counts is how $\mathcal{H}$ can be split.
:::

::: solution exr:esst-search-six
The program looks for the smallest set of triples that meets all 15 sets of 4 vertices. Sets of 4 or 5 triples never work, and 6 triples work, so $\operatorname{ex}(6, K_4^{(3)}) = 20 - 6 = 14$. Among the $\binom{20}{6} = 38\,760$ sets of 6 triples exactly 30 work. One of them is
$$ 012, \; 123, \; 034, \; 035, \; 145, \; 245 . $$
We apply all 720 permutations of the vertices to it and find all 30 sets, so there is one solution up to a new naming. It is the set of missing triples of Turán's construction with the classes $\{0, 3\}$, $\{1, 2\}$, $\{4, 5\}$. The number fits: the construction with three classes of size 2 has $3 \cdot 2^3 = 24$ symmetries, and $720/24 = 30$.
:::

::: solution exr:esst-lean-density
For part 1, a proper coloring with 3 colors puts $H$ into the complete 3-partite graph with $\lvert V(H) \rvert$ vertices in each part. The theorem in Mathlib with $r = 2$ gives this graph. For part 2, the Turán graph `turanGraph n 2` has a proper coloring with 2 colors, so it does not contain $H$. So $\operatorname{ex}(n, H) \ge \lfloor n^2/4 \rfloor$, which is at least $\frac{1}{2} \binom{n}{2}$ for $n \ge 3$, and the limit is at least $\frac{1}{2}$.

```lean
import Mathlib.Combinatorics.SimpleGraph.Coloring.Constructions
import Mathlib.Combinatorics.SimpleGraph.Extremal.ErdosStoneSimonovits
import Mathlib.Combinatorics.SimpleGraph.Extremal.Turan
import Mathlib.Combinatorics.SimpleGraph.Extremal.TuranDensity

open Filter Finset SimpleGraph

variable {W : Type*} [Fintype W] {H : SimpleGraph W}

/-- A large smallest degree gives a copy of a graph with a proper 3-coloring. -/
example (hH : H.Colorable 3) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ n in atTop, ∀ {G : SimpleGraph (Fin n)} [DecidableRel G.Adj],
      G.minDegree ≥ (1 / 2 + ε) * n → H ⊑ G := by
  obtain ⟨C⟩ := hH
  have hC : H ⊑ completeEquipartiteGraph 3 (Fintype.card W) :=
    isContained_completeEquipartiteGraph_of_colorable C _ fun _ ↦ Fintype.card_subtype_le _
  filter_upwards [eventually_completeEquipartiteGraph_isContained_of_minDegree hε 2
    (Fintype.card W)] with n hn G _ hG
  refine hC.trans (hn ?_)
  norm_num at hG ⊢
  linarith

/-- Without a proper 2-coloring the density is at least 1/2. -/
example (hH : ¬ H.Colorable 2) : 1 / 2 ≤ turanDensity H := by
  refine ge_of_tendsto (tendsto_turanDensity H) ?_
  filter_upwards [eventually_ge_atTop 3] with n hn
  have hfree : H.Free (turanGraph n 2) := fun h ↦
    hH ((Colorable.turanGraph n 2).of_hom h.some.toHom)
  have hle : turanNumber n 2 ≤ extremalNumber n H := by
    simpa using card_edgeFinset_le_extremalNumber hfree
  rw [turanNumber_two] at hle
  have h4 : n ^ 2 ≤ 4 * extremalNumber n H + 3 := by lia
  have h4' : (n : ℝ) ^ 2 ≤ 4 * extremalNumber n H + 3 := by exact_mod_cast h4
  have hn' : (3 : ℝ) ≤ n := by exact_mod_cast hn
  rw [Nat.cast_choose_two, le_div_iff₀ (by nlinarith)]
  linarith
```

The code was checked with Lean 4.36.0 and Mathlib.

For part 3 let $0 < \varepsilon \le \frac{1}{2}$ and $\gamma = \frac{1}{2} + \frac{\varepsilon}{4}$. As long as the graph on $j$ vertices that is left has a vertex of degree less than $\gamma j$, remove it. Let $n'$ be the number of vertices when this stops, with $n' = 0$ if all vertices are removed. We removed at most $\gamma \sum_{j \le n} j = \gamma \binom{n+1}{2} = \gamma \binom{n}{2} + \gamma n$ edges, and at most $\frac{n'^2}{2}$ edges are left. So
$$ \frac{n'^2}{2} \ge \left( \frac{1}{2} + \varepsilon - \gamma \right) \binom{n}{2} - \gamma n = \frac{3 \varepsilon}{4} \binom{n}{2} - \gamma n \ge \frac{\varepsilon}{8} n^2 $$
for large $n$, since $\frac{3\varepsilon}{8} > \frac{\varepsilon}{8}$. So $n' \ge \frac{\sqrt{\varepsilon}}{2} n$. The graph that is left has smallest degree at least $\gamma n'$, and $n'$ tends to infinity with $n$. By part 1 with $\frac{\varepsilon}{4}$ it contains $H$ for large $n$. So $\pi(H) \le \frac{1}{2} + \varepsilon$ for each such $\varepsilon$, and with part 2 we get $\pi(H) = \frac{1}{2}$.
:::

::: solution exr:esst-random-partite
Let $N = \binom{n}{k}$. Take each of the $N$ possible edges independently with probability $p = a \, n^{-\beta}$, where $a = (2 k^k)^{-1/(t^k - 1)} < 1$. Let $X$ be the number of edges and $Y$ the number of copies of $K^{(k)}(t)$. There are at most $n^{kt}$ possible copies, and each has $t^k$ edges. Since $\beta (t^k - 1) = k(t-1)$,
$$ \mathbb{E}[Y] \le n^{kt} p^{t^k} = p \cdot n^{kt} a^{t^k - 1} n^{-k(t-1)} = \frac{p \, n^k}{2 k^k} \le \frac{pN}{2} = \frac{\mathbb{E}[X]}{2} , $$
because $N \ge (n/k)^k$ for $n \ge k$. So some outcome has $X - Y \ge \frac{pN}{2}$. Remove one edge from each copy. The result contains no $K^{(k)}(t)$, and it has at least
$$ \frac{pN}{2} \ge \frac{a}{2 k^k} \, n^{k - \beta} $$
edges. So $c = \frac{a}{2 k^k}$ works. For $k = 3$ and $t = 2$ we have $\beta = \frac{3}{7}$, and the exponent is $\frac{18}{7} \approx 2.571$. The exponent in @thm:esst-erdos-partite is $2.75$.
:::

::: solution exr:esst-minus-edge
1. A set without $\infty$ is $\{0, \dots, 4\}$ without one number $j$. Each number lies in 3 of the 5 triples $\{i, i+1, i+3\}$, so 2 of them do not contain $j$. A set with $\infty$ has three numbers. Up to a shift modulo 5 they are $\{0, 1, 2\}$ or $\{0, 1, 3\}$. In the first case two pairs are consecutive, $01$ and $12$, and $012$ is not one of the triples $\{i, i+1, i+3\}$. In the second case one pair is consecutive, $01$, and $013$ is one of the triples. So both sets contain exactly 2 triples.
2. We use induction on $j$. For $j = 0$ there is one vertex. Take 4 vertices for $j \ge 1$. If they lie in 4 classes, they contain 2 edges by part 1. If exactly two lie in the same class and the others in two more classes, an edge must take one of the two, so there are at most 2 edges. If the classes have $2 + 2$ vertices, there is no edge. If they have $3 + 1$, only the triple inside a class can be an edge. If all 4 lie in one class, use the induction hypothesis. So no 4 vertices contain 3 edges.
3. Let $f_j$ be the number of edges on $n = 6^j$ vertices. Then $f_0 = 0$ and $f_j = 10 \cdot 6^{3(j-1)} + 6 f_{j-1}$. Let $g_j = f_j/6^{3j}$. Then $g_j = \frac{10}{216} + \frac{g_{j-1}}{36}$, so $g_j$ tends to the solution $g$ of $g = \frac{10}{216} + \frac{g}{36}$. It is $g = \frac{10}{216} \cdot \frac{36}{35} = \frac{1}{21}$. The density tends to $6g = \frac{2}{7}$. The first values are 10 of 20 triples for $n = 6$ and 2220 of 7140 for $n = 36$. The construction is due to Frankl and Füredi [@franklfuredi1984].
:::

::: solution exr:esst-graph-jumps
1. Let $r \ge 1$ be the integer with $1 - \frac{1}{r} \le \alpha < 1 - \frac{1}{r+1}$, and let $c = 1 - \frac{1}{r+1} - \alpha > 0$. Let $\varepsilon > 0$ and $m \ge 2$. A graph on $n$ vertices with density at least $\alpha + \varepsilon$ has at least $(1 - \frac{1}{r} + \varepsilon) \binom{n}{2} \ge (1 - \frac{1}{r} + \frac{\varepsilon}{2}) \frac{n^2}{2}$ edges for large $n$. By @thm:esst-erdos-stone it contains $K_{r+1}(m)$, and this graph contains $T_{r+1}(m)$. The $m$ vertices of $T_{r+1}(m)$ span at least $t_{r+1}(m) = \operatorname{ex}(m, K_{r+2})$ edges. By @prop:esst-density-exists this is at least $\pi(K_{r+2}) \binom{m}{2} = (1 - \frac{1}{r+1}) \binom{m}{2}$. So the density on these vertices is at least $\alpha + c$.
2. Let $H \in \mathcal{F}$ have $v$ vertices. Then $\pi(\mathcal{F}) \le \pi(H) \le \pi(K_v) = 1 - \frac{1}{v-1} < 1$. So there is an $r \ge 1$ with $1 - \frac{1}{r} \le \pi(\mathcal{F}) < 1 - \frac{1}{r+1}$. By part 1, $\alpha = 1 - \frac{1}{r}$ is a jump with $c = \frac{1}{r} - \frac{1}{r+1}$. By @prop:esst-jump-gap the density is not between $\alpha$ and $\alpha + c$. So it is $1 - \frac{1}{r}$.
:::

::: solution exr:esst-larger-tripartite
1. Suppose that $G$ contains $K_3(t)$ with the classes $X_1, X_2, X_3$. The vertices of these classes in $B$ have at most one neighbor in $B$. If vertices of all three classes lie in $B$, then one of them has two neighbors in $B$, which is impossible. So one class, say $X_3$, lies in $A$. If only one of $X_1$ and $X_2$ meets $B$, then the other one lies in $A$. With $X_3$ it gives a $K_{t,t}$ in $A$, a contradiction. If both meet $B$, then each has exactly one vertex in $B$, since two vertices of $X_1$ in $B$ would be neighbors of a vertex of $X_2$ in $B$. So $X_1 \cup X_2$ has $2t - 2 \ge t$ vertices in $A$, and all are adjacent to the $t$ vertices of $X_3$. Again $A$ contains $K_{t,t}$. The case that neither class meets $B$ is the same.
2. Let $\lvert A \rvert = \lceil n/2 \rceil$ and $\lvert B \rvert = \lfloor n/2 \rfloor$. @exr:esst-random-partite with $k = 2$ has $\beta = \frac{2(t-1)}{t^2 - 1} = \frac{2}{t+1}$. So there is a $K_{t,t}$-free graph on $A$ with at least $c' (n/2)^{2 - 2/(t+1)}$ edges. With an empty matching the join has at least
$$ \left\lfloor \frac{n^2}{4} \right\rfloor + c' \left( \frac{n}{2} \right)^{2 - 2/(t+1)} \ge \frac{n^2}{4} - \frac{1}{4} + c' \left( \frac{n}{2} \right)^{2 - 2/(t+1)} $$
edges. The exponent is positive, so for large $n$ this is at least $\frac{n^2}{4} + c \, n^{2 - 2/(t+1)}$ with $c = c'/8$.
:::

::: solution exr:esst-second-construction
1. All sums $x + y$ are negative. So all arrows go from $V_i$ to $V_{i+1}$. A triple with one vertex in each class has a directed cycle of arrows, and each vertex sends one. Two vertices in $V_i$ and one in $V_{i+1}$ have two arrows from different vertices. Two vertices in $V_i$ and one in $V_{i-1}$ have two arrows from the same vertex, so they are not an edge. Three vertices in one class have no arrows. This is Turán's construction.
2. Let $Q$ be four vertices such that all four triples are edges. No three are in one class. Suppose that $u, u'$ are in one class and $v$, $w$ in the two others. The triple $\{u, v, w\}$ has three arrows, and no vertex sends two of them, so it is a directed cycle. The same holds for $\{u', v, w\}$. By symmetry let $v \to w$. Then $w \to u$ and $w \to u'$, so $\{u, u', w\}$ is not an edge, a contradiction. So $Q$ has two vertices $u, u' \in V_i$ and two vertices $w, w' \in V_{i+1}$ for some $i$. There are four arrows. The triple $\{u, u', w\}$ is an edge, so $w$ sends at most one arrow. The same holds for each of the four vertices, so each sends exactly one and gets exactly one. Name the vertices such that $u \to w$. Then $w \to u'$, $u' \to w'$ and $w' \to u$. Let $x, x'$ be the numbers of $u, u'$, and $y, y'$ those of $w, w'$. The arrows from $V_i$ to $V_{i+1}$ give $x + y < 0$ and $x' + y' < 0$. The two others give $x' + y > 0$ and $x + y' > 0$. So $x + x' + y + y'$ is negative and positive, a contradiction.
3. Let $u \in V_i$ have the number $x$. It sends an arrow to each vertex of $V_{i+1}$ whose number $y$ has $x + y < 0$, and to each vertex of $V_{i-1}$ whose number $y$ has $x + y > 0$. Both classes have the same list $S$, and $x + y \ne 0$. So $u$ sends exactly $m$ arrows. The triples that have at least two pairs with arrows are the $m^3$ triples with three classes and the $3 \cdot 2 \cdot \binom{m}{2} m$ triples with two classes. Such a triple is not an edge exactly when one of its vertices sends two arrows in it, and then this vertex is unique. So we subtract $\binom{m}{2}$ for each of the $3m$ vertices:
$$ m^3 + 6m \binom{m}{2} - 3m \binom{m}{2} = m^3 + \frac{3}{2} m^2 (m - 1) = \frac{1}{2} (5m^3 - 3m^2) . $$
4. In Turán's construction with classes of size $m$, two vertices in the same class lie in exactly $m$ edges. Two vertices $u \in V_i$ and $w \in V_{i+1}$ lie in $m$ edges with a third vertex in $V_{i+2}$ and in $m - 1$ edges with a third vertex in $V_i$, so in $2m - 1$ edges. Now take the vertices $u$ and $u'$ in $V_0$ with the numbers $1$ and $-2$ in the new hypergraph. A vertex in $V_1$ with the number $y$ sends an arrow to $u$ if $1 + y > 0$ and to $u'$ if $-2 + y > 0$. The second never holds, so all $m$ vertices of $V_1$ give an edge. A vertex in $V_2$ with the number $y$ sends an arrow to $u$ if $1 + y < 0$ and to $u'$ if $-2 + y < 0$. The second always holds, and the first holds for $y = -2$. So only the vertex with $y = 1$ gives an edge. The pair $u, u'$ lies in $m + 1$ edges, and $m < m + 1 < 2m - 1$ for $m \ge 3$. So the two hypergraphs are not isomorphic. For $m = 3$ both have 54 edges.
:::
