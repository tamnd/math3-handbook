---
title: Other norms
---

In a city with a grid of streets, a taxi from the corner $(0, 0)$ to the corner $(3, 4)$ drives $3 + 4 = 7$ blocks, whatever its route along the streets. A king on a chess board needs $\max(3, 4) = 4$ moves to go 3 squares across and 4 squares up, since a diagonal move changes both coordinates at once. Both numbers measure how far $(3, 4)$ is from the origin, and neither one is the Euclidean distance 5. All three measures share the properties that make a size of a vector useful.

::: definition def:rn-norm (Norm)
A **norm** on $\mathbb{R}^n$ is a function $\nu \colon \mathbb{R}^n \to \mathbb{R}$ such that for all $\mathbf{x}$ and $\mathbf{y}$ in $\mathbb{R}^n$ and each real number $c$:

1. $\nu(\mathbf{x}) \ge 0$, and $\nu(\mathbf{x}) = 0$ only when $\mathbf{x} = \mathbf{0}$;
2. $\nu(c\mathbf{x}) = |c| \, \nu(\mathbf{x})$;
3. $\nu(\mathbf{x} + \mathbf{y}) \le \nu(\mathbf{x}) + \nu(\mathbf{y})$.
:::

::: lean def:rn-norm
:::

The Euclidean norm is a norm, by @prop:length-rules and the triangle inequality. A norm gives a distance $\nu(\mathbf{x} - \mathbf{y})$ with the three properties of @prop:rn-distance-rules, by the same proof. We keep the symbol $\lVert \mathbf{x} \rVert$ for the Euclidean norm, and write other norms with a subscript or with a letter such as $\nu$.

::: definition def:max-norm (Max norm and 1-norm)
The **max norm** and the **1-norm** of a vector $\mathbf{x}$ in $\mathbb{R}^n$ are
$$ \lVert \mathbf{x} \rVert_\infty = \max\big( |x_1|, |x_2|, \dots, |x_n| \big) , \qquad \lVert \mathbf{x} \rVert_1 = |x_1| + |x_2| + \dots + |x_n| . $$
:::

::: lean def:max-norm
:::

For $\mathbf{x} = (3, -4)$ we get $\lVert \mathbf{x} \rVert_\infty = 4$, $\lVert \mathbf{x} \rVert = 5$ and $\lVert \mathbf{x} \rVert_1 = 7$. The 1-norm is the distance of the taxi, and the max norm is the distance of the king. The names come from a family of norms $\lVert \mathbf{x} \rVert_p = (|x_1|^p + \dots + |x_n|^p)^{1/p}$ for $p \ge 1$, which contains the Euclidean norm as $p = 2$ and which tends to the max norm as $p \to \infty$.

::: proposition prop:rn-max-one-norms (The max norm and the 1-norm are norms)
The functions $\lVert \cdot \rVert_\infty$ and $\lVert \cdot \rVert_1$ are norms on $\mathbb{R}^n$.
:::

::: proof
Both are sums or maxima of the numbers $|x_i| \ge 0$, and both are 0 only when each $x_i$ is 0. Since $|c x_i| = |c| \, |x_i|$, both satisfy rule 2. For rule 3, the triangle inequality of N1 gives $|x_i + y_i| \le |x_i| + |y_i|$ for each $i$. Adding over $i$ gives $\lVert \mathbf{x} + \mathbf{y} \rVert_1 \le \lVert \mathbf{x} \rVert_1 + \lVert \mathbf{y} \rVert_1$. For the max norm, $|x_i| + |y_i| \le \lVert \mathbf{x} \rVert_\infty + \lVert \mathbf{y} \rVert_\infty$ for each $i$, so the largest $|x_i + y_i|$ is at most $\lVert \mathbf{x} \rVert_\infty + \lVert \mathbf{y} \rVert_\infty$.
:::

::: lean prop:rn-max-one-norms
:::

The [unit ball]{.idx} of a norm $\nu$ is the set $\{\mathbf{x} : \nu(\mathbf{x}) \le 1\}$. @fig:rn-unit-balls shows the three unit balls in the plane: a square turned on its corner for the 1-norm, a disc for the Euclidean norm and a square for the max norm. In $\mathbb{R}^3$ they are an octahedron, a solid sphere and a cube. Each unit ball is symmetric about the origin, and with two points it contains the segment between them; @exr:rn-minkowski shows that these properties characterize the unit balls of norms.

## Comparing norms

The three norms take different values, but they are never far apart.

