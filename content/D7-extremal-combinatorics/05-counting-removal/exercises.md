---
title: Exercises
---

::: exercise exr:rmvl-half {level=1}
Three pairs of sets $X$, $Y$, $Z$ are $\frac{1}{10}$-regular with densities $\frac{1}{2}$.

1. Which part of all triples $(x, y, z)$ are triangles at least, by @lem:rmvl-triangle-counting? Compare it with the part in a random graph.
2. What does @thm:rmvl-counting say here? For which $\varepsilon$ is its lower bound positive for these densities?
:::

::: exercise exr:rmvl-five-nine {level=1}
Find a set of 5 numbers in $\{1, \dots, 9\}$ without three terms in progression that is different from $\{1, 2, 6, 8, 9\}$. Then show by hand that $\{1, \dots, 8\}$ has no such set. How many of the 5 numbers must lie in $\{1, 2, 3, 4\}$ or in $\{5, 6, 7, 8\}$?
:::

::: exercise exr:rmvl-small-corners {level=1}
Find the largest number of points of $[2]^2$ and of $[3]^2$ without a corner. Prove the upper bounds with disjoint corners, as in @ex:rmvl-grid-four.
:::

::: exercise exr:rmvl-which-critical {level=1}
Which of the graphs $K_4$, $C_6$, $C_7$ and the wheels with a rim of 4, 5 and 6 vertices have a critical edge? For each graph with a critical edge give $\operatorname{ex}(n, H)$ for large $n$. In a wheel with an odd rim, are the edges at the hub critical?
:::

::: exercise exr:rmvl-fano {level=2}
The Fano plane has 7 points and 7 lines with 3 points each. Each point is on 3 lines, and any two lines have exactly one common point.

1. Show that three lines without a common point cover exactly 6 points.
2. What is the largest number of lines of the Fano plane that satisfy the six-point condition?
3. The 7 lines are the largest linear system on 7 points. Compare with $f(7; 6, 3)$ from @sec:rmvl-computing.
:::

::: exercise exr:rmvl-one-triangle {level=2}
Let $g(n)$ be the largest number of edges of a graph on $n$ vertices in which each edge is in exactly one triangle.

1. Show that $g(n) = o(n^2)$.
2. Show that $f(n; 6, 3) \le \frac{g(n)}{3} + \frac{n}{4}$ and $g(n) \le 3 f(n; 6, 3)$. So the two questions are the same up to a small term.
:::

::: exercise exr:rmvl-easy-few {level=2}
1. Let $C > 0$. Show without the removal lemma that a graph on $n \ge \frac{C}{\varepsilon}$ vertices with at most $Cn$ triangles becomes triangle-free after at most $\varepsilon n^2$ deletions. For which numbers of triangles does this argument work?
2. Let $k = \lceil n^{0.9} \rceil$, and let $G$ consist of $K_k$ and $n - k$ isolated vertices. How many triangles has $G$, up to a constant? How many edges must be deleted, up to a constant? Why does the argument of part 1 fail for $G$, although few deletions are enough?
:::

::: exercise exr:rmvl-both-signs {level=2}
Let $c(n)$ be the largest size of a set in $[n]^2$ without a corner, and let $c^*(n)$ be the largest size of a set that contains no $(x, y), (x + d, y), (x, y + d)$ with $d \ne 0$.

1. Show that $c^*(n) \le c(n) \le (2n - 1) \sqrt{c^*(n)}$.
2. Deduce that $c(n) = o(n^2)$ follows from $c^*(n) = o(n^2)$.
3. Find $c^*(2)$, and compare $c^*(3) = 6$ with $c(3) = 7$.
:::

::: exercise exr:rmvl-roth-modulo {level=2}
For an odd number $m$ let $\varrho(m)$ be the size of the largest set $A$ of residues modulo $m$ such that $x + y \equiv 2z$ with $x, y, z \in A$ holds only for $x = y = z$.

1. Show that $r_3\left(\frac{m+1}{2}\right) \le \varrho(m) \le r_3(m)$. Deduce Roth's theorem modulo $m$: $\varrho(m) = o(m)$.
2. Show that $\varrho(7) = 3$ without a computer. (Suppose that $A$ has 4 residues. For each residue $z \notin A$ the other six residues form three pairs $\{z - d, z + d\}$. How many of these pairs can be in $A$?)
:::

