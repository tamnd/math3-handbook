---
title: First uses
---

This section draws three consequences of the Baire category theorem. A complete space without isolated points is uncountable. The rationals are not a $G_\delta$ set. And no function on $\mathbb{R}$ is continuous exactly at the rational points, though Thomae's function of N1 is continuous exactly at the irrational points.

## Complete spaces without isolated points

::: proposition prop:baire-perfect-uncountable (Complete spaces without isolated points)
Let $X$ be a nonempty complete metric space in which no point is isolated. Then $X$ is uncountable.
:::

::: proof
Suppose that $X$ is countable, say $X = \{ a_1, a_2, a_3, \dots \}$, with a finite list if $X$ is finite. Each set $\{a_n\}$ is nowhere dense, since $a_n$ is not isolated (@ex:baire-nowhere-dense, part 6). So $X$ is a countable union of nowhere dense sets, that is, meagre in itself. This contradicts part 2 of @cor:baire-category.
:::

::: lean prop:baire-perfect-uncountable
:::

This is the argument of @sec:cmpl-nested in the language of category. With $X = \mathbb{R}$ it proves again that $\mathbb{R}$ is uncountable. The Cantor set is closed in $\mathbb{R}$, so it is complete, and it has no isolated point. Each point $x$ of $C$ has the ternary digits $0$ and $2$ (@prop:cpt-cantor-digits), and a change of the $n$th digit gives a point of $C$ at the distance $2 \cdot 3^{-n}$ from $x$. So the proposition proves again that $C$ is uncountable.

The proof gives more. In a complete space without isolated points, a countable set is meagre, so its complement is residual, and in particular dense. The same holds in each nonempty open set of the space.

## The rationals are not a G-delta set

::: proposition prop:baire-rationals (The rationals are not a G-delta set)
The set $\mathbb{Q}$ is not a $G_\delta$ set of $\mathbb{R}$. So the set of the irrational numbers is not an $F_\sigma$ set of $\mathbb{R}$.
:::

::: proof
Suppose that $\mathbb{Q} = \bigcap_n U_n$ with each $U_n$ open in $\mathbb{R}$. Each $U_n$ contains $\mathbb{Q}$, so it is dense. For each rational $q$ the set $V_q = \mathbb{R} \setminus \{q\}$ is open and dense. The family of all the $U_n$ and all the $V_q$ is countable, and its intersection is
$$ \bigcap_n U_n \cap \bigcap_{q \in \mathbb{Q}} V_q = \mathbb{Q} \setminus \mathbb{Q} = \varnothing . $$
This contradicts @thm:baire-category, since $\mathbb{R}$ is complete. The second claim follows by taking complements.
:::

::: lean prop:baire-rationals
:::

The same proof shows that a countable dense subset of a complete space without isolated points is never a $G_\delta$ set. The rationals are a meagre $F_\sigma$ set, and the irrationals are a residual $G_\delta$ set. The two classes of sets in @sec:baire-meagre behave differently on the two sides.

## The points of continuity

Let $f \colon X \to Y$ be a map between metric spaces. We show that the set of points where $f$ is continuous is a $G_\delta$ set. The idea is to measure, at each point, how much $f$ varies near it. Chapter 13 gives this quantity a name and uses it for integrals. Here we need only the sets where it is less than $1/n$.

