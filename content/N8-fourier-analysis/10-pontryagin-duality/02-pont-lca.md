---
title: Locally compact abelian groups
---

A [[topological-group|topological group]] is a group with a topology for which the group operations are continuous (@def:spq-topological-group). To integrate we need many functions of compact support, and so we ask that the space is [[locally-compact|locally compact]].

::: definition def:pont-lca (LCA group)
A **locally compact abelian group**, or LCA group, is an abelian topological group whose topology is Hausdorff and locally compact.
:::

We write $G$ additively, with the neutral element $0$. The translate of a function $f$ on $G$ by $h \in G$ is $\tau_h f(x) = f(x - h)$.

The **circle group** $\mathbb{T}$ is the group $\mathbb{R}/2\pi\mathbb{Z}$ with the quotient topology. The map $\theta \mapsto e^{i\theta}$ identifies it with the group of the complex numbers of modulus $1$ under multiplication, which is the circle group of A3 and N6. A point of $\mathbb{T}$ has therefore two names, the angle $\theta$ and the number $e^{i\theta}$. For points we add angles as before. For the values of a wave we use the complex number, so a map into $\mathbb{T}$ is a function with values of modulus $1$.

::: example ex:pont-groups (Examples)
1. The groups $\mathbb{R}^n$, $\mathbb{T}$ and $\mathbb{Z}$ are LCA groups. So is every finite abelian group, and more generally every abelian group with the discrete topology.
2. If $G$ and $H$ are LCA groups, so is $G \times H$. In particular the torus $\mathbb{T}^m$ and the groups $\mathbb{R}^n \times \mathbb{T}^m \times \mathbb{Z}^k \times F$ with $F$ finite are LCA groups.
3. Any product of compact groups, such as $\mathbb{T}^{\mathbb{N}}$, is a compact group by Tychonoff's theorem (@thm:tych-tychonoff). The product $\mathbb{R}^{\mathbb{N}}$ is not locally compact, since every neighbourhood of $0$ contains a closed line.
4. The group $\mathbb{Q}$ with the topology of $\mathbb{R}$ is not locally compact. With the discrete topology it is an LCA group.
5. For each prime $p$ number theory uses the field $\mathbb{Q}_p$ of the $p$-adic numbers. Its additive group is an LCA group in which $0$ has arbitrarily small compact open subgroups. Nothing in this volume depends on it.
:::

@fig:pont-groups shows the four groups of Section 10.1. Two of them are compact, and two are discrete.

::: figure fig:pont-groups {fig=n8-pont-groups width=0.95}
The groups $\mathbb{R}$ and $\mathbb{Z}$ (left) and $\mathbb{T}$ and $\mathbb{Z}/8\mathbb{Z}$ (right), with a neighbourhood of $0$ in the accent colour. In $\mathbb{R}$ and $\mathbb{T}$ it is the set of the points at distance less than $\frac12$. In the discrete groups the point $0$ is open. The groups on the right are compact.
:::

## The Haar measure

By @thm:rmk-haar every LCA group $G$ has a [[haar-measure|Haar measure]] $\mu$, a Radon measure $\mu \ne 0$ with $\mu(h + E) = \mu(E)$. Any other Haar measure is $c\mu$ with $c > 0$. N6 states this theorem without proof [@haar1933; @weil1940], and we use it in the same way. For our examples the measure is explicit. We take Lebesgue measure on $\mathbb{R}^n$, the measure $\frac{d\theta}{2\pi}$ on $\mathbb{T}$, and counting measure on a discrete group unless we say otherwise. We write $dx$ for a fixed Haar measure of $G$ and $L^p(G)$ for its complex $L^p$ spaces.

Three facts follow from the definition.

- A nonempty open set $U$ has $\mu(U) > 0$. Otherwise each compact set, covered by finitely many translates of $U$, has measure $0$, and then $\mu = 0$ by inner regularity. So two continuous functions that agree almost everywhere are equal.
- The measure is invariant under $x \mapsto -x$. Indeed $E \mapsto \mu(-E)$ is a Haar measure, so it is $c\mu$. If $K$ is a compact neighbourhood of $0$, then $E = K \cup (-K)$ has $0 < \mu(E) = \mu(-E) = c\mu(E) < \infty$, and $c = 1$.
- If a point has positive measure, then $G$ is discrete. All points then have the same mass, so a compact set, which has finite measure, is finite. Some neighbourhood of $0$ is then a finite Hausdorff space, and $\{0\}$ is open.

