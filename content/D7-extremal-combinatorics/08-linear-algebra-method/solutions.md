---
title: Solutions
---

## Check yourself

::: answer chk:ldim-opening
1. No. The club of size 5 has all people as members, so it has exactly one common member with each club of size 1.
2. The unions of the three couples are 8 clubs. The single person is in none of them.
3. They are the sizes of the clubs.
:::

::: answer chk:ldim-oddtown
1. In the last step: the product with $v_j$ gives $c_j (v_j \cdot v_j)$, and this is $c_j$ only because $\lvert S_j \rvert$ is odd.
2. At most $2^{\lfloor 9/2 \rfloor} = 16$, and 16 is possible.
3. Here $A A^{\mathsf T} = 2J + 2I$ with 7 rows. The determinant is $2^7 (1 + 2 \cdot \frac72) = 2^{10} = 1024$. Such sets exist: take the complements of the lines of a Fano plane.
:::

::: answer chk:ldim-graham-pollak
1. We need $\bigl( \sum_i x_i \bigr)^2 = 0$. Then the sum over the pairs $i < j$ and the sum of the squares are related.
2. At least 9. The size of the first piece does not matter.
3. The vector $(1, 1, 0)$.
:::

::: answer chk:ldim-two-distance
1. The bound is $\binom52 = 10$, and the example has 6 points.
2. The distances $a$ and $b$ are positive numbers.
3. Yes. The distances are the side and the diagonal.
:::

::: answer chk:ldim-intersections
1. Both give at most $n$ sets. In @thm:ldim-ray-chaudhuri-wilson we have $s = 1$.
2. The intersection of two members must be even, and the bound is $\binom n1 = n$. This is @thm:ldim-oddtown for sets of equal size.
3. $x(x - 2) = 2 \binom x2 - \binom x1$.
:::

::: answer chk:ldim-ramsey
1. The sizes 4, 9, 14, 19 make an edge. A clique has at most $\binom{125}{4} = 9\,691\,375$ vertices.
2. The number of sizes that occur is $p^2 - p$. For $p = 3$ this is 6, and $\binom{27}{6} = 296\,010$ is much larger than 351.
3. No. Such a triple has two points $x, y$ in $[7]$. If it is not a line, then the line through $x$ and $y$ has two common elements with it, and not one.
:::

::: answer chk:ldim-borsuk
1. There are $\binom73 = 35$ half sets. A family without a pair with $\lvert A \cap B \rvert = 2$ has at most $\binom71 = 7$ members.
2. The vectors $x$ at the largest distance have the smallest product, and this product is negative. @lem:ldim-half-sets speaks about the product 0. The square makes 0 the smallest value.
3. $\binom53 / \binom51 = 2$, so at least two colors.
:::

::: answer chk:ldim-skew-pairs
1. $a = 2$, $b = 3$, and at most $\binom52 = 10$ edges are missing. So at least 18 of the 28 edges are needed.
2. It gives $D_{ii} \ne 0$, because the $a + b$ rows belong to different elements.
3. It is, because it is connected. It is not smallest: a path with 5 vertices has only 4 edges.
:::

::: answer chk:ldim-computing
1. Here $n - 1 = 6$. The rank is 6 over $\mathbb{F}_2$ and over $\mathbb{F}_3$, and 7 over $\mathbb{F}_5$.
2. Independent rows modulo $p$ have a square part whose determinant is not 0 modulo $p$, so it is not 0. A determinant that is 0 modulo $p$ can be a nonzero multiple of $p$.
3. The new edge $uv$ and $r - 2$ such vertices together are a copy of $K_r$, and each copy that contains $uv$ has this form.
:::

## Exercises

::: solution exr:ldim-four-clubs
The sets of odd size in $[4]$ are the 4 single sets and the 4 triples. Two single sets are disjoint, and two different triples have 2 common elements. A single set $\{i\}$ and a triple have an even intersection only if $i$ is not in the triple, so the triple is $[4] \setminus \{i\}$. If a list contains both types, then every single set in it belongs to every triple in it in this way, so there is one of each, and the list has 2 clubs. So a list with four clubs has all single sets or all triples. There are 2 lists.
:::

