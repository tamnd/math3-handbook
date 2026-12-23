---
title: Inside and outside
---

Is a point inside a closed curve? In the plane you walk along a ray to infinity and count the crossings. The same count works for a hypersurface in $\mathbb{R}^{n+1}$. In a general manifold there is no infinity to walk to, but a loop that crosses the hypersurface once decides the question.

## The winding number modulo 2

::: definition def:mint-winding-number (Winding number modulo 2) {lean="none: Mathlib has no degree of a smooth map"}
Let $X$ be a compact manifold of dimension $n \geq 1$ without boundary, let $f \colon X \to \mathbb{R}^{n+1}$ be continuous, and let $\mathbf{y} \notin f(X)$. The **winding number modulo 2** of $f$ around $\mathbf{y}$ is
$$ W_2(f, \mathbf{y}) = \deg_2 u , \qquad u \colon X \to S^n , \quad u(x) = \frac{f(x) - \mathbf{y}}{|f(x) - \mathbf{y}|} . $$ {#eq:mint-winding}
:::

For an embedded compact hypersurface this is the number of G4, @eq:stk-winding.

::: proposition prop:mint-winding (Three ways to count) {lean="none: Mathlib has no degree of a smooth map"}
Let $f$ and $\mathbf{y}$ be as in @def:mint-winding-number.

1. The number $W_2(f, \mathbf{y})$ is constant for $\mathbf{y}$ in a component of $\mathbb{R}^{n+1} \setminus f(X)$. It is $0$ in the unbounded component.
2. Let $f$ be smooth. For almost every $\mathbf{v} \in S^n$ the ray $R = \{\mathbf{y} + s\mathbf{v} : s > 0\}$ is transverse to $f$, and $W_2(f, \mathbf{y}) \equiv \# f^{-1}(R)$.
3. Let $X = \partial W$ with $W$ compact, let $F \colon W \to \mathbb{R}^{n+1}$ be smooth with $F|_X = f$, and let $\mathbf{y}$ be a regular value of $F$. Then $W_2(f, \mathbf{y}) \equiv \# F^{-1}(\mathbf{y})$.
:::

::: proof
1. A path of points $\mathbf{y}$ in the complement gives a homotopy of $u$. If $|\mathbf{y}| > \max |f|$, then $f(x) - \mathbf{y}$ has a negative product with $\mathbf{y}$. So $u$ is not surjective, and it has degree $0$.

2. By Sard's theorem almost every $\mathbf{v}$ is a regular value of $u$. We have $u(x) = \mathbf{v}$ exactly if $f(x) \in R$. The derivative of $\mathbf{z} \mapsto (\mathbf{z} - \mathbf{y})/|\mathbf{z} - \mathbf{y}|$ has the kernel $\mathbb{R}\mathbf{v}$ on $R$. So $u$ is regular at $x$ exactly if the image of $df_x$ and $\mathbb{R}\mathbf{v}$ span $\mathbb{R}^{n+1}$.

3. The set $F^{-1}(\mathbf{y})$ is finite and does not meet $X$. For a small closed ball $D$ around $\mathbf{y}$ its preimage consists of disjoint sets $D_1, \dots, D_k$ in the interior of $W$, one for each point, and $F$ maps each $D_j$ diffeomorphically onto $D$. Let $W'$ be $W$ without the interiors of the $D_j$. On $W'$ the direction $(F - \mathbf{y})/|F - \mathbf{y}|$ is defined, so its restriction to $\partial W'$ has degree $0$ by @thm:mint-boundary. The boundary consists of $X$, with the degree $W_2(f, \mathbf{y})$, and of the $k$ spheres $\partial D_j$. On each sphere the direction is a diffeomorphism onto $S^n$ and has degree $1$. So $W_2(f, \mathbf{y}) + k$ is even.
:::

The number changes by $1$ if the point goes through a smooth sheet of $f(X)$ at a place where $f$ is injective, since a ray along the way loses one crossing. In @fig:mint-winding this gives a colouring of the regions with two colours, such that regions with a common side have different colours.

::: figure fig:mint-winding {fig=g9-mint-winding width=0.7}
A closed curve with crossings of itself. The number $W_2$ is $1$ in the shaded regions and $0$ in the others. The ray from $\mathbf{y}$ crosses the curve three times, and $\mathbf{y}$ lies in a shaded region. The ray from $\mathbf{z}$ crosses it twice.
:::

## Hypersurfaces in simply connected manifolds

::: theorem thm:mint-separation (Separation theorem for hypersurfaces) {lean="none: Mathlib has no separation theorem for hypersurfaces"}
Let $N$ be a simply connected manifold without boundary. Let $S \subset N$ be a nonempty connected submanifold of codimension $1$ without boundary that is a closed subset of $N$. Then:

1. $N \setminus S$ has exactly two components, and $S$ is the boundary of each of them;
2. the normal bundle $\nu_S$ is trivial, and $S$ is orientable.
:::

This is the **separation theorem for hypersurfaces**. The space $S$ need not be compact. The plan is this: the charts of $S$ show that there are at most two components. With one component, a loop could cross $S$ once, against @lem:mint-constant.

::: proof
*At most two.* By @thm:sie-slice-chart each point $p \in S$ has a neighbourhood $U$ in $N$ such that $U \setminus S$ consists of two connected halves. Each point of $U \cap S$ lies in the closure of both. Let $C$ be a component of $N \setminus S$, and let $\overline{C}$ be its closure in $N$. If $\overline{C} \cap S$ were empty, $C$ would be open and closed in the connected $N$, against $S \neq \emptyset$. The set $\overline{C} \cap S$ is closed in $S$. It is also open in $S$: near a point $p$ of it, $C$ contains a half of $U$, so $U \cap S \subset \overline{C}$. Since $S$ is connected, $S \subset \overline{C}$, and so $\overline{C} \setminus C = S$. Now fix one $p \in S$. Each component contains one of the two halves of its $U$, so there are at most two.

*At least two.* Suppose that $N \setminus S$ is connected. Take a short arc through $p$ that is transverse to $S$ and meets $S$ only in $p$. Join its ends by a path in $N \setminus S$. This is a loop $f \colon S^1 \to N$ with one point over $S$. Near this point $f$ is smooth and transverse to $S$. So $I_2(f, S) = 1$. But $N$ is simply connected, so $f$ is homotopic to a constant map, and $I_2(f, S) = 0$ by @lem:mint-constant. This is a contradiction.

*Part 2.* Let $N_+$ be one of the components. By part 1 one half of each $U$ lies in $N_+$, and the other half does not. Choose a metric on $N$, and let $\mathbf{n}(p)$ be the unit normal vector of $S$ at $p$ that points into $N_+$. In a slice chart it depends smoothly on $p$, so it is a section of the line bundle $\nu_S$ without zeros. The manifold $N$ is orientable, since it is simply connected (@prop:pdual-orientation-cover). With an orientation of $N$, call a basis of $T_pS$ positive if $\mathbf{n}(p)$ and this basis form a positive basis of $T_pN$. This orients $S$.
:::

Each condition is needed. A meridian does not separate the torus. The open segment $(0, 1) \times \{0\}$ is not closed in the plane, and its complement is connected. Two parallel lines are not connected and leave three parts.

@thm:stk-jordan-brouwer is the case of a compact $S$ in $\mathbb{R}^n$. The theorem holds for continuous simple closed curves in the plane too, as Jordan stated [@jordan1887], but then transversality does not help. By part 2 a compact connected surface that is not orientable is not a submanifold of $\mathbb{R}^3$ or $S^3$. In particular this holds for $\mathbb{R}P^2$ and for the Klein bottle.

::: check chk:mint-separation
1. A closed curve in the plane winds twice around $\mathbf{0}$, for example $z \mapsto z^2$ on $S^1$. What is $W_2$ at $\mathbf{0}$? Is $\mathbf{0}$ in the unbounded component of the complement?
2. Is there a loop in $S^3$ that crosses a torus $T \subset S^3$ exactly once, and transversally?
3. Which step of the proof fails for a line $L$ in $\mathbb{R}P^2$?
:::
