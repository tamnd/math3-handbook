---
title: One picture, two formulas
---

Take four morphisms $f_i \colon A_i \to B_i$ for $i = 1, 2, 3, 4$, and draw the four boxes side by side. A formula applies one box after the other, in any order. This gives $4! = 24$ formulas, and one of them is
$$ (1 \otimes 1 \otimes 1 \otimes f_4) \circ (1 \otimes 1 \otimes f_3 \otimes 1) \circ (1 \otimes f_2 \otimes 1 \otimes 1) \circ (f_1 \otimes 1 \otimes 1 \otimes 1) . $$
All 24 are equal to $f_1 \otimes f_2 \otimes f_3 \otimes f_4$ by the interchange law. The picture has no order of the boxes.

But does the picture stand for one morphism? It leaves open four things.

1. *The order.* Two boxes side by side can be applied in two orders.
2. *The brackets.* Three strands $A$, $B$, $C$ can mean $(A \otimes B) \otimes C$ or $A \otimes (B \otimes C)$.
3. *The units.* The unit object $I$ is not drawn. A morphism $f \colon A \to I$ is a box with no strand below it, and $g \colon I \to B$ is a box with no strand above it.
4. *The curves.* On paper a strand is a curve. A formula has no curves.

The third point has a surprise. Put $f \colon A \to I$ above $g \colon I \to B$. The picture is $g \circ f$. If we now lift $g$ above $f$, it must pass the strand $A$ on the left or on the right:
$$ g \circ f , \qquad (1_B \otimes f) \circ (g \otimes 1_A) , \qquad (f \otimes 1_B) \circ (1_A \otimes g) . $$ {#eq:strd-three-orders}
These are three formulas for two boxes, up to unit maps. So we need a rule that also speaks about boxes without strands.

@sec:strd-diagrams and @sec:strd-interchange treat the order, @sec:strd-value adds brackets and units, and @sec:strd-isotopy treats the curves. The last three sections use the pictures. We read them as fixed in @sec:f14-how-to-use: $f$ above $g$ means $g \circ f$, and $f$ to the left of $g$ means $f \otimes g$.
