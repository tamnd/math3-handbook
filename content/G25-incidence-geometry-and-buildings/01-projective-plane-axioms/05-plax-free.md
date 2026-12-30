---
title: Planes without any theorem
---

Start with four points and no line. The axioms ask for a line through each two points, so we add six lines. Now some lines have no common point, so we add points. Then some points have no line, so we add lines, and so on for ever. Nothing is ever added without need. The result satisfies the axioms, and no theorem of the kind "these three points lie on a line" holds in it by accident.

## Adding what is missing

In this section a partial plane is a point-line geometry in which two different points lie on at most one common line. Then two different lines have at most one common point. Unlike in a partial linear space, a line can have one point or none.

::: definition def:plax-free-completion (Free completion) {lean="none: Mathlib has no free completion; the tie waits for Math3/G25/Ch01ProjectivePlaneAxioms.lean"}
Let $X$ be a partial plane. Its stages $X_0 \subseteq X_1 \subseteq X_2 \subseteq \cdots$ are defined as follows. The first is $X_0 = X$.

- If $n$ is even, then $X_{n+1}$ is $X_n$ with one new line for each pair of points of $X_n$ that lie on no common line of $X_n$. The new line contains these two points and no other point of $X_n$.
- If $n$ is odd, then $X_{n+1}$ is $X_n$ with one new point for each pair of lines of $X_n$ that have no common point in $X_n$. The new point lies on these two lines and on no other line of $X_n$.

The **free completion** $F(X)$ is the union of all stages. A point lies on a line in $F(X)$ if this is so in some stage.
:::

::: lean def:plax-free-completion
:::

Each stage is a partial plane. A new line joins two points that had no line. Two lines that get a new common point had none before. A stage adds only points or only lines, so two new elements never lie on each other. The relation between old elements does not change.

::: proposition prop:plax-free-plane (The free completion is a plane) {lean="none: this library has not stated it yet"}
Let $X$ be a partial plane with four points of which no three lie on a line of $X$. Then $F(X)$ is a projective plane.
:::

::: proof
Let $P \ne Q$ be points of $F(X)$. They lie in some stage $X_n$, and we can take $n$ even. So they have a common line in $X_{n+1}$. If they had two common lines, then these would be two common lines in some stage, but each stage is a partial plane. This is P1. The same argument with $n$ odd gives P2.

For P3 take the four points of the hypothesis. Suppose that a line $L$ of $F(X)$ contains three of them. Then $L$ is not in $X$, so it is new in some stage $X_{n+1}$. It contains exactly two points of $X_n$. But all four points are in $X_n$. This is a contradiction.
:::

::: example ex:plax-free-stages (Four points)
Let $X$ be four points $A, B, C, D$ with no line. Stage $1$ adds six lines. Three pairs of them have no common point, namely $AB$ and $CD$, $AC$ and $BD$, $AD$ and $BC$. Stage $2$ adds the three points $E_1, E_2, E_3$ where they meet. Now there are $7$ points and $6$ lines. In the Fano plane the three new points lie on a line. Here they do not, so stage $3$ adds the three lines $E_1 E_2$, $E_1 E_3$, $E_2 E_3$. Each point $E_i$ was already joined to $A, B, C, D$. So stage $3$ has $7$ points and $9$ lines.

The line $E_1 E_2$ meets the two old lines through $E_1$ and the two old lines through $E_2$. It has no common point with the two old lines through $E_3$. So each of the three new lines gets two new points, and stage $4$ has $13$ points and $9$ lines. @fig:plax-free shows these stages. The program below continues: stage $5$ has $13$ points and $33$ lines, and stage $6$ has $295$ points.
:::

```go file=examples/G25/planes/planes.go region=free
// JoinAll returns g with one new line {p, q} for each pair of points that lie on no common line.
func JoinAll(g Geometry) Geometry {
    on := g.joins()
    h := Geometry{Points: g.Points, Lines: slices.Clone(g.Lines)}
    for p := range g.Points {
        for q := range p {
            if len(on[p][q]) == 0 {
                h.Lines = append(h.Lines, []int{q, p})
            }
        }
    }
    return h
}

// FreeStage returns the stage n+1 of a free completion from the stage n.
func FreeStage(g Geometry, n int) Geometry {
    if n%2 == 0 {
        return JoinAll(g)
    }
    return JoinAll(g.Dual()).Dual()
}
```

Here `g.Dual()` exchanges points and lines, so the second step is the dual of the first.

::: figure fig:plax-free {fig=g25-plax-free width=0.95}
Stages 1, 2, 3 and 4 of the free completion of four points. The new elements of each stage are coloured. White dots are the three points of stage 2, and thick lines are the three lines of stage 3. In stage 4 each of these lines gets two new points.
:::

## No figure closes

A figure that closes needs a point or a line that has more incidences than the construction gives it. We make this precise.

::: definition def:plax-confined (Confined configuration) {lean="none: the tie waits for Math3/G25/Ch01ProjectivePlaneAxioms.lean"}
A **confined configuration** of a partial plane is a finite set $C$ of points and lines, not empty, such that each point of $C$ lies on at least three lines of $C$ and each line of $C$ contains at least three points of $C$.
:::

::: lean def:plax-confined
:::

Each finite projective plane is a confined configuration of itself. The figure of Desargues has ten points and ten lines, with three points on each line and three lines through each point. If the ten points and the ten lines are different, then it is confined.

::: theorem thm:plax-free (Confined configurations are old) {lean="none: this library has not stated it yet"}
Let $X$ be a partial plane. Each confined configuration of $F(X)$ is contained in $X$.
:::