We write $C_c(G)$ for the complex functions $f + ig$ with $f, g$ continuous of compact support. They are dense in $L^1(G)$ by @thm:rmk-cc-dense.

::: lemma lem:pont-translation (Translation is continuous)
1. Let $f \in C_c(G)$ and $\varepsilon > 0$. There is a neighbourhood $U$ of $0$ with $|f(x - h) - f(x)| < \varepsilon$ for all $x \in G$ and $h \in U$.
2. Let $f \in L^1(G)$. Then $h \mapsto \tau_h f$ is a continuous map from $G$ to $L^1(G)$, and $\lVert \tau_h f \rVert_1 = \lVert f \rVert_1$.
:::

::: proof
1. Let $A = \operatorname{supp} f$ and let $W$ be a compact neighbourhood of $0$. For $h \in W$ the difference vanishes unless $x$ is in the compact set $A' = A \cup (A + W)$. The set of the pairs $(x, h)$ with $|f(x - h) - f(x)| < \varepsilon$ is open and contains $A' \times \{0\}$. By the tube lemma (@thm:tcpt-tube) it contains $A' \times U$ for some neighbourhood $U \subseteq W$ of $0$.
2. The norms agree since the measure is invariant. If $f \in C_c(G)$, part 1 gives $\lVert \tau_h f - f \rVert_1 \le \varepsilon \mu(A')$ for $h \in U$. A general $f$ has a $g \in C_c(G)$ with $\lVert f - g \rVert_1 < \varepsilon$, and then $\lVert \tau_h f - f \rVert_1 \le 2\varepsilon + \lVert \tau_h g - g \rVert_1$. Continuity at any $h_0$ follows from $\lVert \tau_h f - \tau_{h_0} f \rVert_1 = \lVert \tau_{h - h_0} f - f \rVert_1$.
:::

## Convolution

On $\mathbb{R}^n$ the convolution of two integrable functions is defined by Fubini's theorem (@thm:fub-fubini). That theorem needs σ-finite measures, and it needs $f(x - y) g(y)$ to be measurable for the product σ-algebra. Both can fail on a large group, such as $\mathbb{R}$ with the discrete topology. So we start with $C_c(G)$, where the integral is a limit of finite sums, and extend by density.

::: lemma lem:pont-sums (Convolution as a limit of sums)
Let $f, g \in C_c(G)$. Then $(f * g)(x) = \int_G f(x - y) g(y) \, dy$ defines a function $f * g \in C_c(G)$. For each $\varepsilon > 0$ and each neighbourhood $V$ of $0$ there are points $y_1, \dots, y_m$ and functions $h_1, \dots, h_m \in C_c(G)$ with $h_j \ge 0$, $\operatorname{supp} h_j \subseteq y_j + V$ and $\sum_j h_j = 1$ on $\operatorname{supp} g$, such that
$$ \Big\lVert f * g - \sum_{j=1}^m c_j \, \tau_{y_j} f \Big\rVert_1 \le \varepsilon , \qquad c_j = \int_G g h_j \, dy . $$ {#eq:pont-sums}
:::

::: proof
Let $A$ and $B$ be the supports of $f$ and $g$, and let $\delta > 0$. Take $U$ from part 1 of @lem:pont-translation for $f$ and $\delta$. Then $|f(x - h - y) - f(x - y)| < \delta$ for $h \in U$, so $f * g$ is continuous. It vanishes outside the compact set $A + B$. Let $W$ be a compact neighbourhood of $0$ inside $U \cap V$. Finitely many of the interiors of $y + W$, $y \in B$, cover $B$, and @prop:rmk-partition-unity gives functions $h_j$ with sum $1$ on $B$ and support in $y_j + W$. For $y \in y_j + W$ we have $|f(x - y) - f(x - y_j)| < \delta$. Hence
$$ \Big| (f * g)(x) - \sum_j c_j f(x - y_j) \Big| \le \sum_j \int_G |f(x - y) - f(x - y_j)| \, |g(y)| \, h_j(y) \, dy \le \delta \lVert g \rVert_1 $$
for every $x$. Both functions on the left vanish outside the compact set $A + B + W_0$, where $W_0$ is a fixed compact neighbourhood of $0$ that contains $W$. So the norm in @eq:pont-sums is at most $\delta \lVert g \rVert_1 \, \mu(A + B + W_0)$, and we choose $\delta$ small.
:::

::: proposition prop:pont-l1-algebra (The algebra $L^1(G)$)
1. For $f, g \in C_c(G)$ we have $f * g = g * f$ and $\lVert f * g \rVert_1 \le \lVert f \rVert_1 \lVert g \rVert_1$. The product extends in exactly one way to a continuous product on $L^1(G)$, and $L^1(G)$ is then a commutative [[banach-algebra|Banach algebra]].
2. If $f \in L^1(G)$ and $g \in C_c(G)$, then $f * g$ is the continuous function $x \mapsto \int_G f(y) g(x - y) \, dy$.
3. The algebra $L^1(G)$ has a unit if and only if $G$ is discrete.
:::

::: proof
1. The substitution $y \mapsto x - y$ gives $f * g = g * f$. In @eq:pont-sums we have $\sum_j |c_j| \le \int |g| \sum_j h_j = \lVert g \rVert_1$, so $\lVert f * g \rVert_1 \le \varepsilon + \lVert g \rVert_1 \lVert f \rVert_1$ for every $\varepsilon$. A bounded bilinear map on the dense subspace $C_c(G)$ extends to $L^1(G)$, and the bound and commutativity pass to the limit. Let $f, g, k \in C_c(G)$. The proof of @lem:pont-sums gives points $z_l$ and numbers $d_l$ that serve both for $(f * g) * k$ and for $g * k$. Since $f * \tau_z g = \tau_z (f * g)$, both $(f * g) * k$ and $f * (g * k)$ are limits of the sums $\sum_l d_l \tau_{z_l} (f * g)$. So the product is associative.
2. Let $f_n \in C_c(G)$ with $f_n \to f$ in $L^1(G)$. The functions $f_n * g$ converge in $L^1(G)$ to $f * g$. They converge uniformly to the integral in the claim, with an error of at most $\lVert f_n - f \rVert_1 \sup |g|$. So the two limits agree.
3. If $G$ is discrete with the mass $m$ at each point, then $\frac1m$ at $0$ and $0$ elsewhere is a unit. Suppose now that $G$ is not discrete and that $u$ is a unit. Points have measure $0$, so by dominated convergence and regularity there is an open $V \ni 0$ with $\int_V |u| < 1$. By @thm:rmk-urysohn-lch there is a continuous $g$ with $g(0) = 1$, $0 \le g \le 1$ and compact support in $V \cap (-V)$. By part 2, $u * g = g$ everywhere, but $|(u * g)(0)| = \big| \int u(y) g(-y) \, dy \big| \le \int_V |u| < 1$, a contradiction.
:::

When $G$ has a countable base, as all our explicit examples do, Fubini's theorem applies, and $f * g$ is given by the integral for almost every $x$, as in N6. On $\mathbb{T}$ the measure $\frac{d\theta}{2\pi}$ gives the convolution of Chapter 1. On $\mathbb{Z}/N\mathbb{Z}$ with counting measure $f * g$ is a sum, so it is $N$ times the convolution of Chapter 9, which is a mean.

::: check chk:pont-lca
1. Which of the groups $\mathbb{Z}$, $\mathbb{T}^2$, $\mathbb{R} \times \mathbb{Z}/2\mathbb{Z}$ are compact, and which are discrete?
2. What is the unit of $L^1(\mathbb{Z}/N\mathbb{Z})$ when each point has the mass $\frac1N$?
3. Compute $f * f$ on $\mathbb{R}$ for $f = 1$ on $[0, 1]$ and $0$ elsewhere.
:::
