---
title: Dehn's algorithm
---

How can we see that a word $w$ is $1$ in a group $G = \langle S \mid R \rangle$? We may insert and delete relators, and the word can become much longer on the way. Dehn found groups in which it never has to: if $w = 1$, then some step makes $w$ shorter.

A cyclic conjugate of a word $xy$ is the word $yx$. We write $R^{\pm}$ for the finite set of all cyclic conjugates of the words $r$ and $r^{-1}$ with $r \in R$.

::: definition def:hypg-dehn-presentation (Dehn presentation)
Let $S$ be a finite generating set of $G$, and let $R$ be a finite set of words that are $1$ in $G$. $\langle S \mid R \rangle$ is a **Dehn presentation** of $G$ if each reduced word $w$ that is not empty and is $1$ in $G$ has a part $u$ such that $uv \in R^{\pm}$ for a word $v$ with $\ell(v) < \ell(u)$.
:::

In such a word $w = xuy$ we may replace $u$ by $v^{-1}$. The new word is shorter and has the same value in $G$.

::: algorithm alg:hypg-dehn-algorithm (Dehn's algorithm)
Input: a word $w$ in the letters $S^{\pm 1}$ and a Dehn presentation. Output: a word with the same value, which is empty exactly if $w = 1$ in $G$.

1. Delete parts $ss^{-1}$ and $s^{-1}s$ until $w$ is reduced.
2. Look for a part $u$ of $w$ with $uv \in R^{\pm}$ and $\ell(v) < \ell(u)$. If there is none, return $w$.
3. Replace $u$ by $v^{-1}$ and go to step 1.
:::

Each round makes $w$ shorter, so the algorithm stops. If the last word is not empty, then it is not $1$ in $G$, by the definition.

::: proposition prop:hypg-dehn-area (Dehn presentations and area)
Let $\langle S \mid R \rangle$ be a Dehn presentation of $G$. Then it is a presentation of $G$, and
$$ \operatorname{Area}(w) \leq \ell(w) \qquad \text{for each word } w \text{ that is } 1 \text{ in } G . $$ {#eq:hypg-linear}
:::

::: proof
In the free group $F(S)$ we have $xuy = x(uv)x^{-1} \cdot xv^{-1}y$. So each replacement splits off one conjugate of a relator or its inverse, since a cyclic conjugate is a conjugate. There are at most $\ell(w)$ replacements until the word is empty. So $w$ is a product of at most $\ell(w)$ such conjugates.
:::

A finite presentation satisfies a **linear isoperimetric inequality** if there is a constant $K$ with $\operatorname{Area}(w) \leq K \, \ell(w)$ for all words $w$ that are $1$ in $G$. The name comes from the plane, where the isoperimetric inequality bounds the area by the length of the boundary, but by its square. The group $\mathbb{Z}^2$ has only this weaker bound (@prop:wmet-area-square).

## Each hyperbolic group has one

::: theorem thm:hypg-dehn (Dehn presentations of hyperbolic groups)
Let $G$ be $\delta$-hyperbolic for the finite generating set $S$, and let $k > 8\delta + 1$ be an integer. Let $R$ be the set of all cyclically reduced words of length less than $2k$ that are not empty and are $1$ in $G$. Then $\langle S \mid R \rangle$ is a Dehn presentation of $G$. In particular $G$ is finitely presented, and its Dehn function is at most linear.
:::

::: proof
Call a word $u$ geodesic if $\ell(u)$ is the length of the element $u$ of $G$. Let $w$ be a reduced word that is not empty and is $1$ in $G$.

*Some part of $w$ with at most $k$ letters is not geodesic.* Suppose that all these parts are geodesic. The path of $w$ in the Cayley graph is a map $c \colon [0, \ell(w)] \to \mathrm{Cay}(G, S)$. If $|s - t| \leq k - 1$, then $s$ and $t$ lie in an interval of length at most $k$ with integer ends, or in the whole interval if $\ell(w) < k$. On it $c$ is a geodesic. So $c$ is a $(k-1)$-local geodesic with $k - 1 > 8\delta$. By @thm:hypg-local-geodesic its ends are different, so $w \neq 1$ in $G$, a contradiction.

*This part gives a relator.* Let $u$ be a shortest part of $w$ that is not geodesic, and let $v$ be a geodesic word with $u = v$ in $G$. Then $\ell(v) < \ell(u) \leq k$, so $uv^{-1}$ has fewer than $2k$ letters, and it is $1$ in $G$. It is cyclically reduced: $u$ and $v$ are reduced. If both ended with the same letter, we could cancel it, and $u$ without its last letter would be a shorter part that is not geodesic. The same holds for the first letters. If $v$ is empty and $u = su's^{-1}$, then $u'$ is not empty and $u' = 1$ in $G$, again a contradiction. So $uv^{-1} \in R$. The last sentence of the theorem is @prop:hypg-dehn-area.
:::

*The time.* We count as one step to move one letter, or to look up a word of at most $k$ letters in a fixed table. The table contains the words $u$ with at most $k$ letters that are not geodesic, each with a geodesic word $v$. Use two stacks. At the start the right stack holds $w$, with the first letter on top, and the left stack is empty. Move one letter from right to left. Then look if the last $1, 2, \dots, k$ letters on the left form a word $u$ of the table. If so, take $u$ away and put $v$ on the right stack. When the right stack is empty, the left stack holds a word whose parts with at most $k$ letters are all geodesic. By the proof above it is empty exactly if $w = 1$ in $G$.

Let $n = \ell(w)$. Each replacement makes the word shorter, so there are at most $n$. Each puts at most $k - 1$ letters back on the right stack. So at most $n + (k - 1)n = kn$ letters move from right to left, and at most $k$ look-ups follow each move. So for a fixed group the number of steps for the word problem is at most a constant times $n$.

The converse of @thm:hypg-dehn is also true: a finitely presented group with a linear isoperimetric inequality is hyperbolic. Gromov stated it [@gromov1987], and [@bridsonhaefliger1999, Chapter III.H] has a proof. More is known: if the Dehn function grows more slowly than $n^2$, then the group is hyperbolic, so the Dehn function is at most linear [@papasoglu1995]. We do not prove these two theorems, and we do not use them.

## One relator for a surface

For a surface group the set $R$ of @thm:hypg-dehn is large. One relator is enough. Let $G = \langle a, b, c, d \mid r \rangle$ with $r = [a, b][c, d]$. This is the group $\pi_1(M_2)$. Take the octagon $P$, its corners $v_0, \dots, v_7$, the motions $t_k$ and the group $\Gamma$ of @thm:qiso-octagon for genus $2$.

::: lemma lem:hypg-tiling-graph (The edges of the tiling)
There are generators $a, b, c, d$ of $\Gamma$ such that $g \mapsto gv_0$ is an isomorphism from the Cayley graph of $\Gamma$ for $\{ a, b, c, d \}$ to the graph of the corners and sides of the octagons $\gamma P$. At each vertex there are eight edges and eight octagons. The sides of each octagon, read in the positive direction from a suitable corner, give the word $[a, b][c, d]$.
:::

::: proof
All corners of octagons are in one orbit of $\Gamma$, and $\Gamma$ acts freely. So $g \mapsto gv_0$ is a bijection from $\Gamma$ to the set of corners. Let $v_k = h_kv_0$ with $h_k \in \Gamma$, $h_0 = 1$, and let $x_k = h_k^{-1}h_{k+1}$, with indices modulo $8$. The motion $t_k$ maps side $j(k)$ to side $k$ in the reverse direction, so with $j = j(k)$ we have $t_kh_{j+1} = h_k$ and $t_kh_j = h_{k+1}$. So $x_k = h_{j+1}^{-1}h_j = x_{j(k)}^{-1}$. For $a = x_0$, $b = x_1$, $c = x_4$, $d = x_5$ we get $x_2 = a^{-1}$, $x_3 = b^{-1}$, $x_6 = c^{-1}$, $x_7 = d^{-1}$. The product $x_0x_1 \cdots x_7 = h_0^{-1}h_0$ is $1$, so $[a, b][c, d] = 1$ in $\Gamma$.

The side $k$ of $\gamma P$ goes from $gv_0$ to $gx_kv_0$ with $g = \gamma h_k$. For a given $g$ and each $k$ there is exactly one such side. These are the eight sides that start at $gv_0$ when each octagon is read in the positive direction. Each edge at $gv_0$ is one of them, since it starts there for one of its two octagons. The eight edges have different directions, so the $x_k$ are eight different elements. Each $h_k$ is a product of elements $x_i$, and $t_k = h_kh_{j+1}^{-1}$. So $a, b, c, d$ generate $\Gamma$.
:::

::: lemma lem:hypg-surface-dehn (Dehn's algorithm for genus 2)
Let $w$ be a reduced word in $a^{\pm1}, b^{\pm1}, c^{\pm1}, d^{\pm1}$ that is not empty and is $1$ in $G$ or in $\Gamma$. Then $w$ has a part with at least $6$ letters that is a part of a cyclic conjugate of $r$ or $r^{-1}$. So $\langle a, b, c, d \mid r \rangle$ is a Dehn presentation, both of $G$ and of $\Gamma$, and $G \cong \Gamma$. Each word $w$ that is $1$ in $G$ has $\operatorname{Area}(w) \leq \frac14 \ell(w)$.
:::

::: proof
Since $r = 1$ in $\Gamma$, a word that is $1$ in $G$ is $1$ in $\Gamma$. So let $w = 1$ in $\Gamma$. By @lem:hypg-tiling-graph $w$ gives a closed path in the graph of the tiling. It never goes back on the edge from which it comes. Take the first part of the path that ends at a vertex where this part began. This part $p$ is a closed polygon without self-crossings. Let $B$ be the number of its edges. By the theorem of Jordan (@thm:exc-jordan-brouwer) it bounds a compact region $D$. No edge of the tiling crosses $p$ except at a vertex, so $D$ is a union of $F \geq 1$ octagons (@fig:hypg-dehn). If $F = 1$, then all $8$ letters of a cyclic conjugate of $r^{\pm1}$ stand in $w$. Let $F \geq 2$.

*A count of angles.* For a vertex $v$ on $p$ let $d(v)$ be the number of octagons of $D$ at $v$. The angle of $D$ at $v$ is $d(v)\frac{\pi}{4}$. A polygon in the plane can be cut by diagonals into $B - 2$ triangles. The same holds in the hyperbolic plane, since the map $z \mapsto \frac{2z}{1 + |z|^2}$ of the disc carries lines to straight chords. So $D$ has the area $(B - 2)\pi - \sum_v d(v)\frac{\pi}{4}$ (@prop:ccs-hyperbolic-area). But $D$ consists of $F$ octagons with the area $4\pi$ (@ex:qiso-octagon-numbers). Hence
$$ \sum_{v \in p} \bigl( 4 - d(v) \bigr) = 8 + 16F . $$ {#eq:hypg-angles}

*The runs.* For an octagon $f$ in $D$ let $e(f)$ be the number of its edges on $p$. They form $\rho(f)$ runs of consecutive edges of $f$. As $F \geq 2$, $e(f) \leq 7$. Each edge of $p$ belongs to one octagon in $D$, so $\sum_f e(f) = B$. A vertex $v$ on $p$ has $d(v) = 1$ exactly if it lies inside a run, so there are $\sum_f (e(f) - \rho(f))$ such vertices. All others have $d(v) \geq 2$. So the left side of @eq:hypg-angles is at most $2B + \sum_f (e(f) - \rho(f))$, and
$$ \sum_f \bigl( 3e(f) - \rho(f) - 16 \bigr) \geq 8 . $$
A term is positive only for $e(f) = 7$, with the value $4$, and for $e(f) = 6$ and $\rho(f) = 1$, with the value $1$. So at least two octagons have a run of at least $6$ edges. The vertex where $p$ begins and ends lies inside at most one of the two runs. The other run is a part of $w$ with at least $6$ letters.

*The consequences.* If $uv$ is a cyclic conjugate of $r^{\pm1}$ with $\ell(u) \geq 6$, then $\ell(v) \leq 2$. So we have a Dehn presentation of $G$ and of $\Gamma$, and by @prop:hypg-dehn-area both groups have the presentation $\langle a, b, c, d \mid r \rangle$. A replacement shortens the word by at least $4$, so there are at most $\frac14 \ell(w)$ of them.
:::

::: figure fig:hypg-dehn {fig=g17-hypg-dehn width=1.0}
A closed path in the graph of the octagon tiling and the region that it bounds, here with three octagons. Each of the two outer octagons has $7$ of its $8$ edges on the path. A replacement of one of these runs by the one edge that is left moves the path across the octagon.
:::

The same count works for each genus $g \geq 2$ with the $4g$-gon, and gives a run of at least $4g - 2$ of the $4g$ letters. For genus $1$ it fails, as it must: $\mathbb{Z}^2$ is not hyperbolic. In a large rectangle of squares, no square has more than two of its four edges on the boundary.

::: example ex:hypg-dehn-run (A word of length 16)
Let $w = c\,a\,b\,a^{-1}b^{-1}d^{-1}a\,b\,a^{-1}b^{-1}c\,d\,d\,c^{-1}d^{-1}c^{-1}$. The relation says $[a, b]\,c\,d\,c^{-1}d^{-1} = 1$, so $d^{-1}[a, b]\,c\,d = c$. The letters $6$ to $12$ of $w$ are the left side. We replace the $7$ letters by $c$ and get $c\,[a, b]\,c\,d\,c^{-1}d^{-1}c^{-1}$, a word of length $10$. Its letters $2$ to $9$ are $r$, and $cc^{-1}$ is left. So $w = 1$, with two replacements.

The commutator $aca^{-1}c^{-1}$ has only $4$ letters. So it has no part with $6$ letters, and $a$ and $c$ do not commute.
:::

::: check chk:hypg-dehn
1. Does $\langle a, b \mid [a, b] \rangle$ have the property of @def:hypg-dehn-presentation? Try $w = [a^2, b^2]$.
2. Which words of length at most $5$ are $1$ in $\pi_1(M_2)$?
3. Why does @prop:hypg-dehn-area give a presentation, although the definition asks only that the words of $R$ are $1$ in $G$?
:::
