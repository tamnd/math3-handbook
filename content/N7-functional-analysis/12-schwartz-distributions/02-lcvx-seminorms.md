---
title: Seminorms and locally convex spaces
---

The functions $p_k$ of Section 12.1 have all the properties of a norm except one: a nonzero vector may have the value $0$.

::: definition def:lcvx-seminorm (Seminorm)
A **seminorm** on a complex (or real) vector space $X$ is a function $p : X \to [0, \infty)$ with
$$ p(x + y) \le p(x) + p(y) \quad \text{and} \quad p(\lambda x) = |\lambda| \, p(x) \qquad (x, y \in X , \ \lambda \in \mathbb{C}) . $$
A family $\mathcal{P}$ of seminorms on $X$ is separating if for each $x \ne 0$ there is a $p \in \mathcal{P}$ with $p(x) \ne 0$.
:::

::: lean def:lcvx-seminorm
:::

Section 4.2 met seminorms in the complex Hahn-Banach theorem. Each seminorm has $p(0) = 0$ and $|p(x) - p(y)| \le p(x - y)$, and its kernel $\{ x : p(x) = 0 \}$ is a subspace. A maximum of finitely many seminorms is a seminorm.

## The topology of a family of seminorms

Let $\mathcal{P}$ be a family of seminorms on $X$. For $x \in X$, finitely many $p_1, \dots, p_k \in \mathcal{P}$ and $r > 0$, let
$$ U(x; p_1, \dots, p_k; r) = \{ y \in X : \max_{i \le k} p_i(y - x) < r \} . $$ {#eq:lcvx-basic}
Call $G \subseteq X$ open if each $x \in G$ has a set @eq:lcvx-basic inside $G$. Two sets @eq:lcvx-basic at $x$ contain a third, with the union of the lists and the smaller radius. A point $y$ of @eq:lcvx-basic has $U(y; p_1, \dots, p_k; r - s)$ inside it, where $s = \max_i p_i(y - x)$. So the open sets form a topology, and the sets @eq:lcvx-basic are open.

@fig:lcvx-seminorms shows two seminorms on $\mathbb{R}^2$. The set $p_1 < 1$ for $p_1(x) = |x_1|$ is a strip, since $p_1$ vanishes on the $x_2$ axis. For $p_2(x) = \frac12 (|x_1| + |x_2|)$ it is a square, and for $\max(p_1, p_2)$ a hexagon.

::: figure fig:lcvx-seminorms {fig=n7-lcvx-seminorms width=0.95}
Left: the strip where $|x_1| < 1$. Middle: the square where $\frac12 (|x_1| + |x_2|) < 1$. Right: the set where both inequalities hold. Each set is convex and symmetric about $0$.
:::

::: definition def:lcvx-locally-convex (Locally convex space)
A **topological vector space** is a complex (or real) vector space with a Hausdorff topology in which the addition $X \times X \to X$ and the multiplication by scalars $\mathbb{C} \times X \to X$ (or $\mathbb{R} \times X \to X$) are continuous. A **locally convex space** is a complex (or real) vector space $X$ with a separating family $\mathcal{P}$ of seminorms and the topology of $\mathcal{P}$.
:::

::: lean def:lcvx-locally-convex
:::

A locally convex space is a topological vector space. For $x \ne y$ choose $p \in \mathcal{P}$ with $p(x - y) > 0$. Then $U(x; p; r)$ and $U(y; p; r)$ with $r = \frac12 p(x - y)$ are disjoint. The operations are continuous, since
$$ p((x + y) - (x_0 + y_0)) \le p(x - x_0) + p(y - y_0) , $$
$$ p(\lambda x - \lambda_0 x_0) \le |\lambda - \lambda_0| \, \big( p(x_0) + p(x - x_0) \big) + |\lambda_0| \, p(x - x_0) . $$
A sequence $x_j \to x$ exactly when $p(x_j - x) \to 0$ for each $p \in \mathcal{P}$. Each set @eq:lcvx-basic is convex, which gives the name.

::: example ex:lcvx-spaces (Locally convex spaces)
1. A normed space, with the family $\{ \lVert \cdot \rVert \}$.
2. $C(\mathbb{R})$ with the seminorms $p_k$ of Section 12.1. The topology is the topology of compact convergence of G1.
3. $C^\infty[0, 1]$ with the norms $q_k$ of Section 12.1.
4. The space $\mathbb{R}^{\mathbb{N}}$ of all real sequences, with real scalars and $p_n(x) = |x_n|$. A sequence converges exactly when each coordinate converges, so this is the product topology.
5. For a normed space $X$, the seminorms $x \mapsto |f(x)|$ with $f \in X^*$ give the weak topology (@def:wtop-weak), and the seminorms $f \mapsto |f(x)|$ on $X^*$ give the weak-star topology (@def:wtop-weak-star).
:::

## Continuous linear maps

::: proposition prop:lcvx-continuity (Continuity by seminorms)
Let $X$ and $Y$ be locally convex spaces with the families $\mathcal{P}$ and $\mathcal{Q}$, and let $T : X \to Y$ be linear. The following are equivalent.

1. $T$ is continuous.
2. $T$ is continuous at $0$.
3. For each $q \in \mathcal{Q}$ there are a constant $C$ and finitely many $p_1, \dots, p_k \in \mathcal{P}$ with
$$ q(T x) \le C \max_{i \le k} p_i(x) \qquad (x \in X) . $$ {#eq:lcvx-bound}
:::

::: proof
Part 1 gives part 2. Assume part 2, and let $q \in \mathcal{Q}$. The preimage of $\{ y : q(y) < 1 \}$ contains a set $U(0; p_1, \dots, p_k; r)$. Let $m = \max_i p_i(x)$. If $m > 0$, then $t x$ with $t = r/(2 m)$ lies in that set, so $q(T x) < 1/t = 2 m / r$. If $m = 0$, then $q(T x) < 1/t$ for each $t > 0$, so $q(T x) = 0$. This is @eq:lcvx-bound with $C = 2/r$.

Assume part 3, and let $U(T x; q_1, \dots, q_l; r)$ be a basic set. Write the bounds @eq:lcvx-bound for $q_1, \dots, q_l$ with one constant $C > 0$ and one list $p_1, \dots, p_k$. If $\max_i p_i(y - x) < r/C$, then $q_j(T y - T x) < r$ for each $j$. So $T$ is continuous at $x$.
:::

::: lean prop:lcvx-continuity
:::

So a linear functional $f$ on $X$ is continuous exactly when $|f(x)| \le C \max_{i \le k} p_i(x)$ for some $C$ and $p_i \in \mathcal{P}$. The same argument shows that a seminorm $q$ on $X$ is continuous exactly when $q \le C \max_{i \le k} p_i$. The continuous linear functionals on $X$ form the dual $X'$.

## The Hahn-Banach theorem

The proofs of Section 4.6 use the norm in one place: a ball inside an open convex set bounds its gauge. A basic set does the same job.

::: theorem thm:lcvx-hahn-banach (Hahn-Banach theorem in a locally convex space)
Let $X$ be a locally convex space with the family $\mathcal{P}$.

1. Let $M$ be a subspace of $X$, and let $g$ be a linear functional on $M$ with $|g(x)| \le C \max_{i \le k} p_i(x)$ for $x \in M$, where $p_1, \dots, p_k \in \mathcal{P}$. Then $g$ has an extension $f \in X'$ with the same bound on $X$.
2. Let $A$ be a nonempty closed convex subset of $X$, and let $x_0 \notin A$. Then there is an $f \in X'$ with $\sup_{x \in A} \operatorname{Re} f(x) < \operatorname{Re} f(x_0)$.
3. For each $x \ne 0$ there is an $f \in X'$ with $f(x) \ne 0$.
:::

::: proof
Part 1. The function $C \max_i p_i$ is a seminorm on $X$. By @thm:hahn-complex, $g$ has a linear extension $f$ with $|f| \le C \max_i p_i$ on $X$, and $f \in X'$ by @prop:lcvx-continuity.

Part 2. First let $V$ be an open convex set with $0 \in V$ and $x_0 \notin V$. The proof of @lem:hahn-point-open carries over, for $X$ as a real space, with two changes. $V$ contains a basic set $U(0; p_1, \dots, p_k; r)$ in place of a ball, so the gauge has $p_V \le \max_i p_i / r$. Also $V = \{ p_V < 1 \}$, since $V$ is open. The real functional $F$ of that proof has $F \le p_V$, so $|F| \le \max_i p_i / r$, and $F(x) < F(x_0)$ for $x \in V$. Then $f(x) = F(x) - i F(i x)$ is in $X'$, with $\operatorname{Re} f = F$.

Now let $A$ be closed, and translate so that $0 \in A$. There are $p_1, \dots, p_k$ and $\eta > 0$ with $U(x_0; p_1, \dots, p_k; \eta) \cap A = \emptyset$. Let $W = U(0; p_1, \dots, p_k; \eta)$. Then $V = A + W$ is open, convex, contains $0$ and not $x_0$. The first step gives $f$ with $\operatorname{Re} f(a) + \operatorname{Re} f(w) < \operatorname{Re} f(x_0)$ for $a \in A$ and $w \in W$. Since $f \ne 0$ and $W$ is absorbing, $s = \sup_W \operatorname{Re} f > 0$, and $\sup_A \operatorname{Re} f \le \operatorname{Re} f(x_0) - s$.

Part 3. Choose $p \in \mathcal{P}$ with $p(x) > 0$, and apply part 1 to $M = \mathbb{C} x$ and $g(t x) = t \, p(x)$, which has $|g(t x)| = p(t x)$.
:::

::: lean thm:lcvx-hahn-banach
:::

## A space with no continuous norm

::: corollary cor:lcvx-no-norm (A space with no continuous norm)
No norm on $\mathbb{R}^{\mathbb{N}}$ is continuous for the product topology. So no norm gives the product topology.
:::

::: proof
Let $\lVert \cdot \rVert$ be a continuous norm. By the remark after @prop:lcvx-continuity, $\lVert x \rVert \le C \max_{n \le N} |x_n|$ for some $C$ and $N$. The unit vector $e_{N + 1}$ has $\max_{n \le N} |(e_{N + 1})_n| = 0$, so $\lVert e_{N + 1} \rVert = 0$, which is false for a norm. A norm that gives the topology is continuous for it, so no norm gives it.
:::

::: lean cor:lcvx-no-norm
:::

The same proof works for $C(\mathbb{R})$, with a nonzero $g$ that vanishes on $[-k, k]$. The space $C^\infty[0, 1]$ has continuous norms, the $q_k$, but still no norm gives its topology (@exr:lcvx-smooth-no-norm).

::: check chk:lcvx-seminorms
1. Is $p(x) = |x_1 - x_2|$ a seminorm on $\mathbb{R}^2$? Describe the set $p < 1$.
2. On $C(\mathbb{R})$, show that $T g(x) = g(2 x)$ is continuous, with a bound @eq:lcvx-bound.
3. On $C(\mathbb{R})$, is the functional $g \mapsto \int_0^5 g(x) \, dx$ continuous? Give $C$ and the seminorm.
:::
