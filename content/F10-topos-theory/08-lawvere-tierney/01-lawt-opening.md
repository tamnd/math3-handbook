---
title: To fill in a missing point
---

Take the open interval $(0, 1)$ of the real line and remove its middle point. The result is the open set
$$ U = (0, \tfrac12) \cup (\tfrac12, 1) . $$
The open sets of $\mathbb{R}$ form a Heyting algebra, and its negation sends an open set $W$ to the largest open set that misses $W$, the interior of $\mathbb{R} \setminus W$. We compute twice, as @fig:lawt-opening shows:
$$ \neg U = (-\infty, 0) \cup (1, \infty) , \qquad \neg\neg U = (0, 1) . $$
The first negation forgets the point $\tfrac12$, because an open set that misses $U$ cannot contain $\tfrac12$ either. The second negation then gives the full interval back. So "not not" fills in the missing point.

## What "not not" forgets

For each open $W$, the set $\neg\neg W$ is the interior of the closure of $W$ in the space. Here is the rule that the example shows. Let $F$ be a closed set of the space with no interior point, and let $W$ be open. Then $W \setminus F$ is open, and
$$ \neg\neg (W \setminus F) = \neg\neg W . $$
The reason is this. An open set $V$ that misses $W \setminus F$ has $V \cap W \subseteq F$, and $V \cap W$ is open, so $V \cap W$ is empty. Thus $W \setminus F$ and $W$ have the same negation, and so the same double negation.

A line segment in the plane is closed and has no interior point. So a picture with a line removed is as good as the full picture for each question that $\neg\neg$ can ask. The same holds for each closed set of measure zero on the line, since a nonempty open set has a positive length.

The converse fails. Build a closed set $C \subseteq [0, 1]$ in steps. First remove an open interval of length $\tfrac14$ from the middle of $[0, 1]$. At step $n$, remove an open interval of length $4^{-n}$ from the middle of each of the $2^{n-1}$ pieces. The removed lengths add up to $\sum_{n \ge 1} 2^{n-1} 4^{-n} = \tfrac12$. Each piece left after step $n$ has a length below $2^{-n}$, so $C$ contains no interval. Then $W = (0, 1) \setminus C$ is open and $\neg\neg W = (0, 1)$, but $W$ misses half of the length of the interval. So $\neg\neg$ does not see length. It sees only interior points.

## Three rules

On the open sets of a space, the operator $\neg\neg$ has three properties:
$$ \neg\neg X = X , \qquad \neg\neg\neg\neg W = \neg\neg W , \qquad \neg\neg (W \cap V) = \neg\neg W \cap \neg\neg V . $$
It keeps "true", it does nothing the second time, and it commutes with "and". It also makes each set larger: $W \subseteq \neg\neg W$. Section 8.2 proves all four facts in each Heyting algebra.

In a topos, the truth values form the object $\Omega$, and an operator on truth values is a map $j \colon \Omega \to \Omega$. This chapter takes the three rules as the definition of a *Lawvere-Tierney topology*. Each such $j$ says which subobjects are "dense", as $U$ is dense in $(0, 1)$. It gives a new topos: the objects for which a map on a dense part extends in exactly one way. For $\neg\neg$ on the sheaves on the line, this new topos is Boolean, and Section 8.9 shows that it is not the topos of sheaves on any space.

The operators $j$ turn out to be a third form of the topologies of Chapter 2. For presheaves, an operator is the same as a Grothendieck topology. But an operator lives inside the topos, so it makes sense in each topos, with no site. This lets us speak about the parts of a topos: each part is the topos of sheaves for one operator.

::: check chk:lawt-opening
In the open sets of $\mathbb{R}$, compute $\neg W$ and $\neg\neg W$ for $W = \mathbb{R} \setminus \mathbb{Z}$ and for $W = (0, 1) \cup (2, 3)$. Which of the two sets is equal to its double negation?
:::
