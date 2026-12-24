---
title: The regularity theorem
---

We come to the main theorem of this volume. Two results of Chapter 11 reduce the regularity of all minimizers to a question about cones. Section 12.4 answers the question.

Recall the cones of Chapter 11. A *singular minimizing cone* in $\mathbb{R}^k$ is a perimeter minimizer $C$ in $\mathbb{R}^k$ that is a cone with vertex $0$ and has $0 \in \operatorname{sing} C$.

::: proposition prop:scon-no-cone (No singular cones below dimension eight) {lean="none: Mathlib has no sets of finite perimeter"}
For $2 \le k \le 7$ there is no singular minimizing cone in $\mathbb{R}^k$.
:::

::: proof
Suppose that there is one, and let $k$ be the smallest dimension with a singular minimizing cone $C$. By @prop:mnsr-cones-low we have $k \ge 4$.

*The vertex is the only singular point.* No $\mathbb{R}^j$ with $2 \le j < k$ has a singular minimizing cone. So @thm:mnsr-dimension-reduction applies with $N = k$ to the minimizer $C$ in $\mathbb{R}^k$: the set $\operatorname{sing} C$ is discrete. It is also a cone. If it contained a point $x \ne 0$, it would contain the ray through $x$, and this is not discrete. So $\operatorname{sing} C = \{0\}$.

*The rest is flat.* Let $M = \operatorname{reg} C$, the boundary of $C$ without $0$. It is not empty, since otherwise $1_C$ would be constant almost everywhere, and the boundary would be empty. The set $\Sigma = M \cap S^{k-1}$ is compact. The normal of $M$ at a point $x$ is orthogonal to $x$, so $\Sigma$ is a smooth hypersurface of the sphere, and $M$ is the cone over it. By @prop:scon-minimizer-stable $M$ is a stable minimal hypersurface. Since $4 \le k \le 7$, @thm:scon-stable-cones gives $M = P \setminus \{0\}$ with a hyperplane $P$.

*The contradiction.* The boundary of $C$ is $P$. On each of the two open sides of $P$ the function $1_C$ is constant almost everywhere. The two constants are different, since otherwise the boundary would be empty. So $C$ is a half-space, up to a null set, and $0$ is a regular point. This contradicts $0 \in \operatorname{sing} C$.
:::

::: theorem thm:scon-regularity (Regularity of perimeter minimizers) {lean="none: Mathlib has no sets of finite perimeter"}
Let $n \ge 2$, and let $E$ be a perimeter minimizer in an open set $U \subset \mathbb{R}^n$. The representative of $E$ is chosen so that its boundary is the support of $\lvert D 1_E \rvert$.

1. If $n \le 7$, the boundary of $E$ in $U$ is a hypersurface of class $C^\infty$, and $E$ lies on one side of it near each point.
2. If $n = 8$, the singular set $\operatorname{sing} E$ is closed in $U$ and has no limit point in $U$. So each compact subset of $U$ contains at most finitely many singular points.
3. If $n \ge 9$, the Hausdorff dimension of $\operatorname{sing} E$ is at most $n - 8$.

In all cases the rest of the boundary in $U$ is a stable minimal hypersurface of class $C^\infty$, or it is empty.
:::

::: proof
By @prop:scon-no-cone the hypothesis of @thm:mnsr-dimension-reduction holds with $N = 8$. The three cases $n < N$, $n = N$ and $n > N$ of that theorem are the three claims. For $n \le 7$ the singular set is empty, so every boundary point in $U$ is regular, and this is claim 1. The last sentence is @prop:scon-minimizer-stable.
:::

@fig:scon-singular shows the bound for the dimension.

::: figure fig:scon-singular {fig=n20-scon-singular width=0.8}
The bound for the dimension of the singular set of a perimeter minimizer in $\mathbb{R}^n$. For $n \le 7$ the set is empty. From $n = 8$ on the bound is $n - 8$. The boundary itself has the dimension $n - 1$, so the difference is always $7$.
:::

The theorem has a long list of authors: De Giorgi and Reifenberg for the first regularity results, Fleming, De Giorgi, Almgren and Simons for the cones, and Federer for the dimension of the singular set [@dephilippispaolini2009; @fleming1962; @degiorgi1965; @almgren1966; @simons1968; @federer1970]. Let us collect which part of the proof does what.

- The theorem on small excess (@thm:mnsr-epsilon) says that a boundary that is nearly flat in a ball is smooth in a smaller ball. So a singular point is a point where no magnification looks flat.
- Monotonicity and compactness (@thm:mnsr-cones) turn magnifications at a point into minimizing cones.
- Dimension reduction removes all singular points of the cone except the vertex.
- Stability and the identity of Simons remove the vertex, for $n \le 7$.

::: example ex:scon-soap (What the theorem does not cover)
The three half-planes that meet along a line with angles of $120°$ are a model of soap films. They are singular along a line in $\mathbb{R}^3$. This does not contradict @thm:scon-regularity: the three half-planes are not the boundary of *one* set $E$, since three regions meet at the line. The theorem also speaks of least area among all sets and not of surfaces that are only stationary. The cone over $S^1 \times S^1$ in $\mathbb{R}^4$ is stationary and singular.
:::

The claim for $n = 8$ is stronger than "the dimension is at most $0$", since a set of dimension $0$ can be uncountable or dense. The next section shows that the number $8$ cannot be improved.

::: check chk:scon-regularity
1. Why does the proof take the smallest dimension with a singular cone?
2. What does the theorem say about the measure $\mathcal{H}^{n-7}(\operatorname{sing} E)$ for $n \ge 9$?
3. Let $E$ be a minimizer in $\mathbb{R}^8$ and a cone with vertex $0$. Show that $\operatorname{sing} E \subset \{0\}$.
:::
