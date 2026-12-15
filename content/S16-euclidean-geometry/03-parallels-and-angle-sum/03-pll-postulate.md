---
title: The parallel axiom
---

By @cor:pll-parallel-exists, through a point $P$ not on a line $\ell$ there is at least one parallel to $\ell$. Is there only one? Draw it, and the answer looks clear: any other line through $P$ is tilted, and it meets $\ell$ somewhere, perhaps far away (@fig:pll-playfair). But "far away" is beyond every drawing. In the nineteenth century mathematicians proved that Axioms 1 to 5 cannot decide the question. There is a geometry in which all of Axioms 1 to 5 are true, and in which many lines through $P$ miss $\ell$. The notes of the chapter tell this story. So we must decide by a new axiom.

::: figure fig:pll-playfair {fig=s16-pll-playfair width=0.6}
A line $\ell$ and a point $P$ not on it. The line $m$ through $P$ is parallel to $\ell$. Axiom 6 says that every other line through $P$, such as the two grey lines, meets $\ell$.
:::

::: definition def:pll-axiom-parallel (Axiom 6: the parallel axiom)
Let $\ell$ be a line and $P$ a point not on $\ell$. There is at most one line through $P$ that is parallel to $\ell$.
:::

Axiom 6 is the **parallel postulate** in the form that John Playfair gave it in 1795. Euclid stated it in another form, which we prove as @thm:pll-euclid-fifth below. Together with @cor:pll-parallel-exists, Axiom 6 says that through $P$ there is exactly one parallel to $\ell$.

From now on, a theorem that uses Axiom 6 says so in its proof. The first one is the converse of @thm:pll-alternate-parallel.

::: theorem thm:pll-parallel-alternate (Parallel lines make equal alternate angles)
If a transversal crosses two parallel lines, then each pair of alternate angles is equal, each pair of corresponding angles is equal, and each pair of co-interior angles adds up to $180^\circ$.
:::

::: proof
Let $\ell$ and $m$ be parallel, and let $t$ meet $\ell$ at $P$ and $m$ at $Q$. Let $\alpha$ be one of the alternate angles at $P$, between $\ell$ and $m$. By @lem:pll-angle-pairs it is enough to show that its alternate partner at $Q$ equals $\alpha$.

| Statement | Reason |
| --- | --- |
| 1. There is a line $m'$ through $Q$ whose alternate angle with $\alpha$ equals $\alpha$ | copy the angle $\alpha$ at $Q$ on the other side of $t$, @def:prf-axiom-protractor |
| 2. $m'$ is parallel to $\ell$ | 1 and @thm:pll-alternate-parallel |
| 3. $m$ is parallel to $\ell$, and $Q$ is on $m$ and on $m'$ | assumption, and 1 |
| 4. $m' = m$ | 2, 3 and Axiom 6, @def:pll-axiom-parallel |
| 5. The alternate partner of $\alpha$ at $Q$ equals $\alpha$ | 1 and 4 |

So the alternate angles are equal, and @lem:pll-angle-pairs gives the rest.
:::

The proof is short because the hard work is in @thm:pll-alternate-parallel and in the axiom. It is a pattern that we meet often: to prove a converse, build an object that has the property, and then show that it is the object that we started with.

::: corollary cor:pll-transitive (Two parallels to one line)
Let $\ell$ and $m$ be two different lines, both parallel to a line $n$. Then $\ell$ and $m$ are parallel.
:::

::: proof
Suppose that $\ell$ and $m$ meet at a point $P$. The point $P$ is not on $n$, because $\ell$ does not meet $n$. Then $\ell$ and $m$ are two different lines through $P$, both parallel to $n$. This contradicts Axiom 6. So $\ell$ and $m$ do not meet.
:::

::: corollary cor:pll-perp-to-parallel (Perpendicular to one, perpendicular to both)
Let $\ell$ and $m$ be parallel lines, and let $t$ be a line perpendicular to $\ell$. Then $t$ meets $m$, and $t$ is perpendicular to $m$.
:::

::: proof
Let $t$ meet $\ell$ at $P$. If $t$ did not meet $m$, then $t$ and $\ell$ would be two lines through $P$, both parallel to $m$. By Axiom 6 they would be the same line, which is false, since $t$ is perpendicular to $\ell$. So $t$ meets $m$ at a point $Q$, and $t$ is a transversal of $\ell$ and $m$. By @thm:pll-parallel-alternate the corresponding angles at $P$ and $Q$ are equal, and the one at $P$ is $90^\circ$.
:::

Euclid did not state Axiom 6. His fifth postulate says when two lines meet, and on which side [@heath1908]. In our book it is a theorem.

::: theorem thm:pll-euclid-fifth (Euclid's fifth postulate)
If a transversal of two lines makes two co-interior angles on one side with a sum less than $180^\circ$, then the two lines meet on that side of the transversal.
:::

::: proof
Let $t$ meet $\ell$ at $P$ and $m$ at $Q$, and let the co-interior angles $\angle 1$ at $P$ and $\angle 2$ at $Q$, on one side of $t$, have $\angle 1 + \angle 2 < 180^\circ$. If $\ell$ and $m$ were parallel, then $\angle 1 + \angle 2 = 180^\circ$ by @thm:pll-parallel-alternate. So they meet at a point $R$. Suppose that $R$ is on the other side of $t$. The co-interior angles on that side are $180^\circ - \angle 1$ and $180^\circ - \angle 2$, and they are two angles of the triangle $PQR$. Their sum is $360^\circ - (\angle 1 + \angle 2) > 180^\circ$, which contradicts @cor:pll-two-angles. So $R$ is on the given side.
:::

It helps to see the two directions side by side.

| Statement | Converse | Needs Axiom 6? |
| --- | --- | --- |
| Equal alternate angles, so the lines are parallel (@thm:pll-alternate-parallel) | Parallel lines, so the alternate angles are equal (@thm:pll-parallel-alternate) | the statement no; the converse yes |
| Two lines perpendicular to one line are parallel (@cor:pll-corresponding-parallel) | A line perpendicular to one of two parallels is perpendicular to the other (@cor:pll-perp-to-parallel) | the statement no; the converse yes |

::: example ex:pll-find-angles
The lines $\ell$ and $m$ are parallel, and a transversal $t$ crosses $\ell$ at $P$ with an angle of $58^\circ$. We find the four angles at the point $Q$ where $t$ crosses $m$. By @thm:pll-parallel-alternate, the corresponding angle at $m$ is $58^\circ$. The angle next to it on $m$ is $180^\circ - 58^\circ = 122^\circ$ by the linear pair, and the vertically opposite angles give the other two: $58^\circ$ and $122^\circ$. Each step has a reason, and only the first one needs that $\ell$ and $m$ are parallel.
:::

::: pitfall pit:pll-not-parallel (Equal angles only at parallel lines)
In a figure with many lines, it is easy to write "alternate angles, so they are equal" for two lines that only look parallel. @thm:pll-parallel-alternate needs that the lines are parallel, as a fact given or proved. If they are not known to be parallel, the alternate angles may differ, as in @fig:pll-angle-names. Before you use the theorem, name the two parallel lines and the transversal.
:::

::: check chk:pll-postulate
1. State Axiom 6 in your own words. What does @cor:pll-parallel-exists add to it?
2. The lines $\ell$ and $m$ are parallel, and a transversal makes the angle $73^\circ$ with $\ell$. Find the co-interior angle at $m$ on the same side.
3. Two co-interior angles of a transversal are $85^\circ$ and $92^\circ$. Do the lines meet? On which side?
:::
