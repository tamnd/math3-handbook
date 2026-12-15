---
title: The first theorems
---

We now have four axioms, and we can prove our first theorems. A proof can be written in sentences, as the proofs of @sec:prf-ruler were. While you learn, a table with two columns makes each reason easy to see.

::: definition def:prf-two-column (Two-column proof)
A **two-column proof** starts with the data (Given), the statement to prove (To prove) and a figure. Then comes a table. Each row has a statement on the left and its reason on the right. A reason is the data, an axiom, a definition, a theorem proved before, or earlier rows with a rule of logic or algebra. The last row is the statement to prove.
:::

## Vertically opposite angles

::: figure fig:prf-vertical {fig=s16-prf-vertical width=0.45}
The lines $AB$ and $CD$ meet at $O$. The angles 1 and 3 are vertically opposite angles, and angle 2 forms a linear pair with each of them.
:::

::: theorem thm:prf-vertical-angles (Vertically opposite angles are equal)
If two angles are vertically opposite angles, then they are equal.
:::

::: proof
Given: the lines $AB$ and $CD$ meet at $O$, with $O$ between $A$ and $B$ and between $C$ and $D$, as in @fig:prf-vertical. Write $\angle 1 = \angle AOC$, $\angle 2 = \angle COB$ and $\angle 3 = \angle BOD$.

To prove: $\angle 1 = \angle 3$.

| Statement | Reason |
| --- | --- |
| 1. $OA$ and $OB$ are opposite rays | Given, and @def:prf-segment-ray |
| 2. $\angle 1 + \angle 2 = 180^\circ$ | 1, and Axiom 4 (d): a linear pair |
| 3. $OC$ and $OD$ are opposite rays | Given, and @def:prf-segment-ray |
| 4. $\angle 2 + \angle 3 = 180^\circ$ | 3, and Axiom 4 (d): a linear pair |
| 5. $\angle 1 + \angle 2 = \angle 2 + \angle 3$ | 2 and 4: both are $180^\circ$ |
| 6. $\angle 1 = \angle 3$ | 5: subtract $\angle 2$ from both sides |

The same proof, with $\angle 3$ in place of $\angle 1$, shows that $\angle 2 = \angle AOD$, the fourth angle at $O$.
:::

Here is the same proof in sentences: angle 2 forms a linear pair with angle 1 and with angle 3, so both $\angle 1$ and $\angle 3$ are $180^\circ - \angle 2$. The proof in sentences is shorter, and it has the same reasons. From Chapter 6 on, most proofs of the book are in sentences.

::: example ex:prf-vertical-numbers (Using the theorem)
Two lines meet, and one of the four angles is $38^\circ$. The vertically opposite angle to it is $38^\circ$ by @thm:prf-vertical-angles. The other two angles form linear pairs with it, so they are $180^\circ - 38^\circ = 142^\circ$ each, by Axiom 4 (d).
:::

## A proof by contradiction

Some theorems say that something cannot happen. A good way to prove them is to assume that it does happen, and to reach a statement that contradicts an axiom or a theorem. Then the assumption is false. This is a proof by contradiction. You met one in S12, Chapter 8, where it proved that $\sqrt{2}$ is not a fraction.

::: theorem thm:prf-lines-meet-once (Two lines meet at most once)
Two different lines have at most one point in common.
:::

::: proof
Let $\ell$ and $m$ be different lines. Assume, for a contradiction, that they have two different points $P$ and $Q$ in common. Then $\ell$ is a line that contains $P$ and $Q$, and so is $m$. By Axiom 1 (a), there is only one line that contains $P$ and $Q$, so $\ell = m$. This contradicts the data that $\ell$ and $m$ are different. So the assumption is false, and $\ell$ and $m$ have at most one point in common.
:::

So two different lines either meet at exactly one point or do not meet at all. In the second case they are parallel; Chapter 3 is about them.

## The perpendicular at a point of a line

The next theorem needs a fact about the sides of a line.

::: lemma lem:prf-ray-one-side (A ray from a line stays on one side)
Let $P$ be a point of a line $\ell$, and let $X$ be a point not on $\ell$. Then all points of the ray $PX$ other than $P$ are on the side of $\ell$ that contains $X$. The ray opposite to $PX$, without $P$, is on the other side.
:::

