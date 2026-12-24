---
title: Special cube complexes
---

In $S_\Gamma$ the hyperplanes and the letters are the same thing. For which other cube complexes can we use the hyperplanes as letters? Haglund and Wise found that four pictures must not occur (@fig:spcc-pathologies).

::: figure fig:spcc-pathologies {fig=g17-spcc-pathologies width=1.0}
The four forbidden pictures. In (a) and (b) edges with the same arrow are glued. (a) A hyperplane crosses itself. (b) A hyperplane has only one side. (c) A hyperplane osculates itself directly: two parallel edges start in the same vertex, the black point. The arrows are the parallel edges. (d) Two hyperplanes cross in one square, and at the black point they osculate: they have edges there that bound no common square. The strip in (c) has the fault (d) too.
:::

::: definition def:spcc-special (Special cube complex)
A nonpositively curved cube complex $X$ is a **special cube complex** if it has these properties.

1. No hyperplane crosses itself.
2. Each hyperplane has two sides.
3. No hyperplane osculates itself directly: two different parallel oriented edges never start in the same vertex.
4. No two hyperplanes cross and osculate. Let $H$ and $K$ cross, and let $e$, $f$ be oriented edges dual to $H$ and $K$ that start in the same vertex $x$. Then $e$ and $f$ are joined in the link of $x$. So they are sides of a square with a corner at $x$.
:::

This is [@haglundwise2008, Definition 3.2], where the name is A-special. An edge of $H$ may end where a parallel edge starts. This is an *indirect* self-osculation, and it is allowed.

::: example ex:spcc-special-salvetti (The Salvetti complex is special)
In a square of $S_\Gamma$ the opposite sides are the same loop with the same direction. So the oriented loop $v$ is parallel only to itself, and there is one hyperplane for each $v \in V$. The square of an edge $uv$ has the sides $u$ and $v$ with $u \neq v$, which gives 1. Also $v$ is not parallel to $\bar v$, which gives 2, and 3 holds since $v$ has no other parallel edge. If the hyperplanes of $u$ and $v$ cross, then $uv$ is an edge of $\Gamma$. All four pairs $u^{\pm}, v^{\pm}$ are corners of its square, which gives 4. The loop $v$ also ends where it starts, so indirect self-osculations occur.
:::

The Klein bottle with the word $a\,a\,b\,b$ is not special, by @ex:spcc-klein.

## Local isometries

A *cubical map* $\varphi \colon Y \to X$ sends each cube of $Y$ onto a cube of $X$ of the same dimension by an isometry. It sends the oriented edges at a vertex $y$ to oriented edges at $\varphi(y)$.

::: definition def:spcc-local-isometry (Local isometry)
Let $X$ and $Y$ be nonpositively curved cube complexes. A cubical map $\varphi \colon Y \to X$ is a **local isometry of cube complexes** if for each vertex $y$ of $Y$

1. different oriented edges that start in $y$ have different images;
2. if $e$ and $f$ start in $y$ and their images are joined in the link of $\varphi(y)$, then $e$ and $f$ are joined in the link of $y$.
:::

So the link of $y$ is mapped injectively onto a full subcomplex of the link of $\varphi(y)$. The name comes from the fact that such a map preserves small distances. We use only the two properties. Coverings are local isometries, and so is the inclusion $S_\Delta \to S_\Gamma$ for a full subgraph.

For the target $S_\Gamma$ a cubical map is a labelling. Each oriented edge of $Y$ gets a letter, and $\bar e$ gets the inverse letter. Opposite sides of a square have the same letter, and consecutive sides have joined letters. Conversely such a labelling gives a map: the directions of an $n$-cube have $n$ pairwise joined letters, so the cube has one image. The two properties then say:

- at each vertex at most one edge starts with a given letter;
- two edges that start in one vertex with joined letters are sides of a square.

::: theorem thm:spcc-special (Haglund and Wise)
Let $X$ be a nonpositively curved cube complex with finitely many hyperplanes. Let $\Gamma$ be the graph whose vertices are the hyperplanes of $X$, and in which two hyperplanes are joined exactly if they cross.

