---
title: Gluing along an action
---

Let $G = \{1, g\}$ be the group with two elements. It acts from the right on the set $X = \{1, 2, 3\}$, where $g$ exchanges $1$ and $2$ and fixes $3$. It acts from the left on $Y = \{a, b\}$, where $g$ exchanges $a$ and $b$. How can we multiply $X$ by $Y$ so that $G$ can pass from one factor to the other?

## Six pairs and three classes

The set $X \times Y$ has six pairs. We identify
$$ (x h, y) \sim (x, h y) \qquad \text{for } h \in G . $$ {#eq:cody-gluing}
For $h = g$, $x = 1$ and $y = b$ this says $(2, b) \sim (1, a)$, since $1 g = 2$ and $g b = a$. In the same way $(2, a) \sim (1, b)$. For $x = 3$ we get $(3, a) \sim (3, b)$, because $3 g = 3$. Three classes remain (@fig:cody-gluing).

::: figure fig:cody-gluing {fig=f14-cody-gluing width=0.8}
The six pairs $(x, y)$ of a three-point set and a two-point set. A line joins two pairs that the action of $g$ identifies. The numbers count the classes.
:::

The quotient is the set $X \times_G Y$ of F6 (@sec:kan-coends). A map from it to $Z$ is the same as a map $v \colon X \times Y \to Z$ with $v(xh, y) = v(x, hy)$. For a right module $M$ and a left module $N$ over a ring $R$, the tensor product $M \otimes_R N$ is the universal abelian group with $m r \otimes n = m \otimes r n$ (@def:tnsm-tensor-product, @thm:tnsm-universal).

## Functors as actions

A left $G$-set is a functor $\mathsf{B}G \to \mathsf{Set}$, and a right $G$-set is a functor $\mathsf{B}G^{\mathrm{op}} \to \mathsf{Set}$. Now replace $\mathsf{B}G$ by any small category $\mathcal{C}$. We treat a functor $F \colon \mathcal{C} \to \mathsf{Set}$ as an action. For $f \colon c \to c'$ and $x \in F(c)$ we write $f x = F(f)(x) \in F(c')$. Then $1 x = x$ and $(g f) x = g (f x)$. For a presheaf $W \colon \mathcal{C}^{\mathrm{op}} \to \mathsf{Set}$ and $w \in W(c')$ we write $w f = W(f)(w) \in W(c)$. Then $w 1 = w$ and $w (g f) = (w g) f$. We keep these two notations for the whole chapter.

To glue $W$ and $F$, take all pairs $(w, x)$ with $w \in W(c)$ and $x \in F(c)$ for the same object $c$, and identify
$$ (w f, x) \sim (w, f x) \qquad \text{for } f \colon c \to c' , \; w \in W(c') , \; x \in F(c) . $$ {#eq:cody-functor-gluing}
The first pair lives at $c$ and the second one at $c'$. This set is a coend, as in @eq:kan-coend-formula. Which rules make such quotients easy to compute? And what can we glue if $\mathcal{C}$ has a product $\otimes$?

::: check chk:cody-opening
1. Let $g$ fix both points of $Y = \{a, b\}$, and let $G$ act on $X = \{1, 2, 3\}$ as above. How many classes does $X \times Y$ have?
2. Let $Y = G$ with left multiplication. Show that each class of $X \times G$ contains exactly one pair $(x, 1)$.
3. Which elements does @eq:cody-functor-gluing identify if $\mathcal{C}$ has only identity morphisms?
:::