::: solution exr:ldim-size-one
1. All sizes are 1, all intersections are empty, and there are $n$ sets. By @thm:ldim-oddtown no family is larger.
2. For $n = 1$ and $n = 2$ there are no other sets of odd size. For $n = 3$ the only other one is $[3]$. It has one common element with each $\{i\}$, so it can only stand with no other set. So the family is the only largest one for $n \le 3$. For $n \ge 4$ the four triples in $[4]$ together with $\{5\}, \dots, \{n\}$ are another family with $n$ members.
:::

::: solution exr:ldim-k5-bicliques
1. Take the star from 5 to $\{1, 2, 3, 4\}$, then $K_{2,2}$ between $\{1, 2\}$ and $\{3, 4\}$, and the two single edges $12$ and $34$.
2. A biclique that is not a star is $K_{2,2}$ or $K_{2,3}$, since there are only 5 vertices, and both contain a cycle with 4 vertices. We show that two of them cannot be disjoint. The edges outside $K_{2,3}$ are one edge and a triangle, without such a cycle. The edges outside a $K_{2,2}$ between $\{1, 2\}$ and $\{3, 4\}$ are $12$, $34$ and the four edges at 5. A cycle with 4 vertices leaves out one vertex. If it leaves out 5, only two edges are there. If it leaves out 1, then 2 has only the neighbor 5. The other vertices are like 1. So at most one member is not a star.
:::

::: solution exr:ldim-pair-points
1. The pair $\{i, j\}$ shares one element with $2 \cdot 3 = 6$ other pairs, and it is disjoint from $\binom32 = 3$ pairs. So there are 6 points at distance $\sqrt 2$ and 3 at distance 2.
2. The vertices are the pairs in a set with 5 elements, joined if they are disjoint. This is the Petersen graph.
3. Two lines have exactly one common point, so two of the points differ in 4 coordinates. The only distance is 2. The 7 points are the corners of a regular simplex in the hyperplane $\sum_i x_i = 3$, which has dimension 6.
:::

::: solution exr:ldim-odd-odd
Let $m \ge 1$ be the number of members, and let $u_i = v_i + v_1$ over $\mathbb{F}_2$. All products $v_i \cdot v_j$ are 1, also for $i = j$. So $u_i \cdot u_j = 1 + 1 + 1 + 1 = 0$ and $u_i \cdot v_1 = 1 + 1 = 0$. Let $U$ be the span of the $u_i$, with dimension $d$, and let $W$ be the span of $U$ and $v_1$. The vector $v_1$ is not in $U$, because $v_1 \cdot v_1 = 1$, but $u \cdot v_1 = 0$ for all $u \in U$. So $\dim W = d + 1$. Every vector of $W$ has the product 0 with every vector of $U$, so $W \subseteq U^{\perp}$ and $d + 1 \le n - d$. So $d \le \lfloor (n-1)/2 \rfloor$. The $m$ vectors $u_i$ are different elements of $U$, so $m \le 2^d$.

For equality take the unions of the couples $\{1, 2\}, \{3, 4\}, \dots$ in $[n - 1]$, and add the element $n$ to each of them. There are $2^{\lfloor (n-1)/2 \rfloor}$ such sets.
:::

::: solution exr:ldim-fano
1. The differences of two members of $\{0, 1, 3\}$ modulo 7 are $\pm 1, \pm 2, \pm 3$, and each nonzero class occurs exactly once. So two shifted sets have exactly one common element. We have $n = m = 7$ and $\lambda = 1$, and all sizes are 3. Then $A A^{\mathsf T} = 2I + J$, with the determinant $2^7 (1 + \frac72) = 576$. So $\lvert \det A \rvert = 24$.
2. Let $A$ be the $n \times n$ table, with a row for each set. Then $A A^{\mathsf T} = (k - \lambda) I + \lambda J$ and $A J = k J$. By the proof of @thm:ldim-fisher the rows of $A$ are independent, so $A$ is invertible and $A^{-1} J = \frac1k J$. So

