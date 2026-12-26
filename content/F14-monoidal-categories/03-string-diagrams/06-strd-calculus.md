---
title: Equations between pictures
---

A monoid object $M$ has a product $m \colon M \otimes M \to M$ and a unit $i \colon I \to M$ (@def:mcc-monoid-object). In pictures $m$ is a point where two strands join, and $i$ is a point where a strand begins. The associative law says that two trees with three leaves are equal. The move cannot change which strands join first, so we add this law as a rule. How do we calculate with the move and such rules together?

## Diagrams with rules

Let $R$ be a set of pairs $(d_i, e_i)$ of parallel diagrams over $\Sigma$. We write $d \sim_R d'$ if we come from $d$ to $d'$ by finitely many steps as in @cor:strd-sound.

::: proposition prop:strd-presentation (Boxes and equations)
Let $\Sigma$ be a monoidal signature and $R$ a set of pairs of parallel diagrams.

1. The words over $S$ and the classes of diagrams under $\sim_R$ form a strict monoidal category $\mathcal{D}(\Sigma \mid R)$, with the operations of $\mathcal{D}(\Sigma)$.
2. Let $\mathcal{C}$ be a strict monoidal category and $X$ an assignment of $\Sigma$ with $d_i(X) = e_i(X)$ for each pair in $R$. Then there is exactly one strict monoidal functor $\mathcal{D}(\Sigma \mid R) \to \mathcal{C}$ that sends each letter $a$ to $X_a$ and each box $f$ to $X_f$. Each strict monoidal functor $\mathcal{D}(\Sigma \mid R) \to \mathcal{C}$ arises in this way.
:::

::: proof
Let $d \sim_R d'$. Then $e \circ d \sim_R e \circ d'$ and $d \circ h \sim_R d' \circ h$ for diagrams $e$ and $h$ that fit, since the steps allow any layers above and below. Also $x \cdot d \cdot y \sim_R x \cdot d' \cdot y$: a replacement of $x' \cdot d_i \cdot y'$ becomes one of $x \, x' \cdot d_i \cdot y' \, y$, and the case of a move is in the proof of @thm:strd-free. So $\circ$ and $\otimes$ are defined on the classes under $\sim_R$. The axioms hold in $\mathcal{D}(\Sigma)$, and $\sim_R$ contains $\sim$, so they hold for the larger classes. This proves part 1.

For part 2 let $D \colon \mathcal{D}(\Sigma) \to \mathcal{C}$ be the functor of @thm:strd-free for $X$. By @cor:strd-sound it has equal values on $d$ and $d'$ if $d \sim_R d'$. So it defines a functor on $\mathcal{D}(\Sigma \mid R)$, and this functor is strict monoidal since $D$ is. Let $Q \colon \mathcal{D}(\Sigma) \to \mathcal{D}(\Sigma \mid R)$ be the strict functor that sends a diagram to its class. Two functors as in the claim agree after the composite with $Q$, by @thm:strd-free. Since $Q$ is surjective on morphisms, they are equal. Conversely, let $E \colon \mathcal{D}(\Sigma \mid R) \to \mathcal{C}$ be strict monoidal. Then $E \circ Q$ comes from the assignment $X_a = E(a)$, $X_f = E(f)$, and $d_i(X) = E(Q(d_i)) = E(Q(e_i)) = e_i(X)$.
:::

::: example ex:strd-monoid (The rules of a monoid)
Let $\Sigma$ be the signature of a monoid, with $m \colon a \, a \to a$ and $i \colon () \to a$. Let $R$ have the three equations
$$ m \circ (m \otimes 1) = m \circ (1 \otimes m) , \qquad m \circ (i \otimes 1) = 1_a , \qquad m \circ (1 \otimes i) = 1_a . $$
By @prop:strd-presentation a strict monoidal functor from $\mathcal{D}(\Sigma \mid R)$ to a strict monoidal category $\mathcal{C}$ is the same as a monoid object of $\mathcal{C}$. So an equation that we prove once with these pictures holds for all monoid objects.
:::

## Scalars

Chapter 1 used the Eckmann-Hilton argument to prove that $s \circ t = t \circ s$ in $\operatorname{End}(I)$ (@cor:mnct-scalars). In @fig:strd-scalars two boxes move around each other.

::: figure fig:strd-scalars {fig=f14-strd-scalars width=0.95}
Two scalars commute. The box $s$ goes down on the left side of $t$. The first picture is $t \circ s$, and the last one is $s \circ t$. In between, $s$ and $t$ stand side by side, first with $s$ higher, then at the same height, then with $t$ higher.
:::

All words are empty, so there are only two lists of layers. They differ by one move with $u = v = w = ()$.

::: pitfall pit:strd-scalar (A scalar does not pass through a strand)
A scalar $s$ on the left of a strand $a$ is the layer $((), s, a)$, and on the right it is $(a, s, ())$. No moves lead from one to the other, because a diagram with one layer has no moves. By @prop:mnct-two-actions there is a monoidal category in which the two values are different: the number $i$ on the left of $\overline{\mathbb{C}}$ gives multiplication by $i$, and on the right by $-i$. In $\mathsf{Vect}_K$ the two values are equal, but this is an extra rule in $R$.
:::

## Products and reflections

How does the rule $(g \otimes k) \circ (f \otimes h) = (g \circ f) \otimes (k \circ h)$ look? The left side reads the picture row by row, as $f, h, g, k$, and the right side reads it column by column, as $f, g, h, k$. These lists differ by one move, that of $h$ and $g$, and the picture is the same.

A picture can also be reflected in a vertical line and in a horizontal line. For the mirror image we reverse all words and exchange left and right in each layer. For the picture upside down we exchange the source and the target of each box and reverse the order of the layers. Both reflections send the two pairs of @eq:strd-move to two pairs of the same kind. So if $d \sim_R d'$, then the reflected diagrams are related by the reflected rules, and one proof gives four: the picture, its mirror image, the picture upside down, and the picture turned by a half turn.

The mirror image of the rules of a monoid is the same set of rules. Upside down they become rules for a box $a \to a \, a$ and a box $a \to ()$. These are the comonoid objects of Chapter 4.

::: check chk:strd-calculus
1. Draw the three rules of @ex:strd-monoid as pictures. Which picture is the right side of the unit rules?
2. A box $z \colon a \to a$ satisfies $z \circ z = z$. Simplify $(z \otimes z) \circ (z \otimes 1)$ under this rule.
3. Which of the four pictures of "a scalar on the left of $a$" have the scalar on the right of $a$?
:::
