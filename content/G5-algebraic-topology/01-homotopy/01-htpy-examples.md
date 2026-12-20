---
title: Spaces up to deformation
---

Draw the capital letters of a sans serif font as unions of segments and arcs in the plane. N3 told some of them apart up to homeomorphism by their cut points (@ex:mcon-letters): removing the crossing point of X leaves four pieces, while no point of T does that. Now let the strokes bend, stretch and shrink, but forbid cutting and gluing. Then the letter T can shrink to a point, and so can X: pull each arm into the centre. The letter O cannot do this, and the letter B seems different again, with two holes. Which letters are alike in this sense? Section 1.3 gives the answer, three classes, and Chapter 2 proves that the three classes differ.

To make "alike" precise we need maps that deform. That is the notion of homotopy of G1, Section 12.4, which this section recalls. First we recall the spaces on which the volume computes.

## Six spaces

Each new invariant of G5 is first computed on six spaces. Each is a polygon or a disc with glued edges, so its pieces are few.

1. The circle $S^1$, the interval $[0, 1]$ with $0$ glued to $1$ (@prop:spq-circle).
2. The figure eight $S^1 \vee S^1$, two circles glued at one point (@def:spq-wedge).
3. The spheres $S^n = \{ x \in \mathbb{R}^{n+1} : |x| = 1 \}$, the one point compactifications of $\mathbb{R}^n$ (@prop:tcpt-sphere). Each $S^n$ is the boundary of the closed disc $D^{n+1} = \{ x \in \mathbb{R}^{n+1} : |x| \le 1 \}$.
4. The torus $T^2$, the square with the word $a b a^{-1} b^{-1}$.
5. The projective plane $\mathbb{R}P^2$, the square with the word $abab$. It is also the disc $D^2$ with the word $aa$ on its boundary: each boundary point $z$ is glued to $-z$.
6. The Klein bottle $K$, the square with the word $a b a b^{-1}$.

The words are read as in @fig:spq-gluing-words. That figure gives the Klein bottle as $a b a^{-1} b$, read from another corner: start at the second edge of $a b a b^{-1}$ and exchange the names $a$ and $b$, and you get $a b a^{-1} b$. So the two words give the same square. The square of $\mathbb{R}P^2$ has two classes of vertices, while the squares of $T^2$ and $K$ have one. This difference matters in Chapter 3, and there the disc with the word $aa$ is the better model.

## Homotopies

In this volume a map is a continuous map, and $I = [0, 1]$. A homotopy from $f \colon X \to Y$ to $g \colon X \to Y$ is a map $H \colon X \times I \to Y$ with $H(x, 0) = f(x)$ and $H(x, 1) = g(x)$ (@def:fsp-homotopy). We write $H_t = H(\cdot, t)$, and $f \simeq g$ when $f$ and $g$ are homotopic. Think of $t$ as time: the maps $H_t$ form a film that starts at $f$ and ends at $g$. For a locally compact Hausdorff space $X$, a homotopy is the same as a path from $f$ to $g$ in the space $C(X, Y)$ with the compact open topology (@prop:fsp-homotopy-paths). For example, any two maps $f, g \colon X \to \mathbb{R}^n$ are homotopic by
$$ H(x, t) = (1 - t) f(x) + t g(x) . $$
The same formula works for maps into a convex set, and @sec:htpy-classes uses it often.

Most spaces of this chapter are quotients, such as the six spaces above, and a homotopy on a quotient space $Y$ is a map on $Y \times I$. To check that it is continuous we want $Y \times I$ to be a quotient of $X \times I$. G1 does not prove this, so we prove it here, with the exponential law (@thm:fsp-exponential-law).

::: lemma lem:htpy-quotient-product (A quotient map times the interval)
Let $q \colon X \to Y$ be a quotient map. Then $q \times \mathrm{id} \colon X \times I \to Y \times I$, $(x, t) \mapsto (q(x), t)$, is a quotient map.
:::

::: proof
The map $p = q \times \mathrm{id}$ is continuous and onto. Let $W$ be the set $Y \times I$ with the quotient topology of $p$. Each open set of $Y \times I$ is open in $W$, since $p$ is continuous. We show the converse: the identity map $j \colon Y \times I \to W$ is continuous.

The map $p \colon X \times I \to W$ is continuous. By part 1 of @thm:fsp-exponential-law, with $I$ as the second factor, the map $\hat{p} \colon X \to C(I, W)$, $\hat{p}(x)(t) = (q(x), t)$, is continuous. It takes the same value at $x$ and $x'$ when $q(x) = q(x')$. So by @thm:spq-quotient-universal there is a continuous map $h \colon Y \to C(I, W)$ with $h(y)(t) = (y, t)$. The interval $I$ is a locally compact Hausdorff space, so part 2 of @thm:fsp-exponential-law makes $(y, t) \mapsto h(y)(t) = (y, t)$ continuous from $Y \times I$ to $W$. This map is $j$.
:::

::: corollary cor:htpy-quotient-homotopy (Homotopies on a quotient)
Let $q \colon X \to Y$ be a quotient map and let $J \colon X \times I \to Z$ be a map with $J(x, t) = J(x', t)$ whenever $q(x) = q(x')$. Then $H(q(x), t) = J(x, t)$ defines a map $H \colon Y \times I \to Z$.
:::

::: proof
$J$ is constant on each set $(q \times \mathrm{id})^{-1}(y, t)$, so @thm:spq-quotient-universal and @lem:htpy-quotient-product give the continuous map $H$.
:::

So to deform the torus we deform the square, with a formula that agrees on the points that the word glues. This is how all homotopies of the six spaces are built.

## The plan of the volume

A homotopy equivalence (@sec:htpy-equivalence) shows that two spaces are alike. To show that two spaces are not alike we need invariants, objects that do not change under homotopy equivalence. Part I of the volume builds the first one, the fundamental group, in Chapters 2 to 4. Part II builds homology from cells and from singular simplices, in Chapters 5 to 8, and Part III builds cohomology, its products and Poincaré duality, in Chapters 9 to 12. Each invariant tells some of the six spaces apart. In this chapter only finite spaces have such a proof: there a combinatorial test decides everything (@sec:htpy-finite).

::: check chk:htpy-examples
1. Write a homotopy from the map $x \mapsto x^2$ of $\mathbb{R}$ to the constant map $0$.
2. Which point of the square is glued to the corner $(0, 0)$ in the torus? In the projective plane, with the word $abab$ read from $(0, 0)$ counterclockwise?
3. Let $q \colon [0, 1] \to S^1$ glue $0$ to $1$. Does $J(s, t) = (1 - t) s$ define a homotopy on $S^1$ by @cor:htpy-quotient-homotopy?
:::