$$ A^{\mathsf T} A = A^{-1} (A A^{\mathsf T}) A = (k - \lambda) I + \lambda A^{-1} J A = (k - \lambda) I + \tfrac{\lambda}{k} J A . $$

Let $r_j$ be the number of sets that contain $j$. The entry of $A^{\mathsf T} A$ at $(j, j)$ is $r_j$, and each entry of $J A$ in column $j$ is $r_j$. So $r_j = (k - \lambda) + \frac{\lambda}{k} r_j$. This gives $r_j \frac{k - \lambda}{k} = k - \lambda$, and $r_j = k$.
:::

::: solution exr:ldim-one-distance
Let the points be $x_0 = 0, x_1, \dots, x_m$, and let $d > 0$ be the distance. For $i, j \ge 1$ we have $x_i \cdot x_i = d^2$, and $d^2 = \lvert x_i - x_j \rvert^2 = 2 d^2 - 2 x_i \cdot x_j$ for $i \ne j$, so $x_i \cdot x_j = \frac12 d^2$. If $\sum_i c_i x_i = 0$, then as in @eq:ldim-fisher

$$ 0 = \Bigl\lvert \sum_i c_i x_i \Bigr\rvert^2 = \tfrac12 d^2 \Bigl( \sum_i c_i \Bigr)^2 + \tfrac12 d^2 \sum_i c_i^2 , $$

so all $c_i$ are 0. The $m$ vectors are independent in $\mathbb{R}^n$, so $m \le n$, and there are at most $n + 1$ points.

The points $e_1, \dots, e_{n+1}$ of $\mathbb{R}^{n+1}$ have the distances $\sqrt 2$, and they lie in the hyperplane $\sum_i x_i = 1$, a copy of $\mathbb{R}^n$.
:::

::: solution exr:ldim-lines
1. Let $\Lambda$ be the set of all these lines, and for each point $x$ let $S_x \subseteq \Lambda$ be the set of the lines through $x$. Two different points $x, y$ are on exactly one common line, so $\lvert S_x \cap S_y \rvert = 1$. If $S_x = S_y$, then $S_x$ has only one line, and this line contains $x$ and each other point. That is not the case. So we have $n$ different subsets of $\Lambda$ with $\lambda = 1$, and @thm:ldim-fisher gives $n \le \lvert \Lambda \rvert$.
2. Take $n - 1$ points on one line and one point outside. The lines are this line and the $n - 1$ lines through the point outside.
3. We used only that two points are on exactly one common line, and that no line contains all points. So we have this theorem. Let $P$ be a set with $n \ge 2$ elements, and let $\Lambda$ be a family of subsets of $P$, none of them equal to $P$. Suppose that every two elements of $P$ are together in exactly one member. Then $\Lambda$ has at least $n$ members.
:::

::: solution exr:ldim-two-sizes
1. Two different pairs have 0 or 1 common elements, so all $\binom n2$ pairs are allowed. The bound for $s = 2$ is the same number.
2. Fix a set $C$ of $k - 2$ elements, and take all sets $C \cup \{x, y\}$ with two different $x, y \notin C$. There are $\binom{n-k+2}{2}$ of them, and two of them have $k - 2$ or $k - 1$ common elements.
3. The condition says that the family of triples is intersecting. For $n \ge 6$ @thm:sset-ekr gives at most $\binom{n-1}{2}$ triples. Part 2 with $k = 3$ gives this number. So $f(n, 3, \{1, 2\}) = \binom{n-1}{2}$.
4. Each triple contains 3 pairs, and no pair is in two triples. So there are at most $\binom72 / 3 = 7$ triples, and the lines of a Fano plane are 7 such triples. The theorem gives only $\binom72 = 21$.
:::