::: proof
For an element $z$ of $F(X)$, a point or a line, let the height of $z$ be the least $n$ with $z \in X_n$. Let $C$ be a confined configuration that is not contained in $X$. The set $C$ is finite, so it has an element $z$ of largest height $n + 1 \ge 1$. The elements of height $n + 1$ are all points or all lines, so none of them is incident with $z$. So each element of $C$ that is incident with $z$ lies in $X_n$. But $z$ was added with exactly two incidences with elements of $X_n$. So $z$ has at most two incidences in $C$, and this is a contradiction.
:::

The word "incident" is used here for both kinds: a point is incident with the lines on which it lies, and a line with its points.

::: corollary cor:plax-free-desargues (The free plane on four points) {lean="none: this library has not stated it yet"}
Let $F = F(X)$ where $X$ consists of four points and no line.

1. $F$ is infinite, and no finite set of points and lines of $F$ is a projective plane.
2. Let $O$ be a point of $F$, let $a, b, c$ be three different lines through $O$, and let $A \ne A'$ on $a$, $B \ne B'$ on $b$ and $C \ne C'$ on $c$ be points different from $O$. Let $A, B, C$ not lie on one line, and let $A', B', C'$ not lie on one line. Then the three points $BC \cap B'C'$, $CA \cap C'A'$ and $AB \cap A'B'$ are different and do not lie on one line.
3. There are points as in part 2. So $F$ is not Desarguesian.
:::

::: proof
*Part 1.* A finite projective plane has at least three points on each line and three lines through each point, so it is confined. By @thm:plax-free it would be contained in $X$. But $X$ has no line. In particular, $F$ itself is not finite.

*Part 2.* The plan: if the three points lie on a line $h$, then the ten points and the ten lines of the figure are all different, and they form a confined configuration. We first compare the lines, then the points.

The three sides $BC, CA, AB$ are different, and so are $B'C', C'A', A'B'$, since the triangles do not lie on lines. Each side contains points of only two of the lines $a, b, c$ that are not $O$. For instance $BC$ is none of $a, b, c$: it contains $B$ and $C$, and $a, b, c$ have only the point $O$ in common. In particular $O$ is not on $BC$, since the line through $O$ and $B$ is $b$. If a side of the first triangle were a side of the second, then the common line would contain two different points of one of the lines $a, b, c$. For instance $BC = B'C'$ contains $B$ and $B'$, and $BC = C'A'$ contains $C$ and $C'$. So the common line would be $a$, $b$ or $c$, and we have excluded this.

So $P = BC \cap B'C'$, $Q = CA \cap C'A'$ and $R = AB \cap A'B'$ are defined. The point $P$ is not $O$. It is not $B$: otherwise $B'C'$ contains $B$ and $B'$, so it is $b$. For the same reason $P$ is none of $C, B', C'$. It is not $A$, since $A$ is not on $BC$, and it is not $A'$, since $A'$ is not on $B'C'$. If $P = Q$, then $P$ is on $BC$ and on $CA$, so $P = C$, which is excluded. By symmetry, the ten points $O, A, B, C, A', B', C', P, Q, R$ are different. In particular $P, Q, R$ are different.

Suppose that $P, Q, R$ lie on a line $h$. If $h = BC$, then $Q$ is on $BC$ and on $CA$, so $Q = C$, which is excluded. In the same way $h$ is none of the six sides. If $h = a$, then $Q$ is on $a$ and on $CA$, so $Q = A$, which is excluded. In the same way $h$ is not $b$ or $c$. So the ten lines $a, b, c, BC, CA, AB, B'C', C'A', A'B', h$ are different. Each of them contains three of the ten points: $a$ contains $O, A, A'$, the side $BC$ contains $B, C, P$, and $h$ contains $P, Q, R$. Each of the points lies on three of the lines: $O$ on $a, b, c$, the vertex $A$ on $a, CA, AB$, and $P$ on $BC, B'C', h$. So we have a confined configuration of $F$. By @thm:plax-free it lies in $X$, which has no line. This is a contradiction.

*Part 3.* The plane $F$ is infinite, so each of its lines has infinitely many points. Take a point $O$, three lines $a, b, c$ through $O$, and points $A \ne A'$ on $a$ and $B \ne B'$ on $b$, all different from $O$. Take $C$ on $c$ that is neither $O$ nor the point $c \cap AB$. Take $C'$ on $c$ that is not $O$, not $C$ and not $c \cap A'B'$. Then the hypotheses of part 2 hold, and the figure of Desargues does not close.
:::

In this plane no figure of Desargues closes. The same argument works for each figure with at least three points on each line and at least three lines through each point. An example is the figure of the theorem of Pappus, with nine points and nine lines, if its points and its lines are different.

::: remark rem:plax-free-reading (What the free plane tells us)
A statement that holds in all planes holds in $F$. Suppose that a figure can be drawn in $F$ up to its last line, and that the complete figure is confined. Then the last line does not exist in $F$. So no theorem can say that this figure closes in every plane. If you want the figure to close, then you must ask for it as an extra axiom. Chapter 2 does this with the figures of Desargues and Pappus, and it finds that each of them gives coordinates.
:::

::: check chk:plax-free
1. What is the free completion of the Fano plane? What is the free completion of three points and no line?
2. Stage $2$ of the free completion of four points has the seven points of a quadrangle with its three diagonal points. Why is it not the Fano plane?
3. In the proof of @thm:plax-free, where is it used that $C$ is finite?
:::