::: proof
The lines $\ell$ and $PX$ are different, because $X$ is on one and not on the other, so by @thm:prf-lines-meet-once they meet only at $P$. Let $Y \ne P$ be a point of the ray $PX$. If $Y = X$ there is nothing to prove. Otherwise the segment $XY$ lies on the line $PX$, and it does not contain $P$, because $P$ is not between $X$ and $Y$ (it is the start of the ray). So the segment $XY$ does not meet $\ell$, and by Axiom 3 (b), $X$ and $Y$ are on the same side. For a point $Z \ne P$ of the opposite ray, $P$ is between $X$ and $Z$. So the segment $XZ$ meets $\ell$ at $P$, and by Axiom 3 (a), $Z$ is on the other side.
:::

::: theorem thm:prf-perpendicular-unique (One perpendicular at a point)
Let $P$ be a point of a line $\ell$. Then there is exactly one line through $P$ that is perpendicular to $\ell$.
:::

::: proof
Choose a point $A \ne P$ on $\ell$ (Axiom 1 (b)), and choose one side of $\ell$.

There is such a line. By Axiom 4 (b), there is a ray $PQ$ with $Q$ on the chosen side and $\angle APQ = 90^\circ$. So the line $PQ$ meets $\ell$ at $P$ with a right angle, and it is perpendicular to $\ell$.

There is only one. Assume, for a contradiction, that $m$ and $n$ are two different lines through $P$, both perpendicular to $\ell$, as in @fig:prf-perpendicular. By @lem:prf-ray-one-side, each of them has a ray from $P$ on the chosen side: a ray $PQ$ on $m$ and a ray $PR$ on $n$. Each line makes four angles with $\ell$ at $P$, and by @thm:prf-vertical-angles and Axiom 4 (d), if one of them is $90^\circ$, then all four are. So $\angle APQ = 90^\circ$ and $\angle APR = 90^\circ$. These are two rays on the chosen side with the same angle to $PA$, and Axiom 4 (b) says that there is only one such ray. So the rays $PQ$ and $PR$ are the same, and $m = n$ by Axiom 1 (a). This contradicts the assumption that $m$ and $n$ are different.
:::

::: figure fig:prf-perpendicular {fig=s16-prf-perpendicular width=0.49}
If $m$ and $n$ were both perpendicular to $\ell$ at $P$, the rays $PQ$ and $PR$ on the same side of $\ell$ would both make $90^\circ$ with $PA$. Axiom 4 (b) allows only one such ray.
:::

Look back at the proof: the figure shows two lines that cannot exist. A figure in a proof by contradiction often looks wrong, and it should: it draws the assumption that the proof shows to be false.

::: pitfall pit:prf-circular (A proof that assumes what it must prove)
Here is a "proof" of @thm:prf-vertical-angles.

| Statement | Reason |
| --- | --- |
| 1. $\angle 1 = \angle 3$ | vertically opposite angles |
| 2. $\angle 1 + \angle 2 = \angle 3 + \angle 2$ | add $\angle 2$ to both sides of 1 |
| 3. $\angle 1 + \angle 2 = 180^\circ$ and $\angle 3 + \angle 2 = 180^\circ$ | linear pairs |
| 4. So $\angle 1 = \angle 3$ | 2 and 3 |

Every step follows from the ones before, and the last line is true. But row 1 already is the statement to prove, and its reason "vertically opposite angles" is the theorem itself. The proof goes in a circle: it is correct only if the theorem is true. This error is called circular reasoning. To find it, read each reason and ask: is this the data, an axiom, a definition or a theorem proved before? If a reason is the theorem itself, or a theorem that needs it, the proof fails.
:::

Another frequent faulty reason is "from the figure". A figure can show that two lines meet, or that a point is inside an angle, only for the case drawn. In this book such a fact needs an axiom or a theorem, such as @lem:prf-ray-one-side.

::: check chk:prf-first-theorems
1. In @fig:prf-vertical, $\angle 2 = 3 \angle 1$. Find all four angles at $O$.
2. Write the proof of @thm:prf-lines-meet-once in two columns.
3. Two lines meet at $O$, and one of the four angles at $O$ is a right angle. Why are the other three right angles too?
:::