::: proposition prop:rn-norm-inequalities (Inequalities between the norms)
For each $\mathbf{x}$ in $\mathbb{R}^n$,
$$ \lVert \mathbf{x} \rVert_\infty \le \lVert \mathbf{x} \rVert \le \lVert \mathbf{x} \rVert_1 \le \sqrt n \, \lVert \mathbf{x} \rVert \le n \lVert \mathbf{x} \rVert_\infty . $$ {#eq:rn-norm-inequalities}
:::

::: proof
Let $|x_j|$ be the largest of the numbers $|x_i|$. Then $\lVert \mathbf{x} \rVert_\infty^2 = x_j^2 \le x_1^2 + \dots + x_n^2 = \lVert \mathbf{x} \rVert^2$, which is the first inequality. Expanding the square of a sum gives $\lVert \mathbf{x} \rVert_1^2 = \sum_i x_i^2 + \sum_{i \ne k} |x_i| |x_k| \ge \lVert \mathbf{x} \rVert^2$, which is the second. The third is @eq:rn-cauchy-schwarz with $|x_i|$ in place of $x_i$ and with $y_i = 1$ for each $i$. The fourth holds because each $x_i^2 \le x_j^2$, so $\lVert \mathbf{x} \rVert^2 \le n x_j^2$.
:::

::: lean prop:rn-norm-inequalities
:::

No constant in @eq:rn-norm-inequalities can be made smaller. For $\mathbf{x} = \mathbf{e}_1$ the first two inequalities are equalities, and for $\mathbf{x} = (1, 1, \dots, 1)$ the last two are: $\lVert \mathbf{x} \rVert_1 = n$, $\lVert \mathbf{x} \rVert = \sqrt n$ and $\lVert \mathbf{x} \rVert_\infty = 1$. The constants grow with $n$, so in high dimension the norms can differ by a large factor. For each fixed $n$, though, each norm is at most a fixed multiple of each other one.

::: definition def:equivalent-norms (Equivalent norms)
Two norms $\nu$ and $\mu$ on $\mathbb{R}^n$ are **equivalent norms** if there are numbers $c > 0$ and $C > 0$ such that
$$ c \, \mu(\mathbf{x}) \le \nu(\mathbf{x}) \le C \, \mu(\mathbf{x}) \quad \text{for all } \mathbf{x} \text{ in } \mathbb{R}^n . $$
:::

::: lean def:equivalent-norms
:::

In terms of balls, the inequality $\nu(\mathbf{x}) \le C \mu(\mathbf{x})$ says that the ball $\mu(\mathbf{x}) \le r/C$ lies inside the ball $\nu(\mathbf{x}) \le r$. So equivalent norms have nested balls, as in @fig:rn-norm-equivalence: each ball of one norm contains a ball of the other with the same centre, and lies inside another one. By @prop:rn-norm-inequalities, the max norm, the Euclidean norm and the 1-norm are equivalent to each other.

::: figure fig:rn-norm-equivalence {fig=n2-norm-equivalence width=0.55}
The Euclidean unit disc lies between two balls of the max norm: the square $\lVert \mathbf{x} \rVert_\infty \le 1$ outside and the square $\lVert \mathbf{x} \rVert_\infty \le 1/\sqrt 2$ inside. These are the inequalities $\lVert \mathbf{x} \rVert_\infty \le \lVert \mathbf{x} \rVert \le \sqrt 2 \, \lVert \mathbf{x} \rVert_\infty$ of the plane, drawn as balls.
:::

::: theorem thm:norms-equivalent (All norms on $\mathbb{R}^n$ are equivalent)
Each two norms on $\mathbb{R}^n$ are equivalent.
:::

::: proof
The relation is symmetric and transitive: from $c\mu \le \nu \le C\mu$ we get $\mu \le \nu/c$ and $\nu/C \le \mu$, and two chains of inequalities can be multiplied together. So it suffices to compare a norm $\nu$ with the Euclidean norm. Let $\mathbf{x} = \sum x_i \mathbf{e}_i$ as in @eq:rn-standard-basis. By rules 2 and 3 of a norm and by @eq:rn-cauchy-schwarz,
$$ \nu(\mathbf{x}) \le \sum_{i=1}^{n} |x_i| \, \nu(\mathbf{e}_i) \le \lVert \mathbf{x} \rVert \, \Big( \sum_{i=1}^{n} \nu(\mathbf{e}_i)^2 \Big)^{1/2} = C \lVert \mathbf{x} \rVert . $$
This is the upper bound, with $C > 0$.

For the lower bound we argue by contradiction. Suppose that no $c > 0$ satisfies $c \lVert \mathbf{x} \rVert \le \nu(\mathbf{x})$ for all $\mathbf{x}$. Then for each $k \ge 1$ there is a vector $\mathbf{y}_k$ with $\nu(\mathbf{y}_k) < \lVert \mathbf{y}_k \rVert / k$. Then $\mathbf{y}_k \ne \mathbf{0}$, and $\mathbf{x}_k = \mathbf{y}_k / \lVert \mathbf{y}_k \rVert$ satisfies $\lVert \mathbf{x}_k \rVert = 1$ and $\nu(\mathbf{x}_k) < 1/k$.

Each coordinate of $\mathbf{x}_k$ lies in $[-1, 1]$ by @eq:rn-coordinate-bound. By the Bolzano-Weierstrass theorem (@thm:bolzano-weierstrass), the first coordinates have a convergent subsequence. Along it, the second coordinates have a convergent subsequence, and so on. After $n$ steps we have a subsequence $(\mathbf{x}_{k_j})$ whose coordinates all converge; let $\mathbf{a}$ be the point of the limits. Each $|x_{k_j, i} - a_i|$ tends to 0, so $\lVert \mathbf{x}_{k_j} - \mathbf{a} \rVert \le \sqrt n \, \lVert \mathbf{x}_{k_j} - \mathbf{a} \rVert_\infty$ tends to 0.

By the reverse triangle inequality of @exr:rn-reverse-triangle, $\big| \lVert \mathbf{x}_{k_j} \rVert - \lVert \mathbf{a} \rVert \big| \le \lVert \mathbf{x}_{k_j} - \mathbf{a} \rVert$, so $\lVert \mathbf{a} \rVert = 1$. By rule 3 and the upper bound,
$$ \nu(\mathbf{a}) \le \nu(\mathbf{x}_{k_j}) + \nu(\mathbf{a} - \mathbf{x}_{k_j}) < \frac{1}{k_j} + C \lVert \mathbf{a} - \mathbf{x}_{k_j} \rVert . $$
The right side tends to 0, so $\nu(\mathbf{a}) = 0$ and $\mathbf{a} = \mathbf{0}$ by rule 1. This contradicts $\lVert \mathbf{a} \rVert = 1$.
:::

::: lean thm:norms-equivalent
:::

The step with the subsequences is the Bolzano-Weierstrass theorem in $\mathbb{R}^n$, which Chapter 2 proves in full (@thm:bolzano-weierstrass-rn). @exr:rn-norms-compact gives a second proof of the lower bound, with the extreme value theorem of Chapter 2.

Chapter 2 defines the limit of a sequence of points: $\mathbf{x}_k \to \mathbf{a}$ when $\lVert \mathbf{x}_k - \mathbf{a} \rVert \to 0$. If $\nu$ is another norm, then $c \lVert \mathbf{x}_k - \mathbf{a} \rVert \le \nu(\mathbf{x}_k - \mathbf{a}) \le C \lVert \mathbf{x}_k - \mathbf{a} \rVert$, so $\nu(\mathbf{x}_k - \mathbf{a}) \to 0$ exactly when $\lVert \mathbf{x}_k - \mathbf{a} \rVert \to 0$. All norms give the same convergent sequences with the same limits, and so the same continuous functions. With the max norm, $\mathbf{x}_k \to \mathbf{a}$ means that each coordinate converges. We may choose in each proof the norm that makes it shortest.

::: remark rem:rn-infinite-dimension (Norms on spaces of functions)
@thm:norms-equivalent needs the finite dimension. On the continuous functions on $[0, 1]$, the uniform norm $\lVert f \rVert_{[0, 1]} = \sup |f|$ of N1 (@def:uniform-norm) and the integral $\int_0^1 |f|$ are both norms. For $f_k(x) = x^k$ the uniform norm is 1, while the integral is $1/(k + 1)$. So no $c > 0$ gives $c \sup |f| \le \int_0^1 |f|$ for all $f$, and the two norms are not equivalent. The sequence $(f_k)$ tends to 0 for the integral norm and not for the uniform norm.
:::

::: check chk:rn-other-norms
1. Compute the three norms of $(2, -1, 0, 2)$ and check @eq:rn-norm-inequalities for it.
2. Is $\nu(x, y) = |x|$ a norm on $\mathbb{R}^2$? Which rule fails?
3. Find all $\mathbf{x}$ in $\mathbb{R}^2$ with $\lVert \mathbf{x} \rVert_1 = \lVert \mathbf{x} \rVert_\infty$.
:::
