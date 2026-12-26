---
title: A distance is a set of morphisms
---

A town has four squares $a$, $b$, $c$, $d$ and six one-way streets. You need $2$ minutes from $a$ to $b$, $3$ from $b$ to $c$, $1$ from $c$ to $d$ and $5$ from $d$ to $a$. Two more streets go from $a$ to $c$ in $7$ minutes and from $c$ to $a$ in $9$ minutes. How long is the best trip between two squares, and which rules do these times obey?

## Two rules

Nobody takes the street from $a$ to $c$: the route through $b$ needs $2 + 3 = 5$ minutes. Let $t(x, y)$ be the time of the best trip from $x$ to $y$. Then $t(a, c) = 5$, and $t(c, a) = 1 + 5 = 6$ by the route through $d$. The way back takes longer than the way out, so $t$ is not a metric. Two rules still hold for all squares:
$$ 0 \ge t(x, x) , \qquad t(y, z) + t(x, y) \ge t(x, z) . $$ {#eq:enrc-two-rules}
The first says that you can stay where you are for free. The second says that a trip from $x$ to $y$ and a trip from $y$ to $z$ give a trip from $x$ to $z$.

Now look at a category $\mathcal{C}$. For all objects there are two maps of sets,
$$ 1 \to \operatorname{Hom}(x, x) , \qquad \operatorname{Hom}(y, z) \times \operatorname{Hom}(x, y) \to \operatorname{Hom}(x, z) . $$ {#eq:enrc-two-maps}
The first picks the identity, and the second is the composition. The two displays have the same shape. The number $t(x, y)$ stands for the set $\operatorname{Hom}(x, y)$, the sum for the product, $0$ for the one-point set, and the sign $\ge$ for an arrow. This is the match of @fig:enrc-two-readings.

## One definition with two values

The match becomes exact if we see the numbers as a category. Its objects are the elements of $[0, \infty]$, with one morphism $u \to v$ if $u \ge v$ and none otherwise. The sum makes it a monoidal category with the unit $0$. Then a table of times with @eq:enrc-two-rules is a set of objects with "hom objects" $t(x, y)$, an identity $0 \to t(x, x)$ and a composition $t(y, z) + t(x, y) \to t(x, z)$.

So composition does not need sets of morphisms. It needs a monoidal category $\mathcal{V}$ in which the hom objects live. This gives an *enriched category* over $\mathcal{V}$. Lawvere published this reading of metric spaces in 1973 [@lawvere1973].

A theorem about all enriched categories is a theorem about categories and a theorem about distances. The Yoneda lemma will say that a point of a metric space is known by its distances to all points. And what do Cauchy sequences say about categories? The last section answers this.

One warning: the arrows go from large to small. So a product of numbers in this category is a supremum.

::: check chk:enrc-opening
1. Find $t(b, a)$ and $t(d, c)$ in the town.
2. In the category $[0, \infty]$ with $u \to v$ for $u \ge v$, which object has exactly one arrow from each object?
:::
