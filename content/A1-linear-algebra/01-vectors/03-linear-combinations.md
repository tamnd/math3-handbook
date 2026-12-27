---
title: Linear combinations and span
---

Back to the robot of the chapter opening. It can make the move $\mathbf{u} = (2, 1)$ and the move $\mathbf{v} = (1, 3)$, as many times as it likes. After $a$ moves $\mathbf{u}$ and $b$ moves $\mathbf{v}$ it stands at $a\mathbf{u} + b\mathbf{v}$. So the question is whether there are numbers $a$ and $b$ with
$$ a(2, 1) + b(1, 3) = (8, 9). $$
Compare the entries: $2a + b = 8$ and $a + 3b = 9$. The first equation gives $b = 8 - 2a$; put this in the second to get $a + 24 - 6a = 9$, so $a = 3$ and $b = 2$. The robot gets there with three moves $\mathbf{u}$ and two moves $\mathbf{v}$, in any order. @fig:grid-of-combinations shows one route.

::: figure fig:grid-of-combinations {fig=a1-grid-of-combinations width=0.7}
The points $a\mathbf{u} + b\mathbf{v}$ with integers $a$ and $b$, for $\mathbf{u} = (2, 1)$ and $\mathbf{v} = (1, 3)$. They form a slanted grid. The route $\mathbf{u}, \mathbf{u}, \mathbf{u}, \mathbf{v}, \mathbf{v}$ ends at $3\mathbf{u} + 2\mathbf{v} = (8, 9)$.
:::

::: definition def:linear-combination (Linear combination)
Let $\mathbf{v}_1, \dots, \mathbf{v}_k$ be vectors in $\mathbb{R}^n$. A **linear combination** of $\mathbf{v}_1, \dots, \mathbf{v}_k$ is a vector
$$ c_1\mathbf{v}_1 + c_2\mathbf{v}_2 + \dots + c_k\mathbf{v}_k $$
with real numbers $c_1, \dots, c_k$. The numbers $c_i$ are the [weights]{.idx} of the combination.
:::

::: lean def:linear-combination
:::

The robot used whole numbers as weights. The definition allows all real numbers: half a move, or a move backwards. With real weights the robot can reach each point of the plane. To reach $(x, y)$ it needs
$$ 2a + b = x, \qquad a + 3b = y, $$
and the same steps as above give
$$ a = \frac{3x - y}{5}, \qquad b = \frac{2y - x}{5}. $$
Put these back to check: $2a + b = (6x - 2y + 2y - x)/5 = x$ and $a + 3b = (3x - y + 6y - 3x)/5 = y$. With whole weights only, the robot cannot reach $(1, 0)$: there $a = \tfrac35$ and $b = -\tfrac15$, and these are the only weights that work.

::: definition def:span (Span)
Let $\mathbf{v}_1, \dots, \mathbf{v}_k$ be vectors in $\mathbb{R}^n$. Their **span** is the [[set>]] of all linear combinations of them:
$$ \operatorname{span}(\mathbf{v}_1, \dots, \mathbf{v}_k) = \{\, c_1\mathbf{v}_1 + \dots + c_k\mathbf{v}_k : c_1, \dots, c_k \in \mathbb{R} \,\}. $$
:::

In Lean the span is the set of the vectors $\mathbf{x}$ for which some list of numbers $c$ gives the combination $\mathbf{x}$:

::: lean def:span
:::

The computation above shows that $\operatorname{span}((2, 1), (1, 3)) = \mathbb{R}^2$.

::: example ex:span-of-one-vector (The span of one vector)
The span of one vector $\mathbf{v}$ is the set of its multiples $c\mathbf{v}$. If $\mathbf{v} \neq \mathbf{0}$ this is the line through the origin in the direction of $\mathbf{v}$, as in @fig:scalar-multiples. The span of $\mathbf{0}$ is the set $\{\mathbf{0}\}$ with one point.
:::

In $\mathbb{R}^3$ there is room for a third direction. Take $\mathbf{w}_1 = (1, 0, 1)$ and $\mathbf{w}_2 = (0, 1, 1)$. A combination is $a\mathbf{w}_1 + b\mathbf{w}_2 = (a, b, a + b)$: its third entry is the sum of the first two. So the span is the plane $x + y - z = 0$, drawn in @fig:span-line-plane.

::: figure fig:span-line-plane {fig=a1-span-line-plane width=0.95}
Spans in $\mathbb{R}^3$. In (a) the multiples of $\mathbf{w}_1 = (1, 0, 1)$ fill a line through the origin. In (b) the combinations of $\mathbf{w}_1$ and $\mathbf{w}_2 = (0, 1, 1)$ fill the plane $x + y - z = 0$; the diagonal of the parallelogram is $\mathbf{w}_1 + \mathbf{w}_2$.
:::

