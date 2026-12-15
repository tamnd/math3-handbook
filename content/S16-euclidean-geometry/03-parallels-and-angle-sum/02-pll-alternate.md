---
title: Equal alternate angles give parallel lines
---

Two lines of the plane are parallel when they have no point in common. This is the meaning of [[parallel]] from S7, and it is our definition. By @thm:prf-lines-meet-once, two different lines meet in one point or in no point, so two different lines that are not parallel meet in exactly one point.

How can we know that two lines never meet? We cannot follow them to the end. We need a test that we can check at one place, and the test uses a third line.

::: definition def:pll-transversal-angles (The angles at a transversal)
Let $\ell$ and $m$ be two lines, and let a third line $t$ meet $\ell$ at $P$ and $m$ at $Q$, with $P \ne Q$. The line $t$ is a transversal of $\ell$ and $m$. It makes four angles at $P$ and four at $Q$.

- Two angles, one at $P$ and one at $Q$, are alternate angles when both lie between $\ell$ and $m$, on opposite sides of $t$.
- Two angles, one at $P$ and one at $Q$, are corresponding angles when they lie on the same side of $t$. Also, the angle at $P$ is on the same side of $\ell$ as the angle at $Q$ is of $m$.
- Two angles, one at $P$ and one at $Q$, are co-interior angles when both lie between $\ell$ and $m$, on the same side of $t$.
:::

These are the names of S12, Chapter 1, where the shapes Z and F help the eye. @fig:pll-angle-names shows a pair of alternate angles and a pair of corresponding angles. The definition does not need $\ell$ and $m$ to be parallel: in the figure they are not.

::: figure fig:pll-angle-names {fig=s16-pll-angle-names width=0.91}
A transversal $t$ of two lines $\ell$ and $m$, which here are not parallel. (a) A pair of alternate angles, between $\ell$ and $m$ and on opposite sides of $t$. (b) A pair of corresponding angles, in the same position at $P$ and at $Q$.
:::

The eight angles come in pairs of vertically opposite angles and linear pairs. So if one pair of alternate angles is equal, all the other pairs are tied to it.

::: lemma lem:pll-angle-pairs (One equal pair gives the others)
Let $t$ be a transversal of $\ell$ and $m$. The following statements are equivalent: each one implies the others.

(a) One pair of alternate angles is equal.

(b) The other pair of alternate angles is equal.

(c) Each pair of corresponding angles is equal.

(d) Each pair of co-interior angles adds up to $180^\circ$.
:::

::: proof
Call the two alternate angles of (a) $\alpha$ at $P$ and $\alpha'$ at $Q$. The other alternate angle at $P$ forms a linear pair with $\alpha$, so it is $180^\circ - \alpha$ by @def:prf-axiom-protractor, and the other one at $Q$ is $180^\circ - \alpha'$. They are equal exactly when $\alpha = \alpha'$. So (a) and (b) are equivalent. The angle at $Q$ that corresponds to $\alpha$ is vertically opposite to $\alpha'$, so it equals $\alpha'$ by @thm:prf-vertical-angles. So this pair of corresponding angles is equal exactly when $\alpha = \alpha'$, and the other pairs of corresponding angles are handled in the same way, with linear pairs and vertically opposite angles. Last, the co-interior angle at $P$ on the side of $\alpha'$ is $180^\circ - \alpha$, and its partner at $Q$ is $\alpha'$. Their sum is $180^\circ$ exactly when $\alpha = \alpha'$.
:::

Now the test. It uses the exterior angle inequality, so it needs only Axioms 1 to 5.

::: theorem thm:pll-alternate-parallel (Equal alternate angles give parallel lines)
If a transversal of two lines makes a pair of equal alternate angles, then the two lines are parallel.
:::

::: proof
We use a proof by contradiction. Let $t$ meet $\ell$ at $P$ and $m$ at $Q$, and let the alternate angles be equal. Suppose that $\ell$ and $m$ are not parallel. Then they meet at a point $R$, which is on one side of $t$. @fig:pll-alternate-proof shows the triangle $PQR$. Let $S$ be a point of $m$ on the other side of $t$, so that $Q$ is between $R$ and $S$.

The angle $\angle SQP$ is an exterior angle of the triangle $PQR$ at $Q$, and $\angle QPR$ is one of its remote interior angles. The two angles are a pair of alternate angles of $t$, so they are equal by assumption, or the other pair is equal, and then they are equal by @lem:pll-angle-pairs. But by @thm:pll-exterior-inequality, $\angle SQP > \angle QPR$. This is a contradiction. So $\ell$ and $m$ are parallel.
:::

::: figure fig:pll-alternate-proof {fig=s16-pll-alternate-proof width=0.57}
If the lines $\ell$ and $m$ met at $R$, the alternate angle at $Q$ would be an exterior angle of the triangle $PQR$, and the alternate angle at $P$ would be a remote interior angle. They cannot be equal.
:::