::: exercise exr:rmvl-pentagon-five {level=2}
1. Show that $\operatorname{ex}(5, C_5) = 7$. For the upper bound, count the 5-cycles of $K_5$ that contain two given edges.
2. Let $n = 3b + 1$, and let $G$ consist of $b$ copies of $K_4$ that have one vertex in common and no other. Show that $G$ has no $C_5$. For which $b$ has $G$ more edges than $T_2(n)$, and for which $b$ has it as many?
:::

::: exercise exr:rmvl-edge-test {level=2}
Let $\mathcal{P}$ be the property that a graph on $n$ vertices has at least $\frac{n^2}{8}$ edges. Let $0 < \varepsilon < \frac{1}{8}$.

1. Use @prop:rmvl-sample to find a test for $\mathcal{P}$ that looks at $q = \lceil 5 / \varepsilon^2 \rceil$ random vertices. For $n \ge \frac{1}{\varepsilon}$ it must give the right answer with probability at least $\frac{2}{3}$, both for graphs in $\mathcal{P}$ and for graphs that are $\varepsilon$-far from $\mathcal{P}$.
2. Show that no test for $\mathcal{P}$ has one-sided error, whatever the number $q$ is.
:::

::: exercise exr:rmvl-corner-search {level=2 compute=true}
Compute the numbers $c(n)$ and $c^*(n)$ of @exr:rmvl-both-signs for $n \le 6$. For $n \le 4$ check them with a search through all subsets. Is $c(n)/n^2$ decreasing for these $n$? Compare your optimal set for $n = 4$ with @fig:rmvl-corners.
:::

::: exercise exr:rmvl-lean-five {level=2 lean=true}
Prove in Lean that each subset of $\{1, \dots, 8\}$ with 5 members contains three terms $a$, $a + d$, $a + 2d$ of a progression with $d > 0$. There are only $\binom{8}{5} = 56$ sets, so Lean can look at all of them.
:::

::: exercise exr:rmvl-diameter-two {level=3}
Let $G$ be a graph on $n$ vertices such that any two different vertices are adjacent or have a common neighbor. Suppose that $G$ loses this property when any one edge is deleted. The complete bipartite graph with two nearly equal sides is an example with about $\frac{n^2}{4}$ edges. This exercise shows that $G$ has at most $\left( \frac{1}{4} + o(1) \right) n^2$ edges.

1. Let $E_1$ be the set of edges of $G$ that are in no triangle. Show that for each other edge $e$ there is a pair $\varphi(e) = \{x, v\}$ of vertices that are not adjacent and have exactly one common neighbor $y$, such that $e$ is $xy$ or $yv$.
2. Let $Q$ be the set of all pairs $\varphi(e)$, and let $D$ be the number of pairs that are $\varphi(e)$ for two edges $e$. Show that $e(G) = \lvert E_1 \rvert + \lvert Q \rvert + D$.
3. Show that $D = o(n^2)$. (Each pair that counts for $D$ gives a triple $\{x, y, v\}$. Put each vertex at random into one of three classes, and keep the triples with $y$ in the second class and $x$, $v$ in the first and third.)
4. Let $F$ be the graph with the edge set $E_1 \cup Q$. Let $b$ be a neighbor of $a$ in $G$, and let $q_b(a)$ be the number of pairs $\{a, c\}$ in $Q$ with the common neighbor $b$. Show that $d_F(a) \le n - d(b) + q_b(a)$.
5. Take the mean over all $b \in N(a)$ and then the sum over all $a$ with $d(a) \ge \sqrt{n}$. Show that $2 \lvert F \rvert \le n^2 - 2 e(G) + 3 n^{3/2}$, and finish the proof.
:::

