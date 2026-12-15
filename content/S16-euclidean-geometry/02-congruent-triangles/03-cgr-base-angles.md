---
title: The base angles of an isosceles triangle
---

An isosceles triangle has two equal sides. Let $ABC$ be a triangle with $AB = AC$. The third side $BC$ is called the base, and $A$ is the apex. The angles $\angle B$ and $\angle C$ at the ends of the base are the **base angles**. A drawing suggests that they are equal, and S12 found this by folding the triangle along a line through $A$. Here is a proof from the axioms.

::: theorem thm:cgr-base-angles (Base angles)
In a triangle $ABC$ with $AB = AC$, the base angles are equal: $\angle B = \angle C$.
:::

The proof compares the triangle with itself. Read the triangle once as $ABC$ and once as $ACB$, as in @fig:cgr-base-angles. The matching is $A \to A$, $B \to C$ and $C \to B$.

::: figure fig:cgr-base-angles {fig=s16-cgr-base-angles width=0.68}
(a) A triangle with $AB = AC$. (b) The same triangle, turned over and read as $ACB$. The matching $A \to A$, $B \to C$, $C \to B$ is a congruence, so the base angles are equal.
:::

::: proof
| Statement | Reason |
| --- | --- |
| 1. $AB = AC$ | given |
| 2. $\angle BAC = \angle CAB$ | the same angle, read in the other order |
| 3. $AC = AB$ | given |
| 4. $\triangle ABC \cong \triangle ACB$ | SAS, @def:cgr-axiom-sas, with 1, 2 and 3 |
| 5. $\angle ABC = \angle ACB$ | corresponding parts of 4: $B \to C$ |
:::

The proof may look like a trick. SAS speaks about two triangles, and here there is only one. But the definition of congruence (@def:cgr-congruent) is about a matching of corners, and nothing in it asks for two different triangles. The matching $A \to A$, $B \to C$, $C \to B$ of the triangle with itself is a fair matching, and SAS applies to it. This proof is due to Pappus of Alexandria, more than 1500 years ago. Euclid's own proof is longer; the notes of this chapter describe it.

Two facts follow at once. An equilateral triangle has three equal sides, so it is isosceles in three ways.

::: corollary cor:cgr-equilateral (Equilateral triangles)
The three angles of an equilateral triangle are equal.
:::

::: proof
Let $AB = BC = CA$. From $AB = AC$, @thm:cgr-base-angles gives $\angle B = \angle C$. From $BA = BC$, the same theorem with $B$ as the apex gives $\angle A = \angle C$. So all three angles are equal.
:::

What about the converse? The converse of @thm:cgr-base-angles says: if $\angle B = \angle C$, then $AB = AC$. It is true as well. Its proof needs the test ASA of the next section, and Chapter 4 gives it.

The next example uses the theorem together with the linear pair part of the protractor axiom, @def:prf-axiom-protractor: two angles that make a straight line add up to $180^\circ$.

::: example ex:cgr-extended
Let $ABC$ be a triangle with $AB = AC$. Extend $AB$ beyond $B$ to a point $D$, and extend $AC$ beyond $C$ to a point $E$, with $BD = CE$. We prove that $\angle DBC = \angle ECB$ and that $DC = EB$. Draw the figure before you read on.

| Statement | Reason |
| --- | --- |
| 1. $\angle ABC = \angle ACB$ | base angles, @thm:cgr-base-angles |
| 2. $\angle DBC = 180^\circ - \angle ABC$ | $A$, $B$, $D$ on a line: a linear pair, @def:prf-axiom-protractor |
| 3. $\angle ECB = 180^\circ - \angle ACB$ | $A$, $C$, $E$ on a line: a linear pair |
| 4. $\angle DBC = \angle ECB$ | 1, 2 and 3 |
| 5. $BD = CE$ | given |
| 6. $BC = CB$ | the same segment |
| 7. $\triangle DBC \cong \triangle ECB$ | SAS, with 5, 4 and 6 |
| 8. $DC = EB$ | corresponding parts of 7 |

In row 7 the matching is $D \to E$, $B \to C$, $C \to B$. The angle at $B$ is included between $DB$ and $BC$, and the angle at $C$ between $EC$ and $CB$, as SAS needs.
:::

The angles $\angle DBC$ and $\angle ECB$ below the base are equal. Euclid proved this together with the base angles theorem, in the fifth proposition of his first book [@heath1908].

::: check chk:cgr-base-angles
1. In the triangle $PQR$ we know $PQ = PR$. Which two angles are equal? Which side is the base?
2. In a triangle $ABC$ with $AB = AC = 7$ cm, $BC = 4$ cm and $\angle B = 73^\circ$, what is $\angle C$?
3. In the proof of @thm:cgr-base-angles, why can we not write $\triangle ABC \cong \triangle ABC$ in row 4 and get the same result?
:::