1. If $X$ is special, there is a local isometry $X \to S_\Gamma$.
2. If there is a local isometry from $X$ to $S_{\Gamma'}$ for some finite graph $\Gamma'$, then $X$ is special.
:::

::: proof
1\. By property 2 of @def:spcc-special the oriented edges dual to a hyperplane $H$ form two classes of parallel edges, and the reverse changes the class. Choose one class for each $H$. Its edges get the letter $H$, and their reverses get the letter $H^{-1}$. Opposite sides of a square have the same letter. Consecutive sides of a square are dual to hyperplanes that cross. These are different by property 1, so they are joined in $\Gamma$. This gives a cubical map $\varphi \colon X \to S_\Gamma$.

If two edges with the same letter start in $x$, they are parallel, so they are equal by property 3. If two edges with joined letters start in $x$, their hyperplanes cross, so they are sides of a square by property 4. Hence $\varphi$ is a local isometry.

2\. Take the letters from $S_{\Gamma'}$. Parallel edges have the same letter. Consecutive sides of a square have joined letters, which belong to different vertices of $\Gamma'$. So they are not dual to the same hyperplane, which is property 1. A letter is not its own inverse, which gives property 2. Two different edges that start in one vertex have different letters, which gives property 3. If $H$ and $K$ cross, their letters are joined, since this holds in the square where they cross. So two edges dual to them that start in one vertex are sides of a square, which is property 4.
:::

Now we compare the groups. A loop in $X$ can be deformed to an edge path, and the letters along this path give its image in $A_\Gamma$.

::: lemma lem:spcc-lift (Moves on words lift)
Let $\varphi \colon X \to S_\Gamma$ be a local isometry, and let $p$ be an edge path in $X$ with the word $w$. If $w'$ arises from $w$ by a swap or a cancellation, there is an edge path with the word $w'$ and the same ends that is homotopic to $p$.
:::

::: proof
Let $p$ run through $e$ and then $f$, with the letters $x$ and $y$, and let $q$ be the vertex between them. The edges $\bar e$ and $f$ start in $q$ with the letters $x^{-1}$ and $y$.

Let $x$ and $y$ be joined. Then $\bar e$ and $f$ are sides of a square. Replace $e, f$ by the other two sides of it. Opposite sides have the same letters, so the new word is $y\,x$. Let $y = x^{-1}$. Then $\bar e$ and $f$ start in $q$ with the same letter, so $f = \bar e$, and we can delete both.
:::

::: corollary cor:spcc-embedding (Embedding)
Let $\varphi \colon X \to S_\Gamma$ be a local isometry and $x$ a vertex of $X$. Then $\varphi_* \colon \pi_1(X, x) \to A_\Gamma$ is injective. An element $g$ is in the image exactly if a reduced word of $g$ is the word of a closed edge path at $x$, and then each reduced word of $g$ is one.

So the fundamental group of a special cube complex with finitely many hyperplanes, for example a compact one, is a subgroup of a right-angled Artin group. It has no torsion.
:::

::: proof
Let a closed edge path at $x$ have the word $w$, and let $w = 1$ in $A_\Gamma$. By @thm:spcc-normal-form swaps and cancellations lead from $w$ to the empty word. By @lem:spcc-lift the path is homotopic to the constant path. If $g$ is the image of a closed path, the same moves give a closed path with a reduced word of $g$. Further swaps give all reduced words. The last claim follows from @thm:spcc-special and @cor:spcc-subgroups.
:::

The proof uses no distances. A general local isometry between nonpositively curved cube complexes is injective on the groups too. The proof uses @thm:catz-cartan-hadamard, since local geodesics in a CAT(0) space are geodesics.

::: example ex:spcc-genus-two (A surface of genus 2)
Let $\Theta$ be the graph with two vertices and three edges between them. In $\Theta \times \Theta$ let $1, 3, 5$ be the edges of the first factor and $2, 4, 6$ those of the second. Take the six squares $1 \times 2$, $3 \times 2$, $3 \times 4$, $5 \times 4$, $5 \times 6$ and $1 \times 6$, so $i$ and $i + 1$ modulo $6$ (@fig:spcc-special). They contain all $4$ vertices and all $12$ edges of $\Theta \times \Theta$.

At each vertex start six edges, one for each $i$, and $i$ is joined to $i + 1$. So the link is a loop with six edges. Hence the squares form a closed surface $X$ that is nonpositively curved, with $\chi(X) = 4 - 12 + 6 = -2$. Orient each square by the orders of the two factors. Two neighbouring squares get contrary orientations, so change them in the second, fourth and sixth square. The surface is orientable and has genus $2$.

The two edges with the number $i$ are parallel, so there are six hyperplanes $H_1, \dots, H_6$, all circles of length $2$. Here $H_i$ and $H_{i+1}$ cross. All conditions of @def:spcc-special hold, since each $H_i$ has only one edge that starts in a given vertex, and $i$, $i + 1$ are joined in each link. So $\Gamma$ is the cycle with six vertices, and the group of the surface is a subgroup of $A_\Gamma$.
:::

::: figure fig:spcc-special {fig=g17-spcc-special width=1.0}
(a) The six squares of @ex:spcc-genus-two in a row of steps. The numbers name the edges, and edges with the same number and the same arrow are glued. The coloured lines are the hyperplanes. (b) The crossing graph of the hyperplanes is a cycle with six vertices.
:::

A compact cube complex $X$ is *virtually special* if some finite cover of it is special. Then $\pi_1(X)$ has a subgroup of finite index that is a subgroup of a right-angled Artin group.

::: check chk:spcc-special
1. A torus is one square with the word $[a, b]$. Is it special, and what is $\Gamma$?
2. Which of the four conditions can fail in a graph (a cube complex of dimension $1$)? Which group $A_\Gamma$ does @thm:spcc-special give for a finite graph?
:::