::: exercise exr:rmvl-two-graphs {level=3}
1. Let $H_1$ and $H_2$ be graphs with $h_1$ and $h_2$ vertices, each with at least one edge, and let $\varepsilon > 0$. Show that there is a $\delta > 0$ such that each graph on $n$ vertices with at most $\delta n^{h_i}$ copies of $H_i$ for $i = 1, 2$ contains neither $H_1$ nor $H_2$ after the deletion of at most $\varepsilon n^2$ edges.
2. Now take all odd cycles together. Show that for each $\varepsilon > 0$ there are $k$ and $\delta > 0$ with the following property. If a graph on $n$ vertices has at most $\delta n^{2j+1}$ copies of $C_{2j+1}$ for $j = 1, \dots, k$, then it becomes bipartite after the deletion of at most $\varepsilon n^2$ edges. (After part 1 for the short cycles, delete the edges at vertices of small degree. How many neighbors can a vertex have on a shortest odd cycle?)
:::

::: exercise exr:rmvl-seven-four {level=3}
Let $f(n; 7, 4)$ be the largest number of triples on $n$ points such that no set of at most 7 points contains 4 of the triples.

1. Let $S$ be a linear set of triples with the six-point condition. Show that no 7 points contain 4 triples of $S$. (Suppose that 4 triples lie on 7 points. At least how many of the 6 pairs of these triples have a common point?)
2. Deduce that $f(n; 7, 4) \ge \frac{n \, r_3(n)}{64}$ for $n \ge 3$, so $f(n; 7, 4) \ge n^{2 - \gamma}$ for each $\gamma > 0$ and all large $n$.
3. Show that $f(n; 7, 4) \le \binom{n}{2}$ for $n \ge 7$. It is an open question whether $f(n; 7, 4) = o(n^2)$.
:::

::: exercise exr:rmvl-pentagon-stability {level=3}
Prove @thm:rmvl-stability for $H = C_5$ without the removal lemma.

1. Let $G$ be a graph on $n$ vertices with smallest degree more than $\frac{n + 5}{3}$. Show that if $G$ contains a triangle, then it contains $C_5$. (First find two triangles with a common edge.)
2. Deduce from @thm:tstb-aes that a $C_5$-free graph on $n \ge 15$ vertices with $\delta(G) > \frac{9n}{20}$ is bipartite.
3. Let $0 < \gamma \le \frac{1}{2}$. Let $G$ be a $C_5$-free graph on $n$ vertices with at least $\frac{n^2}{4} - \frac{\gamma}{160} n^2$ edges. Delete vertices one after the other, each with degree at most $\frac{9}{20}$ of the present number of vertices, as long as there is one. Show with @thm:esst-erdos-stone that for large $n$ fewer than $\gamma n$ vertices are deleted.
4. Finish the proof with @thm:tstb-stability for $r = 2$.
:::

::: exercise exr:rmvl-group-corners {level=3}
Let $\Gamma$ be a finite abelian group.

1. Show that for each $\varepsilon > 0$ there is an $N_0$ with the following property. If $\lvert \Gamma \rvert \ge N_0$, then each set $A \subseteq \Gamma \times \Gamma$ with at least $\varepsilon \lvert \Gamma \rvert^2$ elements contains $(x, y)$, $(x + d, y)$, $(x, y + d)$ with $d \ne 0$.
2. Deduce for the grid $[n]^2$ that $c^*(n) = o(n^2)$, in the notation of @exr:rmvl-both-signs. Take $\Gamma = \mathbb{Z}/(2n-1)$. Why is $\mathbb{Z}/n$ not good enough?
3. Deduce @thm:rmvl-corners from part 2.
:::

::: exercise exr:rmvl-fox {level=4 source=fox2011}
This exercise proves the bound of Fox for triangles: in @thm:rmvl-triangle-removal one can take $\frac{1}{\delta}$ to be a tower of twos of height at most $K \log \frac{1}{\varepsilon}$, for a constant $K$ and all $\varepsilon \le \frac{1}{4}$.

Let $A$, $B$ be sets of vertices and $0 < \alpha \le 1$. Take a partition of $A$ and a partition of $B$, each into at most $2^{32/\alpha^2}$ parts. If the pairs of parts with density less than $\alpha$ cover at least $\frac{1}{8}$ of $A \times B$, then we say that these partitions *shatter* the pair $(A, B)$. The pair is *$\alpha$-shattered* if there are such partitions.

