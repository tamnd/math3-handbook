---
title: Stretching arrows
---

A car drives east at 50 km/h. In one hour it makes a move $\mathbf{v}$, 50 km east. In two hours it makes the move $\mathbf{v} + \mathbf{v}$, 100 km east: the same direction, twice the length. We write $2\mathbf{v}$. In half an hour it makes a move of 25 km east, which we write $\tfrac{1}{2}\mathbf{v}$. A car that drives west at 50 km/h makes the move $-\mathbf{v}$ in one hour, and $-2\mathbf{v}$ in two hours. A number times a vector stretches the arrow, and a negative number also turns it around.

## Multiples of a vector

::: definition def:multiple-of-vector (Multiple of a vector)
Let $\mathbf{v}$ be a vector and let $t$ be a real number. If $t = 0$ or $\mathbf{v} = \mathbf{0}$, then $t\mathbf{v} = \mathbf{0}$. Otherwise $t\mathbf{v}$ is the vector of length $|t| \, \lVert \mathbf{v} \rVert$ that points the same way as $\mathbf{v}$ when $t > 0$ and the opposite way when $t < 0$.
:::

::: lean def:multiple-of-vector
:::

In this role, a real number is called a **scalar**, because it changes the scale of the arrow. The vector $t\mathbf{v}$ is a [[scalar-multiple>]] of $\mathbf{v}$. @fig:multiples shows some multiples of one vector. The definition gives the length rule
$$ \lVert t\mathbf{v} \rVert = |t| \, \lVert \mathbf{v} \rVert, $$ {#eq:length-of-multiple}
which holds in every case, also when $t = 0$ or $\mathbf{v} = \mathbf{0}$.

::: figure fig:multiples {fig=s23-multiples width=0.5}
Multiples of one vector $\mathbf{v}$, each drawn from a dot on the dotted line. A positive scalar keeps the direction of $\mathbf{v}$, a negative scalar turns it around, and the length is multiplied by $|t|$.
:::

Two multiples connect with what you know. The multiple $2\mathbf{v}$ is $\mathbf{v} + \mathbf{v}$: two arrows of $\mathbf{v}$ head to tail lie on one line, point the same way, and together are twice as long. The multiple $(-1)\mathbf{v}$ has the length of $\mathbf{v}$ and points the other way, so it is the opposite vector $-\mathbf{v}$ of @def:opposite-vector.

A multiple of $\mathbf{v}$ with length 1 is useful: if $\mathbf{v} \ne \mathbf{0}$, then $\frac{1}{\lVert \mathbf{v} \rVert}\mathbf{v}$ points the way of $\mathbf{v}$ and has length $\frac{1}{\lVert \mathbf{v} \rVert} \lVert \mathbf{v} \rVert = 1$. A vector of length 1 is a [[unit-vector>]]. A unit vector gives a direction and nothing more.

::: definition def:parallel-vectors (Parallel vectors)
Two nonzero vectors $\mathbf{u}$ and $\mathbf{v}$ are **parallel** if $\mathbf{v} = t\mathbf{u}$ for some real number $t$.
:::

::: lean def:parallel-vectors
:::

The number $t$ is not $0$, since $\mathbf{v} \ne \mathbf{0}$, so then also $\mathbf{u} = \frac{1}{t}\mathbf{v}$. The arrows of two parallel vectors lie on parallel lines, or on one line. We do not call the zero vector parallel to anything; some books call it parallel to every vector.

## Rules for multiples

The next rules let you compute with multiples as with numbers.

::: proposition prop:multiple-rules (Rules for multiples)
Let $\mathbf{u}$ and $\mathbf{v}$ be vectors and let $s$ and $t$ be real numbers. Then

(a) $(s + t)\mathbf{v} = s\mathbf{v} + t\mathbf{v}$;

(b) $s(t\mathbf{v}) = (st)\mathbf{v}$;

(c) $t(\mathbf{u} + \mathbf{v}) = t\mathbf{u} + t\mathbf{v}$;

(d) $1\mathbf{v} = \mathbf{v}$, $(-1)\mathbf{v} = -\mathbf{v}$ and $0\mathbf{v} = \mathbf{0}$.
:::

::: proof
The plan: in (a) and (b) all the vectors are multiples of $\mathbf{v}$, so they act on one line, and a number line turns them into sums and products of numbers. For (c) we use similar triangles.

Part (d) holds by the definition and by the remark above it. For (a) and (b), let $\mathbf{v} \ne \mathbf{0}$ (if $\mathbf{v} = \mathbf{0}$, both sides are $\mathbf{0}$). Draw $\mathbf{v}$ from a point $O$, and put a number line on the line of this arrow, with $O$ at $0$, the end of the arrow at $1$, and the unit of length $\lVert \mathbf{v} \rVert$. By the definition, $t\mathbf{v}$ moves $O$ to the point $t$ and moves each point $x$ of the line to $x + t$. Then $s\mathbf{v} + t\mathbf{v}$ moves $O$ first to $s$ and then to $s + t$, as $(s + t)\mathbf{v}$ does. This proves (a). In (b), $t\mathbf{v}$ is the arrow from $0$ to $t$; stretching it by $s$ gives the arrow from $0$ to $st$, which is $(st)\mathbf{v}$.

For (c), first let $t > 0$. Draw $\mathbf{u} = \overrightarrow{OA}$ and $\mathbf{v} = \overrightarrow{AB}$, so that $\mathbf{u} + \mathbf{v} = \overrightarrow{OB}$. Let $A'$ and $B'$ be the points with $\overrightarrow{OA'} = t\mathbf{u}$ and $\overrightarrow{OB'} = t\overrightarrow{OB}$. If $O$, $A$ and $B$ do not lie on one line, the triangles $OAB$ and $OA'B'$ have the same angle at $O$, and the sides at $O$ in the ratio $t$. So they are similar, $A'B'$ is parallel to $AB$, points the same way and is $t$ times as long. This says $\overrightarrow{A'B'} = t\mathbf{v}$, and so $t\mathbf{u} + t\mathbf{v} = \overrightarrow{OA'} + \overrightarrow{A'B'} = \overrightarrow{OB'} = t(\mathbf{u} + \mathbf{v})$. If $O$, $A$ and $B$ lie on one line, use a number line on it as in (a): a stretch by $t$ from $O$ multiplies all the numbers by $t$, and $t(a + b) = ta + tb$. For $t = 0$ both sides are $\mathbf{0}$. For $t < 0$, write $t = -r$ with $r > 0$. By (b) and (d), $t\mathbf{w} = -(r\mathbf{w})$ for every vector $\mathbf{w}$, so $t(\mathbf{u} + \mathbf{v}) = -(r\mathbf{u} + r\mathbf{v})$. The vector $-(r\mathbf{u}) - (r\mathbf{v})$ added to $r\mathbf{u} + r\mathbf{v}$ gives $\mathbf{0}$, so it is the opposite vector $-(r\mathbf{u} + r\mathbf{v})$, and it equals $t\mathbf{u} + t\mathbf{v}$.
:::

::: lean prop:multiple-rules
:::

With these rules and the rules of addition you can solve equations for an unknown vector as you solve equations for an unknown number.

::: example ex:solve-for-vector
Find the vector $\mathbf{x}$ with $3(\mathbf{x} - \mathbf{u}) = \mathbf{x} + \mathbf{v}$. Expand the left side by (c): $3\mathbf{x} - 3\mathbf{u} = \mathbf{x} + \mathbf{v}$. Add $3\mathbf{u} - \mathbf{x}$ to both sides: $2\mathbf{x} = 3\mathbf{u} + \mathbf{v}$. Multiply by $\tfrac{1}{2}$ and use (b): $\mathbf{x} = \tfrac{3}{2}\mathbf{u} + \tfrac{1}{2}\mathbf{v}$. Check: $3(\tfrac{1}{2}\mathbf{u} + \tfrac{1}{2}\mathbf{v}) = \tfrac{3}{2}\mathbf{u} + \tfrac{3}{2}\mathbf{v}$, and $\mathbf{x} + \mathbf{v} = \tfrac{3}{2}\mathbf{u} + \tfrac{3}{2}\mathbf{v}$ too.
:::

## Points on one line

Multiples describe the points of a line. @fig:collinear shows the idea: the arrows from $A$ along the line $AB$ are the multiples of $\overrightarrow{AB}$, and an arrow from $A$ to a point off the line is not.

::: proposition prop:collinear-points (Points on a line)
Let $A$ and $B$ be different points. A point $C$ lies on the line $AB$ if and only if $\overrightarrow{AC} = t\overrightarrow{AB}$ for some real number $t$. The number $t$ is then unique.
:::

::: proof
Put a number line on the line $AB$ with $A$ at $0$ and $B$ at $1$; then $\overrightarrow{AB}$ is the arrow from $0$ to $1$. If $C$ is on the line, let $t$ be its number. The arrow from $0$ to $t$ has length $|t|$ units, which is $|t| \, \lVert \overrightarrow{AB} \rVert$, and it points the way of $\overrightarrow{AB}$ when $t > 0$ and the other way when $t < 0$. So $\overrightarrow{AC} = t\overrightarrow{AB}$. Conversely, if $\overrightarrow{AC} = t\overrightarrow{AB}$, the arrow of $t\overrightarrow{AB}$ from $A$ ends at the point $t$ of the number line, and by @prop:arrow-from-any-point this end is $C$. So $C$ is on the line. The number $t$ is unique because different numbers give different points of the line.
:::

::: lean prop:collinear-points
:::

::: figure fig:collinear {fig=s23-collinear width=0.6}
Points of the line $AB$: $\overrightarrow{AC} = 2.5\,\overrightarrow{AB}$ and $\overrightarrow{AD} = -\overrightarrow{AB}$. The point $P$ is off the line, and $\overrightarrow{AP}$ is no multiple of $\overrightarrow{AB}$.
:::

The number $t$ tells you where $C$ is. For $0 < t < 1$ the point $C$ is between $A$ and $B$, for $t > 1$ it is beyond $B$, and for $t < 0$ it is on the other side of $A$.

::: example ex:three-points-on-a-line
Let $\overrightarrow{AB} = \mathbf{u} + 2\mathbf{v}$ and $\overrightarrow{AC} = 3\mathbf{u} + 6\mathbf{v}$. By the rules for multiples, $3\mathbf{u} + 6\mathbf{v} = 3(\mathbf{u} + 2\mathbf{v})$, so $\overrightarrow{AC} = 3\overrightarrow{AB}$ and $A$, $B$ and $C$ lie on one line. Since $t = 3 > 1$, the point $B$ lies between $A$ and $C$. From $\overrightarrow{BC} = \overrightarrow{AC} - \overrightarrow{AB} = 2\overrightarrow{AB}$ we get $BC = 2AB$, so $B$ divides $AC$ in the ratio $1 : 2$.
:::

::: pitfall pit:parallel-both-ways (Parallel includes the opposite way)
Parallel vectors may point in opposite directions: $\mathbf{v}$ and $-3\mathbf{v}$ are parallel. To test two vectors, look for one number $t$ with $\mathbf{v} = t\mathbf{u}$; the sign of $t$ does not matter. Equal vectors are parallel, but parallel vectors are equal only when $t = 1$.
:::

::: pitfall pit:length-of-multiple (The length of a negative multiple)
The length of $t\mathbf{v}$ is $|t| \, \lVert \mathbf{v} \rVert$, not $t \lVert \mathbf{v} \rVert$. If $\lVert \mathbf{v} \rVert = 3$, then $\lVert -2\mathbf{v} \rVert = 6$, not $-6$. A length is never negative; the minus sign is in the direction.
:::

::: check chk:stretching-arrows
1. Let $\lVert \mathbf{v} \rVert = 2$. Find $\lVert -3\mathbf{v} \rVert$ and $\lVert \tfrac{1}{4}\mathbf{v} \rVert$.
2. Are $2\mathbf{u} - 6\mathbf{v}$ and $-\mathbf{u} + 3\mathbf{v}$ parallel (with $\mathbf{u}$, $\mathbf{v}$ not parallel)?
3. Simplify $2(\mathbf{u} + 3\mathbf{v}) - 3(\mathbf{u} - \mathbf{v})$.
4. $\overrightarrow{AC} = -2\overrightarrow{AB}$. Where is $C$?
:::