::: example ex:three-vectors (A third vector, in the plane or out of it)
Add $\mathbf{w}_3 = (1, 1, 2)$. Since $\mathbf{w}_3 = \mathbf{w}_1 + \mathbf{w}_2$, each combination of $\mathbf{w}_1, \mathbf{w}_2, \mathbf{w}_3$ is a combination of only $\mathbf{w}_1$ and $\mathbf{w}_2$:
$$ a\mathbf{w}_1 + b\mathbf{w}_2 + c\mathbf{w}_3 = (a + c)\mathbf{w}_1 + (b + c)\mathbf{w}_2 . $$
The span stays the plane. Add $\mathbf{e}_3 = (0, 0, 1)$ in place of $\mathbf{w}_3$. Its entries give $0 + 0 - 1 \neq 0$, so it is off the plane, and now each vector of $\mathbb{R}^3$ is a combination:
$$ (x, y, z) = x\mathbf{w}_1 + y\mathbf{w}_2 + (z - x - y)\mathbf{e}_3 . $$
So $\operatorname{span}(\mathbf{w}_1, \mathbf{w}_2, \mathbf{e}_3) = \mathbb{R}^3$. @fig:three-vectors shows the two cases.
:::

::: figure fig:three-vectors {fig=a1-three-vectors width=0.8}
A third vector. In (a) the vector $\mathbf{w}_3 = (1, 1, 2)$ is the diagonal of the parallelogram on $\mathbf{w}_1$ and $\mathbf{w}_2$, so it lies in their plane and adds nothing to their span. In (b) the vector $\mathbf{e}_3 = (0, 0, 1)$ leaves the plane; the dashed segment drops from its tip to the plane.
:::

The vectors $\mathbf{e}_1 = (1, 0, 0)$, $\mathbf{e}_2 = (0, 1, 0)$, $\mathbf{e}_3 = (0, 0, 1)$ are the [standard unit vectors]{.idx} of $\mathbb{R}^3$, and $(x, y, z) = x\mathbf{e}_1 + y\mathbf{e}_2 + z\mathbf{e}_3$. In $\mathbb{R}^n$ the vector $\mathbf{e}_i$ has entry $i$ equal to 1 and all other entries 0.

Not each pair of vectors in $\mathbb{R}^2$ spans the plane. The vectors $(1, 2)$ and $(2, 4)$ both lie on the line $y = 2x$, and so does each combination $a(1, 2) + b(2, 4) = (a + 2b)(1, 2)$. Their span is that line, and $(8, 9)$ is not in it, because $9 \neq 2 \cdot 8$.

## What a span contains

A span is closed: you cannot leave it with sums and multiples. This is the property that Chapter 4 turns into the definition of a subspace.

::: proposition prop:span-closed (A span is closed under sums and multiples)
Let $S = \operatorname{span}(\mathbf{v}_1, \dots, \mathbf{v}_k)$ for vectors $\mathbf{v}_1, \dots, \mathbf{v}_k$ in $\mathbb{R}^n$. Then:

1. $S$ contains $\mathbf{0}$ and each $\mathbf{v}_i$;
2. if $\mathbf{x}$ and $\mathbf{y}$ are in $S$, then $\mathbf{x} + \mathbf{y}$ is in $S$;
3. if $\mathbf{x}$ is in $S$ and $c$ is a real number, then $c\mathbf{x}$ is in $S$.
:::

::: proof
For part 1, take all weights 0 to get $\mathbf{0}$, and take weight 1 on $\mathbf{v}_i$ and 0 on the others to get $\mathbf{v}_i$. For part 2, write $\mathbf{x} = a_1\mathbf{v}_1 + \dots + a_k\mathbf{v}_k$ and $\mathbf{y} = b_1\mathbf{v}_1 + \dots + b_k\mathbf{v}_k$. By the rules of @prop:vector-arithmetic,
$$ \mathbf{x} + \mathbf{y} = (a_1 + b_1)\mathbf{v}_1 + \dots + (a_k + b_k)\mathbf{v}_k , $$
which is a linear combination, so it is in $S$. For part 3, the same rules give $c\mathbf{x} = (c a_1)\mathbf{v}_1 + \dots + (c a_k)\mathbf{v}_k$, which is in $S$.
:::

::: lean prop:span-closed
:::

@ex:three-vectors shows a first case of a question that returns in many chapters. The vector $\mathbf{w}_3$ is a combination of $\mathbf{w}_1$ and $\mathbf{w}_2$, so it adds no new direction; $\mathbf{e}_3$ is not, so it adds one. Chapter 5 names this property [[linear-independence>|linear independence]] and makes it exact. Chapter 2 gives a method that decides if a vector is in the span of any list of vectors. It is the elimination that we did by hand for the robot.

::: pitfall
The span of two vectors is not always a plane. If one vector is a multiple of the other, the span is a line, and if both are $\mathbf{0}$, it is the single point $\mathbf{0}$. Check for multiples before you say "plane".
:::

::: pitfall
A span always contains $\mathbf{0}$. So a line or plane that does not pass through the origin, such as $x + y = 1$, is not the span of any vectors.
:::

::: check chk:linear-combinations
1. Write $(5, 5)$ as a linear combination of $(2, 1)$ and $(1, 3)$.
2. Is $(1, 1, 1)$ in $\operatorname{span}((1, 0, 1), (0, 1, 1))$?
3. Describe $\operatorname{span}((1, -1), (-3, 3))$.
:::
