---
title: Six points, three triples
---

::: definition def:rmvl-six-three (The six-point condition)
A set $S$ of triples of points satisfies the *six-point condition* if no set of at most 6 points contains 3 of the triples of $S$. For integers $n \ge 3$, $v \ge 4$ and $e \ge 2$ let $f(n; v, e)$ be the largest number of triples on $n$ points such that no set of at most $v$ of the points contains $e$ of the triples. So $f(n; 6, 3)$ is the largest size of a set of triples on $n$ points with the six-point condition.
:::

For $n \le 6$ all triples lie on at most 6 points, so $f(4; 6, 3) = f(5; 6, 3) = f(6; 6, 3) = 2$. A search by computer finds the next values 3, 4 and 6 for $n = 7$, 8 and 9 (@sec:rmvl-computing).

Two triples may have two common points. Then they are isolated from all others, and we lose little if we forbid it. We call a set of triples *linear* if any two of its triples have at most one common point.

::: lemma lem:rmvl-linear (Linear systems are enough)
Let $S$ be a set of triples on $n$ points with the six-point condition. Then $S$ has a linear subset with at least $\lvert S \rvert - \frac{n}{4}$ triples.
:::

::: proof
Let two triples of $S$ have two common points. Together they cover a set $Q$ of 4 points. If a third triple had a point in $Q$, then the three triples would lie on at most 6 points. So all other triples of $S$ are disjoint from $Q$. The sets $Q$ of different pairs of triples are therefore disjoint, and there are at most $\frac{n}{4}$ of them. Delete one of the two triples in each $Q$.
:::

## The graph of the triples

Let $S$ be a set of triples. The *graph of the triples* $G_S$ has the points as vertices, and two points are adjacent if some triple of $S$ contains both. Each triple gives a triangle of $G_S$. There can be other triangles, whose edges come from three different triples.

::: proposition prop:rmvl-triangles (Each edge in one triangle)
Let $S$ be a linear set of triples. Then $S$ satisfies the six-point condition if and only if each triangle of $G_S$ is a triple of $S$. In this case each edge of $G_S$ lies in exactly one triangle of $G_S$.
:::

::: proof
Let $xyz$ be a triangle of $G_S$ that is not a triple of $S$. Its edges come from three different triples: if one triple contained two of the edges, it would be $xyz$. These are the triples $\{x, y, u\}$, $\{y, z, v\}$, $\{x, z, w\}$, and they lie on the at most 6 points $x, y, z, u, v, w$. So $S$ does not satisfy the condition.

Now let three triples $T_1, T_2, T_3$ of $S$ lie on 6 points. By inclusion and exclusion
$$ 6 \ge \lvert T_1 \cup T_2 \cup T_3 \rvert = 9 - \lvert T_1 \cap T_2 \rvert - \lvert T_1 \cap T_3 \rvert - \lvert T_2 \cap T_3 \rvert + \lvert T_1 \cap T_2 \cap T_3 \rvert . $$
Each of the three intersections of two triples has at most one point. So all three have exactly one point, and no point is in all three triples. The three common points are different, and any two of them lie in one of the triples. So they form a triangle of $G_S$. If it were a triple of $S$, it would have two points in common with $T_1$, and so it would be $T_1$. Then the common point of $T_2$ and $T_3$ would also lie in $T_1$, but no point is in all three.

For the last sentence, each edge lies in a triple of $S$ and so in a triangle. If all triangles are triples, a second triangle with this edge would be a second triple with the same two points.
:::

## Triples from a set without progressions

Where do large systems come from? A set of numbers has *no three terms in progression* if it does not contain $a$, $a + d$, $a + 2d$ with $d \ne 0$. In other words, $x + y = 2z$ for members $x, y, z$ only if $x = y = z$. The same definition works for residues modulo an odd number $m$, with the congruence $x + y \equiv 2z$ in place of the equation.

::: proposition prop:rmvl-construction (Triples from progressions)
Let $m$ be an odd positive integer, and let $A$ be a set of residues modulo $m$ such that $x + y \equiv 2z \pmod m$ with $x, y, z \in A$ holds only for $x = y = z$. Take three disjoint classes $X$, $Y$, $Z$ of $m$ points, each with the residues modulo $m$ as names. The $m \lvert A \rvert$ triples
$$ \{x, \; x + a, \; x + 2a\} \quad \text{with } x \in X, \; x + a \in Y, \; x + 2a \in Z, \; a \in A , $$
form a linear system on $3m$ points with the six-point condition.
:::

::: proof
Any two of the three points determine $x$ and $a$. For the points in $X$ and $Z$ this holds since $m$ is odd, so that $2a$ determines $a$. So the triples are different, and the system is linear.

Now take a triangle of the graph of the triples. No edge joins two points of the same class, so the triangle has the points $x \in X$, $y \in Y$ and $z \in Z$. The three edges give $a, b, c \in A$ with $y \equiv x + a$, $z \equiv y + b$ and $z \equiv x + 2c$. So $a + b \equiv 2c$, and by the assumption $a = b = c$. So the triangle is the triple of $x$ and $a$. The claim follows from @prop:rmvl-triangles.
:::

::: example ex:rmvl-mod-nine (36 triples on 27 points)
Let $m = 9$ and $A = \{1, 2, 4, 5\}$. The sums of two different members are $3, 5, 6, 6, 7$ and $0$ modulo 9. The doubles $2z$ are $2, 4, 8, 1$. No number is in both lists, so $A$ has no progression modulo 9. We get $9 \cdot 4 = 36$ triples on 27 points, the system of @fig:rmvl-opening. Its graph has $3 \cdot 36 = 108$ edges, and each edge is in exactly one triangle. A linear system on 27 points has at most $\frac{1}{3} \binom{27}{2} = 117$ triples, so 36 is a good part of what linear systems allow.
:::

@fig:rmvl-tripartite shows the graph of a smaller system.

::: figure fig:rmvl-tripartite {fig=d7-rmvl-tripartite width=0.62}
The graph of the system with $m = 3$ and $A = \{0, 1\}$. The three classes $X$, $Y$, $Z$ have the points 0, 1, 2 each. The three triangles with solid sides are the triples with $a = 0$, and the three with dashed sides have $a = 1$. One triple is shaded. Each of the 18 edges lies in one of these 6 triangles, and the graph has no other triangle.
:::

The number of triples is $m \lvert A \rvert$. So the opening question is tied to a question on numbers: how large can a set $A$ be? If there were sets with $\lvert A \rvert \ge cm$ for a fixed $c > 0$ and all large $m$, then we would get $c m^2$ triples. We shall see that both are impossible, and that the reason is a statement on triangles in graphs.

::: pitfall pit:rmvl-even (An even modulus)
For $m = 4$ the set $A = \{0, 2\}$ has no three different residues in progression. But $0 + 0 \equiv 2 \cdot 2 \pmod 4$, so $A$ does not satisfy the condition of @prop:rmvl-construction. The triples $\{x, x, x\}$ and $\{x, x + 2, x\}$ in the classes $X, Y, Z$ have two common points. For an odd $m$ two different residues $a$ and $c$ never satisfy $a + a \equiv 2c$.
:::

::: check chk:rmvl-opening
1. Give 4 triples on 8 points with the six-point condition.
2. The set $\{1, 2, 3\}$ has a progression modulo 9. Find 6 points of its system that contain 3 of the triples.
3. Why does a linear system on $n$ points have at most $\frac{n(n-1)}{6}$ triples?
:::