With @lem:pll-angle-pairs, the test takes three forms.

::: corollary cor:pll-corresponding-parallel (Three tests for parallel lines)
Two lines are parallel if a transversal makes a pair of equal corresponding angles, or a pair of equal alternate angles, or a pair of co-interior angles with the sum $180^\circ$. In particular, two different lines perpendicular to one line are parallel.
:::

For the last sentence, take the line to which both are perpendicular as the transversal: the corresponding angles are both $90^\circ$.

## The perpendicular from a point

@ex:pll-no-two-perpendiculars showed that from a point $P$ not on a line $\ell$ there is at most one perpendicular to $\ell$. Now we show that there is one.

::: theorem thm:pll-perpendicular-exists (The perpendicular from a point to a line)
Let $\ell$ be a line and $P$ a point not on $\ell$. There is exactly one line through $P$ that is perpendicular to $\ell$.
:::

::: proof
Uniqueness is @ex:pll-no-two-perpendiculars. For existence, take two points $A$ and $B$ of $\ell$ (@def:prf-axiom-incidence). @fig:pll-perpendicular shows the construction. By @def:prf-axiom-protractor there is a ray from $A$ on the other side of $\ell$ from $P$ that makes the angle $\angle PAB$ with the ray $AB$. By @def:prf-axiom-ruler there is a point $Q$ on this ray with $AQ = AP$.

The points $P$ and $Q$ are on opposite sides of $\ell$, so the segment $PQ$ meets $\ell$ at a point $F$, by @def:prf-axiom-plane. If $F = A$, then $\angle PAB$ and $\angle QAB$ are equal and form a linear pair, so each is $90^\circ$, and the line $PA$ is perpendicular to $\ell$. If $F \ne A$, the triangles $PAF$ and $QAF$ have $AP = AQ$, the common side $AF$, and $\angle PAF = \angle QAF$. (If $F$ is on the ray $AB$, these are the two equal angles of the construction. If $F$ is on the opposite ray, they are their supplements, which are equal too.) By SAS, @def:cgr-axiom-sas, $\triangle PAF \cong \triangle QAF$, so $\angle PFA = \angle QFA$. These two angles form a linear pair, so each is $90^\circ$. The line $PF$ is perpendicular to $\ell$.
:::

::: figure fig:pll-perpendicular {fig=s16-pll-perpendicular width=0.49}
The perpendicular from $P$ to $\ell$. The point $Q$ is on the other side of $\ell$, with $AQ = AP$ and $\angle QAB = \angle PAB$. The segment $PQ$ meets $\ell$ at $F$ at a right angle.
:::

The point $F$ is the foot of the perpendicular from $P$ to $\ell$. Chapter 4 proves that $PF$ is the shortest segment from $P$ to a point of $\ell$.

The two theorems give a parallel through each point.

::: corollary cor:pll-parallel-exists (A parallel exists)
Let $\ell$ be a line and $P$ a point not on $\ell$. There is at least one line through $P$ that is parallel to $\ell$.
:::

::: proof
Let $PF$ be the perpendicular from $P$ to $\ell$, by @thm:pll-perpendicular-exists. Let $m$ be the line through $P$ perpendicular to the line $PF$, by @thm:prf-perpendicular-unique. The lines $\ell$ and $m$ are both perpendicular to $PF$, and they are different because $P$ is on $m$ and not on $\ell$. By @cor:pll-corresponding-parallel they are parallel.
:::

::: example ex:pll-test-parallel
A transversal crosses the lines $\ell$ and $m$. At its crossing with $\ell$ one angle is $64^\circ$, and at its crossing with $m$ the co-interior angle on the same side is $116^\circ$. Since $64^\circ + 116^\circ = 180^\circ$, the lines are parallel by @cor:pll-corresponding-parallel. If the second angle were $115^\circ$, the test would say nothing, and in fact the lines would meet. @sec:pll-postulate proves this.
:::

::: pitfall pit:pll-converse-direction (The test goes one way)
@thm:pll-alternate-parallel says: equal alternate angles, therefore parallel lines. Its converse says: parallel lines, therefore equal alternate angles. The converse is true too, but it is a different statement, and Axioms 1 to 5 cannot prove it. When a proof uses "parallel, so the alternate angles are equal", it must cite @thm:pll-parallel-alternate of the next section, which uses Axiom 6.
:::

::: check chk:pll-alternate
1. Two lines and a transversal make corresponding angles of $81^\circ$ and $81^\circ$. Are the lines parallel? Which result do you use?
2. Why does the proof of @thm:pll-alternate-parallel need a point $S$ on the other side of $t$?
3. In the proof of @thm:pll-perpendicular-exists, why do the segment $PQ$ and the line $\ell$ meet?
:::