::: theorem thm:baire-continuity-points (The points of continuity form a G-delta set)
Let $f \colon X \to Y$ be a map between metric spaces. For $n \ge 1$ let $G_n$ be the set of the points $x \in X$ for which some $r > 0$ satisfies
$$ d(f(y), f(z)) < \tfrac1n \qquad \text{for all } y, z \in B(x, r) . $$ {#eq:baire-small-variation}
Then each $G_n$ is open, and $f$ is continuous at $x$ exactly when $x \in \bigcap_n G_n$. In particular the set of the points of continuity of $f$ is a $G_\delta$ set of $X$.
:::

::: proof
Let $x \in G_n$, with $r$ as in @eq:baire-small-variation, and let $x' \in B(x, r)$. The ball $B(x', r - d(x, x'))$ lies in $B(x, r)$ by the triangle inequality, so @eq:baire-small-variation holds at $x'$ with the radius $r - d(x, x')$. So $B(x, r) \subseteq G_n$, and $G_n$ is open.

Let $f$ be continuous at $x$, and let $n \ge 1$. There is an $r > 0$ with $d(f(y), f(x)) < \tfrac{1}{2n}$ for $y \in B(x, r)$. For $y, z \in B(x, r)$ the triangle inequality gives $d(f(y), f(z)) < \tfrac1n$. So $x \in G_n$ for each $n$.

Conversely, let $x \in \bigcap_n G_n$, and let $\varepsilon > 0$. Choose $n$ with $\tfrac1n < \varepsilon$, and $r$ as in @eq:baire-small-variation. With $z = x$ we get $d(f(y), f(x)) < \varepsilon$ for $y \in B(x, r)$. So $f$ is continuous at $x$.
:::

::: lean thm:baire-continuity-points
:::

The proof does not use the theorem of Baire, and the result holds in each metric space. Its complement is a statement about the points of discontinuity: they form an $F_\sigma$ set, the union of the closed sets $X \setminus G_n$.

::: example ex:baire-continuity-sets (Sets of points of continuity)
1. The Dirichlet function $\mathbf{1}_{\mathbb{Q}}$ is continuous at no point (@prop:cont-dirichlet). Each ball contains a rational and an irrational point, where the values are $1$ and $0$. So $G_n = \varnothing$ for each $n \ge 1$, and the set of points of continuity is $\varnothing$.
2. Let $\mathbf{1}_C$ be the function that is $1$ on the Cantor set $C$ and $0$ elsewhere. It is continuous at each point of the open set $\mathbb{R} \setminus C$, where it is $0$ near the point. At a point of $C$ it is not continuous, since each ball about the point contains a gap of $C$ (@fig:baire-cantor-nowhere-dense). So its points of discontinuity form the closed set $C$.
3. Thomae's function $T$ is $1/q$ at a rational $p/q$ in lowest terms and $0$ at the irrationals. It is continuous exactly at the irrational points (@prop:cont-thomae). So its points of continuity form the $G_\delta$ set of the irrationals.
:::

@fig:baire-thomae shows why Thomae's function is continuous at an irrational point $x$. Only finitely many points of its graph over $[0, 1]$ lie above the line $y = \tfrac18$. So some interval about $x$ contains none of their first coordinates, and on that interval $0 \le T < \tfrac18$. The same holds with each $\varepsilon$ in place of $\tfrac18$.

::: figure fig:baire-thomae {fig=n3-baire-thomae width=0.6}
Thomae's function on $[0, 1]$: the points $(p/q, 1/q)$ for the fractions in lowest terms with $q \le 30$. Only the $19$ points with $q \le 7$ lie above the dashed line $y = \tfrac18$, so near each irrational point the function is below $\tfrac18$.
:::

Can a function do the reverse, and be continuous exactly at the rational points? The theorem and @prop:baire-rationals say no.

::: corollary cor:baire-no-rational-continuity (No function is continuous exactly at the rationals)
There is no map $f \colon \mathbb{R} \to Y$, to any metric space $Y$, that is continuous at each rational point and discontinuous at each irrational point.
:::

::: proof
For such a map the set of the points of continuity would be $\mathbb{Q}$. By @thm:baire-continuity-points it is a $G_\delta$ set, and by @prop:baire-rationals $\mathbb{Q}$ is not one.
:::

::: lean cor:baire-no-rational-continuity
:::

N1 posed this question as @exr:cont-thomae-volterra. Vito Volterra answered it in 1881 with a different proof, before the theorem of Baire existed [@oconnor2013v]. The theorem gives more. If $f \colon \mathbb{R} \to Y$ is continuous at each point of a dense set $D$, then its set $\bigcap_n G_n$ of points of continuity is a dense $G_\delta$ set, so it is residual and uncountable (@exr:baire-dense-g-delta). A function continuous on a dense set is continuous on a large set.

::: check chk:baire-first-uses
1. Is the set $\{ 0 \} \cup \{ 1/n : n \ge 1 \}$, with the distance of $\mathbb{R}$, a complete space without isolated points?
2. Find the sets $G_1$ and $G_2$ of @thm:baire-continuity-points for the function $f(x) = 0$ for $x < 0$ and $f(x) = 1$ for $x \ge 0$.
3. Is the set $\mathbb{Z}$ a $G_\delta$ set of $\mathbb{R}$?
:::
