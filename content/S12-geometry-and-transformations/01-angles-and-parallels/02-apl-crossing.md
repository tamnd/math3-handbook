---
title: Two lines that cross
---

Open a pair of scissors. The two blades cross at the screw and make four angles. When you open the scissors wider, all four angles change, but the opposite angles stay equal. In S7 you saw this with a protractor. Here you prove it.

## Vertically opposite angles

In @fig:apl-crossing (a), the lines $l$ and $m$ cross at the point $O$ and make the angles $a$, $b$, $c$ and $d$. The angles $a$ and $b$ share an arm, and so do $b$ and $c$. The angles $a$ and $c$ do not share an arm: they face each other across $O$.

::: figure fig:apl-crossing {fig=s12-apl-crossing width=0.85}
(a) Two lines cross and make four angles. The angles $a$ and $c$ are vertically opposite, and so are $b$ and $d$. (b) The idea of the proof: $a$ and $b$ make a straight angle on $l$, and $b$ and $c$ make a straight angle on $m$.
:::

::: definition def:apl-vertically-opposite (Vertically opposite angles)
Two lines cross at a point $O$ and make four angles at $O$. Two of these angles that do not share an arm are **vertically opposite angles**.
:::

The arms of $c$ are the arms of $a$, made longer through $O$. The word "vertically" comes from the vertex. It does not mean "up and down".

## The theorem and its proof

::: theorem thm:apl-vertically-opposite (Vertically opposite angles are equal)
When two lines cross, the vertically opposite angles are equal.
:::

::: proof
Let the lines $l$ and $m$ cross at $O$ and make the angles $a$, $b$, $c$ and $d$, as in @fig:apl-crossing. We show that $a = c$.

The angles $a$ and $b$ are on the line $l$ at the point $O$, so $a + b = 180^\circ$. The angles $b$ and $c$ are on the line $m$ at the point $O$, so $b + c = 180^\circ$. Then
$$a = 180^\circ - b \quad \text{and} \quad c = 180^\circ - b,$$
so $a = c$. The same steps with $b$, $c$ and $d$ give $b = d$.
:::

In S7 you found the same fact with a protractor (@prop:prot-opposite), to the nearest degree and for the crossings that you measured. The proof shows that the angles are exactly equal for every pair of crossing lines.

::: example ex:apl-opposite-equation (An equation from opposite angles)
Two lines cross and make the vertically opposite angles $(3x + 10)^\circ$ and $(5x - 30)^\circ$. Find all four angles.

Vertically opposite angles are equal, so $3x + 10 = 5x - 30$. Take $3x$ from both sides: $10 = 2x - 30$. Add $30$ to both sides: $40 = 2x$, so $x = 20$. The two angles are $3 \cdot 20 + 10 = 70$ degrees and $5 \cdot 20 - 30 = 70$ degrees. Each of the other two angles is the supplement of $70^\circ$, so it is $110^\circ$.
:::

::: pitfall pit:apl-opposite-not-next (Opposite is not next to)
In @fig:apl-crossing (a) the angles $a$ and $b$ share an arm. They are not vertically opposite but supplementary, so their equation is $a + b = 180$, not $a = b$. Before you write the equation, ask: do the two angles share an arm?
:::

## Right angles at a crossing

Two lines are perpendicular when they cross at a right angle. In S7 you saw that one right angle at a crossing gives four (@prop:pla-one-right-four). Now the theorem gives a short proof. In @fig:apl-perp (a), let $a = 90^\circ$. The angle $c$ is vertically opposite to $a$, so $c = 90^\circ$. The angle $b$ is the supplement of $a$, so $b = 180^\circ - 90^\circ = 90^\circ$. Then $d = b = 90^\circ$.

::: figure fig:apl-perp {fig=s12-apl-perp width=0.85}
(a) One right angle at a crossing makes all four angles right angles. (b) At the point $P$ of $l$, the line $m$ is perpendicular to $l$. The line $n$ makes $70^\circ$ with $l$, so it is not perpendicular to $l$.
:::

How many lines through a point $P$ of a line $l$ are perpendicular to $l$? For the answer we need a fact about the protractor from S7. Put the centre of a protractor on $P$ and its base line on $l$. Then each number from $0$ to $180$ on the protractor gives one ray from $P$ on that side of $l$, and two different numbers give two different rays. We call this the protractor fact, and we use it again in @sec:apl-parallel-test.

::: proposition prop:apl-one-perpendicular (One perpendicular at a point of a line)
Let $P$ be a point of a line $l$. Exactly one line through $P$ is perpendicular to $l$.
:::

::: proof
Choose one side of $l$ and one ray of $l$ from $P$. By the protractor fact, there is a ray from $P$ on that side that makes $90^\circ$ with the ray of $l$. The line of this ray crosses $l$ at a right angle, so it is perpendicular to $l$.

Now let $m$ and $n$ be two lines through $P$ that are both perpendicular to $l$. Each of them has a ray from $P$ on the chosen side that makes a right angle with the ray of $l$. By the protractor fact, this is the same ray, so $m$ and $n$ have two points in common. Only one line goes through two different points, so $m = n$.
:::

::: check chk:apl-crossing
1. Two lines cross. One of the four angles is $38^\circ$. Find the other three.
2. Two vertically opposite angles are $(2x + 25)^\circ$ and $(4x - 15)^\circ$. Find $x$ and the four angles.
3. Two angles at a crossing share an arm. One is $(x + 40)^\circ$ and the other is $(2x + 20)^\circ$. Find both angles.
:::
