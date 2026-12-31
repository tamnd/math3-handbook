---
title: A map that homology does not see
---

Let $S^3 = \{ (z, w) \in \mathbb{C}^2 : |z|^2 + |w|^2 = 1 \}$, and identify $\mathbb{C}P^1$ with $S^2$. The Hopf map is
$$ \eta \colon S^3 \to S^2 , \qquad \eta(z, w) = [z : w] . $$ {#eq:hhgp-hopf-map}
Its fibres are circles. Each fibre is $\{ (\lambda z, \lambda w) : |\lambda| = 1 \}$, and @fig:hhgp-opening-fibres shows two of them after a stereographic projection to $\mathbb{R}^3$. The two circles are linked once.

::: figure fig:hhgp-opening-fibres {fig=g10-hhgp-hopf-fibres width=0.8}
Two fibres of the Hopf map $\eta$, drawn in $\mathbb{R}^3$ by the stereographic projection from the point $(0, -i)$ of $S^3$ (@eq:hhgp-stereo). The fibre over $[1 : 0]$ is the unit circle in the horizontal plane. The fibre over $[1 : 1]$ is a tilted circle. At each crossing a gap marks the strand behind, and the two circles link once.
:::

## What homology says

Homology does not see $\eta$. The reduced groups $\tilde{H}_k(S^3)$ are $0$ except for $k = 3$, and $\tilde{H}_k(S^2)$ is $0$ except for $k = 2$ (@thm:exc-spheres). So for each $k$ one of the two groups is $0$, and $\eta_* \colon \tilde{H}_k(S^3) \to \tilde{H}_k(S^2)$ is the zero map. A constant map also induces the zero map on every reduced group. Homology cannot tell $\eta$ from a constant map.

Cohomology with cup products can. In G5 you attached a $4$-cell to $S^2$ by $\eta$ and got $\mathbb{C}P^2$. The square of a generator of $H^2(\mathbb{C}P^2)$ generates $H^4$, so $\eta$ has Hopf invariant $\pm 1$, and $\eta$ is not nullhomotopic (@thm:cup-hopf-map).

So a map from $S^3$ to $S^2$ carries information that no homology group records. A map from a sphere is a test probe. Two probes can be the same up to homotopy, or not, and this chapter turns the probes into groups.

## Two small cases you know

You already know two cases.

1. For $n = 1$ the based homotopy classes of maps $S^1 \to X$ form the fundamental group $\pi_1(X, x_0)$ of G5 (@thm:fgrp-group).
2. The classes of maps $S^n \to S^n$ have a degree (@def:cell-degree). The map $z \mapsto z^k$ of $S^1$ has degree $k$, and each integer is a degree.

Here is a third case, which is new. By cellular approximation, each map $S^1 \to S^2$ is nullhomotopic (@cor:cell-spheres-homotopy). Maps $S^3 \to S^2$ are different. By the result above, $\eta$ is not nullhomotopic. Later in this chapter we find infinitely many classes of maps $S^3 \to S^2$, since the Hopf invariant takes infinitely many values on them.

## The questions of the chapter

The fibres of $\eta$ link once. The maps $(z, w) \mapsto [z^a : w^b]$ give fibres that link $a b$ times, as Section 1.9 shows by a program. Three questions follow.

1. Do the classes of maps $S^n \to X$ form a group, as they do for $n = 1$?
2. How do these groups depend on the base point, and how do they behave under products, coverings and the operations of homotopy theory?
3. Can we compute any of them that homology does not already give?

Sections 1.2 and 1.3 answer the first question: the classes form a group $\pi_n(X, x_0)$, abelian for $n \ge 2$, and $\pi_1$ acts on it. Sections 1.4 to 1.7 answer the second. Section 1.8 answers the third in one case: the Hopf invariant is a homomorphism $\pi_3(S^2) \to \mathbb{Z}$, and it sends the class $\eta$ to $\pm 1$. So $\pi_3(S^2)$ contains a copy of $\mathbb{Z}$. Chapter 3 shows that it is all of $\pi_3(S^2)$.

::: check chk:hhgp-opening
1. Why is $\eta_* \colon H_3(S^3) \to H_3(S^2)$ the zero map, although $\eta$ is onto?
2. Show that the fibre of $\eta$ over $[0 : 1]$ is the circle $\{ (0, \lambda) : |\lambda| = 1 \}$, and find the fibre over $[1 : 1]$.
3. Use @cor:cell-spheres-homotopy to show that each map $S^2 \to S^3$ is nullhomotopic.
:::
