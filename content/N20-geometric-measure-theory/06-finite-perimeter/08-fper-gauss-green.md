---
title: Federer's theorem and the Gauss-Green formula
---

The reduced boundary is defined by the measure $D1_E$. Can we find it from the set $E$, without a derivative? We need only the density of $E$ at each point.

::: definition def:fper-essential (Points of density $t$, essential boundary)
Let $E \subset \mathbb{R}^n$ be measurable. For $0 \le t \le 1$ let
$$ E^{(t)} = \Big\{ x \in \mathbb{R}^n : \lim_{r \to 0} \frac{|E \cap B(x, r)|}{|B(x, r)|} = t \Big\} . $$ {#eq:fper-density-set}
The **essential boundary** of $E$ is $\partial^eE = \mathbb{R}^n \setminus (E^{(0)} \cup E^{(1)})$.
:::

The set $E^{(1)}$ is an interior in the sense of measure, and $E^{(0)}$ an exterior. These sets do not change if we change $E$ on a null set. By @thm:ldiff-density almost every point of $E$ is in $E^{(1)}$, and almost every other point is in $E^{(0)}$. So $|\partial^eE| = 0$. The quotient is continuous in $x$ and in $r$, so all these sets are Borel sets.

::: theorem thm:fper-federer (Federer)
Let $E \subset \mathbb{R}^n$ be measurable with locally finite perimeter in the open set $U$. Then
$$ \partial^*E \subset U \cap E^{(1/2)} \subset U \cap \partial^eE \qquad \text{and} \qquad \mathcal{H}^{n-1} \big( (U \cap \partial^eE) \setminus \partial^*E \big) = 0 . $$ {#eq:fper-federer}
:::

::: proof
For $n = 1$ all three sets consist of the end points of @prop:fper-line. Let $n \ge 2$. For $x \in \partial^*E$ part 1 of @thm:fper-degiorgi gives $|E_{x,r} \cap B(0, 1)| \to |H_\nu \cap B(0, 1)| = \frac{\omega_n}{2}$. So $x \in E^{(1/2)}$. The second inclusion is the definition of $\partial^eE$.

*The null set.* Let $V \Subset U$. The Borel set $V \cap \partial^*E$ has the finite measure $P(E; V)$ for $\mathcal{H}^{n-1}$. By @cor:hcov-density-bounds its density of dimension $n - 1$ is $0$ at $\mathcal{H}^{n-1}$-almost every $x \in V \setminus \partial^*E$. By @thm:fper-degiorgi this means $r^{1-n} P(E; B(x, r)) \to 0$. Let $x$ be such a point, and let $g(r) = \frac{|E \cap B(x, r)|}{|B(x, r)|}$. The relative isoperimetric inequality (@thm:fper-relative) gives
$$ \min \big( g(r), 1 - g(r) \big)^{(n-1)/n} \le C(n) \, \frac{P(E; B(x, r))}{(\omega_n r^n)^{(n-1)/n}} \to 0 . $$ {#eq:fper-dichotomy}
So for all small $r$ either $g(r) < \frac14$ or $g(r) > \frac34$. The function $g$ is continuous, so it cannot jump from one range to the other. It stays in one of them for all small $r$, and it tends to $0$ or to $1$. Hence $x \notin \partial^eE$. Countably many sets $V$ cover $U$.
:::

So the three boundaries are the same for the measure $\mathcal{H}^{n-1}$. They can differ as sets. For the square, $\partial^*Q$ and $Q^{(1/2)}$ are the open sides. A corner has the density $\frac14$, so it is in $\partial^eQ$ and in none of the other two. The point $0$ of the cusp in @ex:fper-corner has the density $0$, so it is in none of the three.

::: corollary cor:fper-gauss-green (Gauss-Green formula)
Let $E$ have locally finite perimeter in $U$. Then
$$ \int_E \operatorname{div} X \, dx = \int_{\partial^*E} X \cdot \nu_E \, d\mathcal{H}^{n-1} $$ {#eq:fper-gauss-green}
for every field $X$ on $U$ with compact support that is of class $C^1$ or Lipschitz. If $E$ is bounded with $P(E) < \infty$, then it holds for every $X \in C^1(\mathbb{R}^n; \mathbb{R}^n)$. The integral over $\partial^*E$ may be taken over $U \cap E^{(1/2)}$ or $U \cap \partial^eE$ too.
:::

::: proof
Put @eq:fper-structure into @eq:fper-normal, which holds for Lipschitz fields as well. For a bounded $E$ multiply $X$ by a cut-off function that is $1$ near the closure of $E$. The last sentence is @thm:fper-federer.
:::

This is the **Gauss-Green formula** for all sets of finite perimeter. The field $X(x) = x$ gives $n |E| = \int_{\partial^*E} x \cdot \nu_E \, d\mathcal{H}^{n-1}$ for a bounded set $E$.

There is a converse, which we state without a proof: if $\mathcal{H}^{n-1}(K \cap \partial^eE) < \infty$ for every compact $K \subset U$, then $E$ has locally finite perimeter in $U$. So the density of a set decides if its perimeter is finite. Federer proved it for sets in $\mathbb{R}^n$ [@federer1969]. The form in $U$ follows: for a ball $B$ with closure in $U$ use it for $E \cap B$, since $\partial^e(E \cap B) \subset (\overline{B} \cap \partial^eE) \cup \partial B$.

## Union and intersection

@fig:fper-union shows two sets with parts of their boundaries. A part of $\partial^*E$ that lies inside $F$ belongs to the boundary of $E \cap F$, and a part outside $F$ belongs to $E \cup F$. A common part with opposite normals belongs to none of them.

::: figure fig:fper-union {fig=n20-fper-union width=0.95}
(a) A square $E$ and a disc $F$. The outer line is the boundary of $E \cup F$, and the inner line is the boundary of $E \cap F$. Together they have the length $P(E) + P(F)$. (b) Two squares with one side in common. The union does not have this side, and $E \cap F$ is a null set.
:::

::: proposition prop:fper-union (Union and intersection)
For measurable sets $E$ and $F$ and each open set $U$
$$ P(E \cup F; U) + P(E \cap F; U) \le P(E; U) + P(F; U) . $$ {#eq:fper-union}
:::

::: proof
We may assume that the right side is finite. Let $u_h$ and $v_h$ approximate $1_E$ and $1_F$ in $U$ as in @thm:fper-approximation. Let $M_h = \max(u_h, v_h)$ and $m_h = \min(u_h, v_h)$. These functions are Lipschitz on compact subsets of $U$. On the open sets $\{u_h > v_h\}$ and $\{u_h < v_h\}$ the gradients of $M_h$ and $m_h$ are those of $u_h$ and $v_h$ in some order. At almost every point of $\{u_h = v_h\}$ we have $\nabla u_h = \nabla v_h$, because the points of this set with $\nabla(u_h - v_h) \ne 0$ form a surface of class $C^\infty$, which is a null set. So
$$ |\nabla M_h| + |\nabla m_h| = |\nabla u_h| + |\nabla v_h| \qquad \text{almost everywhere in } U . $$ {#eq:fper-max-min}
Moreover $M_h \to \max(1_E, 1_F) = 1_{E \cup F}$ and $m_h \to 1_{E \cap F}$ in $L^1_{\mathrm{loc}}(U)$, because $|\max(a, b) - \max(a', b')| \le |a - a'| + |b - b'|$, and the same holds for the minimum. With @prop:fper-semicontinuous
$$ P(E \cup F; U) + P(E \cap F; U) \le \liminf_{h \to \infty} \int_U \big( |\nabla M_h| + |\nabla m_h| \big) \, dx = P(E; U) + P(F; U) . $$
:::

With complements the same bound holds for $E \setminus F = E \cap (\mathbb{R}^n \setminus F)$. By induction $P(E_1 \cup \dots \cup E_k) \le P(E_1) + \dots + P(E_k)$.

::: example ex:fper-dense (A dense set of small perimeter)
Let $q_1, q_2, \dots$ be the points of $\mathbb{R}^2$ with rational coordinates, and let
$$ E = \bigcup_{j \ge 1} B(q_j, 2^{-j}) . $$ {#eq:fper-dense}
For the finite unions $E_m = \bigcup_{j \le m} B(q_j, 2^{-j})$ we have $P(E_m) \le \sum_{j \le m} 2\pi 2^{-j} < 2\pi$. The rest satisfies $|E \setminus E_m| \le \sum_{j > m} \pi 4^{-j} \to 0$. So $E_m \to E$, and by @prop:fper-semicontinuous
$$ P(E) \le \liminf_{m \to \infty} P(E_m) \le 2\pi , \qquad |E| \le \sum_{j \ge 1} \pi 4^{-j} = \tfrac\pi3 . $$
But $E$ is open and dense. So its topological boundary is $\mathbb{R}^2 \setminus E$, a set of infinite area. The reduced boundary has a length of at most $2\pi$, and it is the length that the Gauss-Green formula sees. @fig:fper-dense shows the first discs of such a set in a square.
:::

::: figure fig:fper-dense {fig=n20-fper-dense width=0.85}
Discs of the radii $2^{-j}$, $j \ge 3$, around points of a dense set in a square. The first ten are drawn, and the light dots are centers of further discs. All further discs together have an area of less than $10^{-7}$. The closure of the union of all the discs contains the whole square.
:::

::: check chk:fper-gauss-green
1. Which of the three boundaries contains the corner of a triangle?
2. Let $E$ and $F$ be complements of each other in $\mathbb{R}^n$. What are the two sides of @eq:fper-union?
3. Give a point of the topological boundary of the set $E$ in @ex:fper-dense that lies in $E^{(0)}$. Are there many?
:::