::: solution exr:ldim-sphere
1. Move the center to 0, and let $R$ be the radius. For $x, y \in X$ we have $\lvert y - x \rvert^2 = 2R^2 - 2 x \cdot y$. So define $f_x(y) = (2R^2 - a^2 - 2 x \cdot y)(2R^2 - b^2 - 2 x \cdot y)$ as a function on the sphere. Again $f_x(x) = a^2 b^2 \ne 0$ and $f_x(x') = 0$ for the other points, so these functions are independent. They lie in the span of the functions $y_i y_j$ with $i \le j$, $y_i$ and 1. These are $\binom{n+1}{2} + n + 1$ functions. On the sphere $y_1^2 + \dots + y_n^2 = R^2$, so one of them is a combination of the others. The dimension is at most $\binom{n+1}{2} + n = \frac12 n (n + 3)$.
2. The regular pentagon has 5 points on a circle, and $\frac12 \cdot 2 \cdot 5 = 5$.
3. Each point $e_i + e_j$ has the same distance from the point $\frac{2}{n+1} (1, \dots, 1)$ of the hyperplane. The bound is $\frac12 n(n+3)$ and the set has $\frac12 n (n + 1)$ points, so the difference is $n$.
:::

::: solution exr:ldim-weak-triangles
1. A step joins two vertices with a common neighbor, so they are already in one component. So steps do not change the components, and a graph that leads to $K_n$ is connected. Conversely let $G$ be connected and not complete. Take two vertices that are not adjacent and a shortest path between them. The first and the third vertex of this path are not adjacent, and they have a common neighbor. So a step is possible, and the graph stays connected. After finitely many steps the graph is $K_n$.
2. A tree has $n - 1$ edges, so there are $\binom n2 - (n - 1) = \binom{n-1}{2}$ steps.
3. One round joins all pairs at distance 2. Two vertices at distance $k$ then have the distance $\lceil k/2 \rceil$. At the start the largest distance is $n - 1$, and at the end it must be 1. So the number of rounds is the least $t$ with $2^t \ge n - 1$, which is $\lceil \log_2 (n-1) \rceil$.
:::

::: solution exr:ldim-plane
1. The two triangles have the common side $QR$, so $PS$ is twice the height of one triangle, and $PS = \sqrt 3$. With 3 colors, $P, Q, R$ have three different colors, and $Q, R, S$ too. So $S$ has the color of $P$.
2. The point $S$ moves on a circle of radius $\sqrt 3$ around $P$. Since $1 < 2 \sqrt 3$, some turn gives $\lvert S S' \rvert = 1$. In a coloring with 3 colors, $S$ and $S'$ both have the color of $P$. But their distance is 1, a contradiction. So 3 colors are not enough for these 7 points.
3. The bound is $\binom n3 / \binom n1 = \frac16 (n-1)(n-2)$. It is $\frac{20}{6}$ for $n = 6$ and 5 for $n = 7$. So the smallest $n$ is 7.
:::

::: solution exr:ldim-cube
1. The program finds 16, with the distances $\sqrt 2$ and 2. The function `CubeTwoDistance` of the package `linalg` makes one graph for each pair of distances and looks for a largest clique.
2. Take all words with an even number of ones. Two of them differ at 2 or 4 places. For the converse, let all distances be $\sqrt 2$ or 2. Then every two words differ at an even number of places, so the numbers of ones have the same parity. There are 16 words of each parity.
3. The bound of the theorem is $\binom72 = 21$ for $n = 5$. For $\{0, 1\}^4$ the program finds 8 points, and the bound is 15. For $\{0, 1\}^6$ it finds 16 points, and the bound is 28.
:::

::: solution exr:ldim-lean
The space $\mathbb{F}_2^n$ has dimension $n$, so the $n + 1$ vectors are dependent. A coefficient in $\mathbb{F}_2$ is 0 or 1. So a relation with a nonzero coefficient is a sum over a nonempty set $S$. For Part 2 use the incidence vectors of the clubs. The coordinate $x$ of the sum is the number of the clubs in $S$ that contain $x$, modulo 2.

```lean
import Mathlib.Data.ZMod.Basic
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Tactic

open Finset

theorem sum_zero {n : ℕ} (v : Fin (n + 1) → (Fin n → ZMod 2)) :
    ∃ S : Finset (Fin (n + 1)), S.Nonempty ∧ ∑ i ∈ S, v i = 0 := by
  have h : ¬ LinearIndependent (ZMod 2) v := by
    intro h
    have := h.fintype_card_le_finrank
    simp at this
  obtain ⟨g, hg, i, hi⟩ := Fintype.not_linearIndependent_iff.mp h
  refine ⟨univ.filter (fun j => g j ≠ 0), ⟨i, by simp [hi]⟩, ?_⟩
  rw [sum_filter]
  refine Eq.trans (sum_congr rfl fun j _ => ?_) hg
  have two : ∀ x : ZMod 2, x = 0 ∨ x = 1 := by decide
  rcases two (g j) with hj | hj <;> simp [hj]

theorem clubs {n : ℕ} (C : Fin (n + 1) → Finset (Fin n)) :
    ∃ S : Finset (Fin (n + 1)), S.Nonempty ∧
      ∀ x, Even (S.filter (fun i => x ∈ C i)).card := by
  obtain ⟨S, hS, h⟩ := sum_zero (fun i x => if x ∈ C i then (1 : ZMod 2) else 0)
  refine ⟨S, hS, fun x => ?_⟩
  have := congrFun h x
  rw [Finset.sum_apply, sum_boole] at this
  exact ZMod.natCast_eq_zero_iff_even.mp this
```

The code was checked with Lean 4.36.0 and Mathlib.
:::

::: solution exr:ldim-nonuniform
1. We have $f_i(v_i) = \prod_l (\lvert A_i \rvert - l)$ with $l < \lvert A_i \rvert$ for all factors, so it is not 0. Let $j < i$ and $l = \lvert A_i \cap A_j \rvert \in L$. If $l = \lvert A_i \rvert$, then $A_i \subseteq A_j$, and $\lvert A_j \rvert \le \lvert A_i \rvert$ gives $A_i = A_j$, which is false. So $l < \lvert A_i \rvert$, and $f_i(v_j)$ has the factor $l - l = 0$.
2. Suppose that $\sum_i c_i f_i = 0$ and not all $c_i$ are 0. Let $j$ be the smallest index with $c_j \ne 0$. At the point $v_j$ all $f_i$ with $i > j$ are 0. So $c_j f_j(v_j) = 0$, a contradiction.
3. Each $f_i$ is a polynomial of degree at most $s$. On $\{0, 1\}^n$ we can replace each power $x_i^e$ with $e \ge 1$ by $x_i$. Then $f_i$ is a combination of products of at most $s$ different variables. There are $\sum_{i=0}^{s} \binom ni$ such products.
4. Take all subsets of $[n]$ with at most $s$ elements and $L = \{0, \dots, s - 1\}$. Two different sets with at most $s$ elements have at most $s - 1$ common elements.
:::

::: solution exr:ldim-raigorodskii
1. For $x \ne y$ we have $x \cdot y \le a + b - 1$, since $\lvert x - y \rvert^2 = 2(a + b) - 2 x \cdot y$ is positive. A term $x_i y_i = -1$ uses a $-1$ of $x$ or of $y$, so $x \cdot y \ge -2b$. The next smaller number after $a + b - p$ in the class of $a + b$ is $a + b - 2p$. By the condition on $p$ it is smaller than $a + b - (a + 3b) = -2b$. So only $a + b - p$ is left. The distance is then $\sqrt{2p}$.
2. For $x \in X$ let $f_x(y) = \prod_l (x \cdot y - l)$ over $\mathbb{F}_p$, where $l$ runs over the $p - 1$ classes different from the class of $a + b$. Then $f_x(x) \ne 0$, and $f_x(y) = 0$ for each other $y \in X$ by Part 1. So these functions on $X$ are independent. The degree of $f_x$ is at most $p - 1$. The entries of the vectors are $-1, 0, 1$, so $y_i^3 = y_i$, and each exponent can be made at most 2 without a larger degree. So the $D$ monomials span a space that contains all $f_x$.
3. For each monomial that we count, $q^{\sum c_i - (p - 1)} \ge 1$. So $D \le q^{-(p-1)} \sum q^{\sum c_i}$, and we can let the sum run over all $c \in \{0, 1, 2\}^n$. This sum is $(1 + q + q^2)^n$.
4. Let $a = \lfloor 0.3 n \rfloor$ and $b = \lfloor 0.06 n \rfloor$, and let $p$ be the smallest prime larger than $\frac12 (a + 3b)$. By the fact on primes in the proof of @thm:ldim-chromatic-space, $p / n \to 0.24$, so $p \le a + b$ for large $n$. Two vectors of $V$ with the same color are not at the distance $\sqrt{2p}$, after scaling. So $\chi(\mathbb{R}^n) \ge \lvert V \rvert / D$. Here $\lvert V \rvert = \binom na \binom{n-a}{b}$. With the estimate of binomial coefficients in the same proof, $\frac1n \log \lvert V \rvert$ tends to $-0.3 \log 0.3 - 0.06 \log 0.06 - 0.64 \log 0.64$, so $\lvert V \rvert = (2.2605\dots + o(1))^n$. By Part 3, $D \le (0.23^{-0.24} \cdot 1.2829 + o(1))^n = (1.8254\dots + o(1))^n$. The quotient of the two bases is $1.2383\dots$, which is larger than 1.238.
:::

::: solution exr:ldim-parts
1. Let $r_k = a_k + b_k$. For each $k$ give the elements of $X_k$ vectors in $\mathbb{R}^{r_k}$ as in the proof of @thm:ldim-skew-bollobas, and let $D^{(k)}_{ij}$ be the determinant of the rows for $A_i \cap X_k$ and $B_j \cap X_k$. (If $r_k = 0$ let it be 1.) It is 0 exactly when $A_i \cap B_j$ has an element in $X_k$. Let $D_{ij} = \prod_k D^{(k)}_{ij}$. Then $D_{ii} \ne 0$, and $D_{ij} = 0$ for $i < j$, so the matrix $D$ has rank $m$. By @eq:ldim-laplace $D^{(k)}_{ij} = u^{(k)}_i \cdot z^{(k)}_j$ with vectors that have $\binom{r_k}{a_k}$ coordinates. Multiply out the product over $k$: $D_{ij}$ is a scalar product of two vectors with a coordinate for each choice of one coordinate from every factor. So the rank is at most $\prod_k \binom{r_k}{a_k}$.
2. Let $e_1, \dots, e_m$ be the missing edges in the order of the steps, and let $K^i$ be the vertex set of the copy of $K_{s,t}$ that $e_i$ completes. As in @cor:ldim-weak-saturation put $A_i = e_i$, and let $B_i$ be the set of all vertices outside $K^i$. The parts are $X_1 = M$ with $a_1 = 1$, $b_1 = \mu - s$ and $X_2 = N$ with $a_2 = 1$, $b_2 = \nu - t$. For $j > i$ the edge $e_j$ is not in the copy on $K^i$. It joins $M$ and $N$, so $e_j \not\subseteq K^i$. Part 1 in the reversed order gives $m \le (\mu - s + 1)(\nu - t + 1)$. For equality choose $s - 1$ vertices in $M$ and $t - 1$ in $N$, and take all edges with at least one end among them. Each missing edge completes a copy with these vertices at once.
:::

::: solution exr:ldim-odd-cover
1. By @ex:ldim-rank-j the rank is $n$ for even $n$ and $n - 1$ for odd $n$, so it is $2 \lfloor n/2 \rfloor$. Let $B_k$ be the matrix with a 1 at $(i, j)$ for $i \in X_k$, $j \in Y_k$. The condition says that $J - I = \sum_k (B_k + B_k^{\mathsf T})$ over $\mathbb{F}_2$. Each $B_k$ has rank 1, so the rank of the sum is at most $2m$. This gives $m \ge \lfloor n/2 \rfloor$.
2. Give each vertex a word with four signs: the sign $k$ is 1 if the vertex is in $X_k$, 0 if it is in $Y_k$, and $*$ otherwise. The words of $1, \dots, 8$ are

$$ {*}111, \quad {*}000, \quad 1{*}10, \quad 110{*}, \quad 10{*}1, \quad 0{*}01, \quad 01{*}0, \quad 001{*} . $$

An edge is covered once for each place where one word has 1 and the other has 0. A check of the 28 pairs gives 1 or 3 such places. The edges $12$, $36$, $48$ and $57$ are covered three times, and the others once. As a test, $4 \cdot 9 = 36 = 24 + 3 \cdot 4$.

3. For $n = 3$ the bound is 1. But one biclique has no triangle, so it cannot cover the three edges of $K_3$. Two are enough by @thm:ldim-graham-pollak.
:::

::: solution exr:ldim-mod-six
1. For $k \equiv 0$ the entry on the diagonal is $f(k) \equiv (-1)(-2)(-3)(-4)(-5) = -120 \equiv 0 \pmod 6$. No factor is divisible by 6, but the product is. So we cannot say that the determinant is not 0.
2. Write $j$ in base 2 with the digits $j_0, j_1, \dots$. Modulo 2 we have $(1 + x)^{2^i} \equiv 1 + x^{2^i}$, so $(1 + x)^j \equiv \prod_i (1 + x^{2^i})^{j_i}$. The coefficient of $x^{2^i}$ is $j_i$. So $\binom{j}{2^i} \equiv j_i \pmod 2$, and $8 \mid j$ means $j_0 = j_1 = j_2 = 0$. In base 3 the same argument gives $\binom{j}{3^i} \equiv j_i \pmod 3$, and $9 \mid j$ means $j_0 = j_1 = 0$.
3. Let $E_r(x)$ be the sum of all products of $r$ different variables among $x_1, \dots, x_{71}$. If $x \in \{0, 1\}^{71}$ has $j$ ones, then $E_r(x) = \binom jr$. Let

$$ Q_2 = 1 - (1 - E_1)(1 - E_2)(1 - E_4), \qquad Q_3 = 1 - (1 - E_1^2)(1 - E_3^2) . $$

Then $Q_2$ is even exactly when $8 \mid j$. Modulo 3 each factor $1 - E_r^2$ is 0 or 1, so $Q_3$ is divisible by 3 exactly when $9 \mid j$. The degrees are 7 and 8. Put $Q = 3 Q_2 + 4 Q_3$. It is congruent to $Q_2$ modulo 2 and to $Q_3$ modulo 3. So $6 \mid Q(x)$ exactly when $72 \mid j$. Since $0 \le j \le 71$, this means $j = 0$.

4. For values 0 and 1 we can replace $z_i^e$ by $z_i$. So modulo 6 the polynomial is $\sum_I c_I \prod_{i \in I} z_i$, where $I$ runs over the subsets of $[71]$ with at most 8 elements and $c_I \in \{0, \dots, 5\}$. Let $S_w$ be the set of all triples $(I, u, c)$ with $1 \le c \le c_I$, where $u$ is the part of the word $w$ at the places in $I$. The words $w$ and $w'$ have a common triple $(I, u, c)$ exactly when they agree at all places in $I$. So $\lvert S_w \cap S_{w'} \rvert = \sum_I c_I \prod_{i \in I} z_i$.
5. For $w = w'$ all $z_i$ are 1, so $\lvert S_w \rvert = \sum_I c_I = k$ is the same for all words, and $k \equiv Q(0) \equiv 0 \pmod 6$. For $w \ne w'$ some $1 - z_i$ is 1, so the size of the intersection is not divisible by 6. In particular the sets are different, so $k > 0$. There are $q^{71}$ sets. The number $h$ of all triples is at most $5 \sum_{i \le 8} \binom{71}{i} q^i \le C q^8$ with $C = 5 \cdot 2^{71}$. So $\binom h5 \le h^5 \le C^5 q^{40}$, and this is smaller than $q^{71}$ for large $q$. The source uses higher powers of 2 and 3. Then the number of variables grows faster than the degree, and the number of sets is larger than each fixed power of $h$.
:::