1. *The main lemma.* Let $A$, $B$, $C$ be nonempty sets of vertices, and suppose that at most $\frac{\alpha^3}{2048} \lvert A \rvert \lvert B \rvert \lvert C \rvert$ triples $(a, b, c) \in A \times B \times C$ form triangles. Show that one of the pairs $(B, C)$, $(A, C)$, $(A, B)$ is $\alpha$-shattered, in these steps. Let $B_a = N(a) \cap B$ and $C_a = N(a) \cap C$ for $a \in A$. Call $a$ *thin* if there are at most $\frac{\alpha^3}{256} \lvert B \rvert \lvert C \rvert$ edges between $B_a$ and $C_a$.
   - At least $\frac{7}{8} \lvert A \rvert$ vertices of $A$ are thin.
   - Choose thin vertices $a_1, a_2, \dots$ as long as the new one adds at least $\frac{\alpha^2}{32} \lvert B \rvert \lvert C \rvert$ pairs to the set $U = \bigcup_i B_{a_i} \times C_{a_i}$. If $\lvert U \rvert \ge \frac{1}{4} \lvert B \rvert \lvert C \rvert$ at the end, then $(B, C)$ is $\alpha$-shattered.
   - If not, let $U(c)$ be the set of all $b$ with $(b, c) \in U$, and let $C'$ be the set of all $c \in C$ with $\lvert U(c) \rvert \le \frac{1}{2} \lvert B \rvert$. Then $\lvert C' \rvert \ge \frac{1}{2} \lvert C \rvert$. If at least $\frac{1}{4} \lvert A \rvert$ vertices of $A$ have fewer than $\alpha \lvert C' \rvert$ neighbors in $C'$, then $(A, C)$ is $\alpha$-shattered.
   - If not, choose $\lceil \frac{8}{\alpha} \rceil$ random vertices $c \in C'$. Show that with positive probability for at least half of all $a \in A$ one of them satisfies $\lvert B_a \setminus U(c) \rvert \le \frac{\alpha}{8} \lvert B \rvert$. Then $(A, B)$ is $\alpha$-shattered.
2. *The gain.* Let $f(x) = x \log x$ and $f(0) = 0$. For a partition of the vertices of a graph into $V_1, \dots, V_k$ let $\Phi = \sum_{i,j} \frac{\lvert V_i \rvert \lvert V_j \rvert}{n^2} f(d(V_i, V_j))$, where the sum is over all ordered pairs, also with $i = j$. Show that a refinement does not make $\Phi$ smaller. Let $(V_i, V_j)$ have density $d \ge 2 \alpha$ and be $\alpha$-shattered. Show that its partitions increase the term of $(i, j)$ by at least $\frac{d}{60} \cdot \frac{\lvert V_i \rvert \lvert V_j \rvert}{n^2}$.
3. *The end.* Let more than $\varepsilon n^2$ deletions be necessary to make a graph triangle-free. Take $t \ge \frac{\varepsilon}{3} n^2$ edge-disjoint triangles, let $G_0$ be their union, and let $p = \frac{6t}{n^2}$ and $\alpha = \frac{p}{24}$. For a partition into $k$ parts, show that at least $\frac{t}{2}$ of the triangles have all three pairs of density at least $2 \alpha$ and all three parts of size at least $\frac{pn}{24k}$. If $G_0$ has too few triangles, deduce that a refinement increases $\Phi$ by at least $\frac{p}{360}$. How often is this possible?
:::

## Talk about it

1. Explain to a friend why a system of triples with a condition on only 6 points must have fewer than $\frac{n^2}{1000}$ triples for large $n$. Which step cannot be seen in small examples?
2. *Teach it.* Prepare a lesson of ten minutes on the way from corners to Roth's theorem. Draw the grid and the diagonals $x - y = s$, and let the listeners find where the progression is.
3. A test looks at 27 random users of a large social network and sees no three users who know each other. What may you conclude, and what not?
4. Project: change the program of @sec:rmvl-computing so that it finds the largest sets in $\{1, \dots, n\}$ without four terms in progression. How far do you get, and which test in the search must change?
