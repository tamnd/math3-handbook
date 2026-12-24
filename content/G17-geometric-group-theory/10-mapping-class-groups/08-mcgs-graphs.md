---
title: Graphs of arcs and curves
---

The mapping class group acts on graphs whose vertices are curves or arcs. These graphs are not locally finite, but they are hyperbolic. For arcs we prove this with one constant for all surfaces, after Hensel, Przytycki and Webb [@henselprzytyckiwebb2015].

Let $S$ be closed with a nonempty set $P$ of marked points. An arc has its ends in $P$, perhaps both at the same point, and it is embedded except for its ends, with no marked point inside. It is *essential* if it does not bound a disc without marked points inside. It is convenient to replace each marked point by a small hole. Let $F$ be the surface with these holes. Then an arc has its ends on $\partial F$, and isotopies may slide the ends along the circles.

::: definition def:mcgs-arc-graph (Arc graph)
The **arc graph** $\mathcal{A}(S)$ has the isotopy classes of essential arcs as vertices. Two different classes are joined by an edge of length $1$ if they have disjoint representatives in $F$. We write $d$ for the distance.
:::

The sphere with one marked point has no essential arc. The sphere with two marked points has one class. For all other surfaces $\chi(F) < 0$, and the universal cover $\tilde F$ is a closed disc without a part of its boundary circle. Its boundary consists of lines.

Two transverse arcs with different ends are tight if they have no bigon and no *half-bigon*: a disc in $F$ bounded by one piece of each arc and one segment of $\partial F$, where the two pieces meet only in one corner.

::: lemma lem:mcgs-arcs-tight (Tight arcs) {lean="none: arcs on surfaces are not in Mathlib"}
1. Finitely many essential arcs can be made pairwise tight by isotopies.
2. Let $a, b$ be tight essential arcs. A lift of $a$ and a lift of $b$ meet at most once. If they meet, their four ends lie on four different lines of $\partial \tilde F$.
3. Tight arcs that are isotopic to disjoint arcs are disjoint.
:::

::: proof
1. The proof of @lem:mcgs-tight-family works with bigons and half-bigons. A third arc runs through a smallest one from one arc side to the other: otherwise it would cut off a smaller one, or a piece of it would be homotopic into $\partial F$, against part 2 of the definition of tight or against essential.
2. The ends of one lift lie on two different lines, because the arc is essential. Suppose that two lifts meet twice, or meet and have ends on a common line. Then there is a disc $D$ in $\tilde F$ bounded by a piece $\alpha$ of a lift of $a$, a piece $\beta$ of a lift of $b$, and perhaps a segment $\epsilon$ of $\partial \tilde F$. Take one with as few crossings as possible. As before, no lift meets the interior of $D$. For a deck transformation $g \neq 1$ the interiors of $D$ and $gD$ are disjoint, by Brouwer's theorem. No such $g$ keeps a lift of an arc, since an arc is compact, so no two points of $\alpha$ or of $\beta$ are identified. If $\epsilon$ and $g\epsilon$ overlap, an end of an arc lies inside one of them or an end of $a$ is an end of $b$, and both are excluded. So $D$ is embedded in $F$ and is a bigon or half-bigon, a contradiction.
3. If tight arcs cross, two lifts cross, and by part 2 each separates the ends of the other. An isotopy lifts and keeps the lines on which the ends lie. So the arcs cross after each isotopy.
:::

## Unicorn arcs

Let $a$ and $b$ be tight, and choose an end $\alpha$ of $a$ and an end $\beta$ of $b$. We write $[x, y]_a$ for the piece of $a$ between $x$ and $y$. Let $\pi$ be a crossing such that $a' = [\alpha, \pi]_a$ and $b' = [\pi, \beta]_b$ meet only in $\pi$. Then $a' \cup b'$ is called a *unicorn arc* with the corner $\pi$. It is embedded. A lift of it starts on the line of a lift of $a$ and ends on the line of a lift of $b$ that crosses it. By part 2 of the lemma these lines are different, so a unicorn arc is essential.

We order the unicorn arcs by their pieces of $a$, the longest first. If one has a longer piece of $a$ than another, its corner does not lie on the piece of $b$ of the other. So its piece of $b$ is shorter. The unicorn path is the sequence
$$ \mathcal{P}(a, b) = (a = c_0, c_1, \dots, c_{n-1}, c_n = b), $$
where $c_1, \dots, c_{n-1}$ are the unicorn arcs in this order. It depends on the ends $\alpha, \beta$, which we do not write. It depends only on the isotopy classes: disjoint lifts of $b$ stay disjoint in an isotopy, so the order in which they cross a lift of $a$ does not change. $\mathcal{P}(b, a)$ is the reversed path. If $a$ and $b$ are disjoint, the path is $(a, b)$.

::: example ex:mcgs-unicorn (A path with three unicorn arcs)
In @fig:mcgs-unicorn the arcs $a$ and $b$ on a sphere with six marked points cross three times. From $\alpha$ the crossings along $a$ are $\pi_1, \pi_2, \pi_3$, and from $\beta$ the crossings along $b$ are $\pi_3, \pi_2, \pi_1$. Each of them is the corner of a unicorn arc. So the path has five vertices: $a$, the arcs with the corners $\pi_3, \pi_2, \pi_1$, and $b$.
:::

::: figure fig:mcgs-unicorn {fig=g17-mcgs-unicorn width=1.0}
Top left: two tight arcs with three crossings and the chosen ends $\alpha$ and $\beta$. The dots are marked points. The other pictures show the three unicorn arcs with the corners $\pi_3$, $\pi_2$ and $\pi_1$. Each two consecutive arcs of the path can be pushed off each other.
:::

::: lemma lem:mcgs-unicorn (Unicorn paths) {lean="none: arcs on surfaces are not in Mathlib"}
Let $a, b, d$ be pairwise tight essential arcs with chosen ends $\alpha, \beta, \delta$. We call two vertices close if they are equal or adjacent.

1. Consecutive arcs of $\mathcal{P}(a, b)$ are close.
2. For $c \in \mathcal{P}(a, b)$ there is a close vertex in $\mathcal{P}(a, d)$ or in $\mathcal{P}(d, b)$.
3. There are $c_{ab} \in \mathcal{P}(a, b)$, $c_{bd} \in \mathcal{P}(b, d)$, $c_{ad} \in \mathcal{P}(a, d)$ that are pairwise close.
4. For $0 \leq i < j \leq n$ the path $\mathcal{P}(c_i, c_j)$ is $(c_i, c_{i+1}, \dots, c_j)$, or $j = i + 2$ and $c_i, c_j$ are close.
:::

::: proof
1. Let $c = a' \cup b'$ with the corner $\pi$, and follow $a$ from $\alpha$ beyond $\pi$. If we never meet $b'$ again, $c$ is $c_1$, and we can push it off $a$. Otherwise let $\pi'$ be the first point of $b'$. Then $u = [\alpha, \pi']_a \cup [\pi', \beta]_b$ is a unicorn arc, and it is the one before $c$. The arcs $c$ and $u$ share a piece at each end, and between $\pi$ and $\pi'$ they are disjoint. So $u$ can be pushed off $c$. By symmetry $c_{n-1}$ and $b$ are close.

2. If $c \cap d = \emptyset$, take $d$. Otherwise let $\sigma$ be the first point of $c$ on $d$, seen from $\delta$. If $\sigma \in a$, then $[\alpha, \sigma]_a \cup [\sigma, \delta]_d$ is a unicorn arc for $a$ and $d$. It leaves $c$ at $\sigma$ and does not meet it again, so it can be pushed off $c$. If $\sigma \in b$, we get an arc in $\mathcal{P}(d, b)$.

3. If two of the arcs are disjoint, say $a$ and $b$, take $a, b, a$ for $c_{ab}, c_{bd}, c_{ad}$. If some $c_i$ misses $d$, take $c_i, d, d$. Otherwise let $\sigma_i$ be the first point of $c_i$ on $d$ from $\delta$, and write $c_i = a_i \cup b_i$. Since $\sigma_0 \in a$ and $\sigma_n \in b$, there is an $i$ with $\sigma_i \in a_i$ and $\sigma_{i+1} \in b_{i+1}$. By symmetry between $a$ and $b$ let $\sigma_i$ come before $\sigma_{i+1}$ on the way from $\delta$. Let $s = [\delta, \sigma_{i+1}]_d$. It meets $c_{i+1}$ only in $\sigma_{i+1}$. Among the points of $a \cap s$ let $\pi'$ be the nearest one to $\alpha$ along $a$. It exists and lies in $a_i$, because $\sigma_i \in s$. Now take
$$ c_{ab} = c_{i+1}, \qquad c_{bd} = [\beta, \sigma_{i+1}]_b \cup s, \qquad c_{ad} = [\alpha, \pi']_a \cup [\pi', \delta]_d . $$
By the choices these are vertices of the paths, and $c_{ab}, c_{bd}$ are close as in part 2. By part 1 the arcs $a_i$ and $b_{i+1}$ meet only in the corners of $c_i$ and $c_{i+1}$, and neither of these corners lies in $[\beta, \sigma_{i+1}]_b \cap [\alpha, \pi']_a$. So $c_{ad}$ and $c_{bd}$ share a piece of $d$ and are disjoint after it. Also $c_{ad}$ follows $a_{i+1}$, leaves $c_{i+1}$ at its corner, and does not meet it again. So all three are pairwise close.

4. By repeated use, and by symmetry, it is enough to treat $i = 0$ and $j = n - 1 \geq 2$. Let $c = c_{n-1} = a' \cup b'$ with the corner $\pi$. Since $c$ is the last unicorn arc, $a'$ meets $b$ only in $\pi$. Let $\tilde c$ be $c$ with $a'$ pushed off $a$ to the side on which $b'$ leaves. Then $\tilde c \cap a = (b' \cap a) \setminus \{ \pi \}$. If $\tilde c$ and $a$ are tight, the unicorn arcs for $a$ and $\tilde c$ have the same corners as $c_1, \dots, c_{n-2}$, and we are done.

Otherwise there is a smallest bigon or half-bigon $D$ of $\tilde c$ and $a$. Its side on $\tilde c$ contains the pushed copy of $a'$, since $a$ and $b$ are tight. This copy does not meet $a$. So $D$ is a half-bigon whose side on $\tilde c$ runs along the copy of $a'$ to $\pi$ and then along $b$ to the next point $\pi'$ of $a$. Let $a''$ be its side on $a$. A strand of $b$ that enters $D$ through $a''$ could leave only through $a''$ or $\partial F$, against tightness. So $a''$ meets $b$ only in $\pi'$, and $\pi \notin a''$. Hence $a''$ leads from $\pi'$ to the other end of $a$, not to $\alpha$. Push $\tilde c$ across $D$ to an arc $\bar c$. It is $a'' \cup [\pi', \beta]_b$ pushed off $a''$. The same argument with $a''$ instead of $a'$ shows: if $\bar c$ and $a$ were not tight, there would be a point of $b$ on $a$ such that the piece from there to $\alpha$ meets $b$ only in this point, and it is not $\pi$. This is impossible, since $a'$ ends at $\pi$. So $\bar c$ and $a$ are tight, with the crossings of $b'$ and $a$ except $\pi$ and $\pi'$.

If $\pi'$ is not the corner of a unicorn arc for $a$ and $b$, we are done as before. If it is, this unicorn arc $u$ has the longest piece of $a$, because no point of $b$ lies beyond $\pi'$. So $u = c_1$. The piece of $a$ between $\pi$ and $\pi'$ does not meet $b'$ inside. So $u$ is the arc before $c$ in the path, by part 1. Hence $j = 2$. Moreover $\bar c \cap a = \emptyset$, so $a$ and $c$ are close.
:::

## The arc graph is hyperbolic

::: theorem thm:mcgs-arc-graph (Hensel, Przytycki, Webb) {lean="none: arc graphs are not in Mathlib"}
Let $S$ be closed with $n \geq 1$ marked points, and not the sphere with one marked point. Then $\mathcal{A}(S)$ is connected. For each triangle with geodesic sides and with corners in vertices there is a vertex whose distance from each side is at most $7$. The graph is $100$-hyperbolic in the sense of @def:hypg-hyperbolic.
:::

::: proof
The sphere with two marked points gives one vertex. In all other cases unicorn paths connect any two vertices.

*Step 1.* Let $x_0, \dots, x_m$ be pairwise tight arcs with $m \leq 2^r$, with chosen ends. For each $c \in \mathcal{P}(x_0, x_m)$ there are an $i$ and a vertex of $\mathcal{P}(x_i, x_{i+1})$ at a distance of at most $r$ from $c$. This follows by $r$ uses of part 2 of @lem:mcgs-unicorn, where $d$ is an arc in the middle. If $x_i$ and $x_{i+1}$ are close for all $i$, some $x_i$ satisfies $d(c, x_i) \leq r$.

*Step 2: each $c \in \mathcal{P}(a, b)$ has a distance of at most $6$ from each geodesic $\mathcal{G}$ from $a$ to $b$.* Let $c$ have the largest distance $k$, and let $k \geq 1$. Go along the path from $c$ towards $a$, and let $a'$ be the first vertex with $d(a', c) = 2k$, or $a' = a$ if there is none. Define $b'$ in the same way towards $b$. The path $\mathcal{P}(a', b')$ contains $c$. Otherwise, by part 4 of the lemma, $a', c, b'$ are consecutive and $a', b'$ are close. Then both have a distance of at most $1 < 2k$ from $c$, so $a' = a$ and $b' = b$. But the path of two close arcs has no third vertex.

Let $a'', b'' \in \mathcal{G}$ be nearest to $a'$ and $b'$, so $d(a', a'') \leq k$ and $d(b', b'') \leq k$. Then $d(a'', b'') \leq 6k$. We go from $a'$ to $a''$, along $\mathcal{G}$ to $b''$, and to $b'$, always on geodesics. This path has at most $8k$ edges. By step 1 one of its vertices $x$ has $d(c, x) \leq \lceil \log_2 8k \rceil$. If $x \in \mathcal{G}$, then $d(c, x) \geq k$ by the choice of $k$. If $x$ lies between $a'$ and $a'' \neq a'$, then $a' \neq a$, and $d(c, x) \geq 2k - k = k$. The same holds at $b'$. So $k \leq 3 + \lceil \log_2 k \rceil$, which gives $k \leq 6$.

*Step 3.* Let $a, b, d$ be the corners of a triangle. Make them tight and choose ends. Take $c_{ab}, c_{bd}, c_{ad}$ from part 3 of the lemma. By step 2 each has a distance of at most $6$ from its side. So $c_{ab}$ has a distance of at most $7$ from each side.

*Step 4.* Let $x$ be a vertex on the side $\mathcal{G}$ from $a$ to $b$. For each vertex of $\mathcal{P}(a, b)$ mark a point of $\mathcal{G}$ at a distance of at most $6$, with $a$ for $a$ and $b$ for $b$. The marks of neighbours differ by at most $13$, so $x$ has a distance of at most $6$ from some mark, and of at most $12$ from a vertex $c$ of the path. By part 2 of the lemma and step 2, $c$ has a distance of at most $1 + 6$ from the other two sides. So $x$ has a distance of at most $19$ from them. For points inside edges we get $20$.

If the corners of a triangle lie inside edges, cut off the first and last piece of each side, shorter than $1$. The remaining sides and three sides of length at most $1$ form a hexagon with corners in vertices. Four triangles fill it, so each side lies in the $80$-neighbourhood of the others. For the triangle this gives less than $100$.
:::

::: definition def:mcgs-curve-graph (Curve graph)
Let $S_g$ be the closed surface of genus $g \geq 2$. The **curve graph** $\mathcal{C}(S_g)$ has the isotopy classes of essential curves as vertices. Two different classes are joined by an edge if they have disjoint representatives.
:::

Harvey introduced it as part of a complex [@harvey1981]. It is connected for $g \geq 2$: on a path as in @lem:mcgs-connected two curves that cross once lie in a torus with one hole, whose boundary is disjoint from both. Masur and Minsky proved that it is hyperbolic [@masurminsky1999]. We state the version with a constant [@henselprzytyckiwebb2015]: in $\mathcal{C}(S_g)$, for each $g \geq 2$, each geodesic triangle has a vertex at a distance of at most $17$ from its three sides. The same holds for the surfaces with holes whose curve graph, with this definition, is connected. This excludes the sphere with four holes and the torus with one hole. The proof goes from curves to arcs, and we do not give it.

The group itself is different from its graphs.

::: proposition prop:mcgs-not-hyperbolic (The group is not hyperbolic) {lean="none: mapping class groups are not in Mathlib"}
For $g \geq 2$ the group $\operatorname{Mod}(S_g)$ is not hyperbolic.
:::

::: proof
The group is finitely generated by @thm:mcgs-dehn-lickorish. Take two disjoint essential curves $a, b$ that are not isotopic. Then $T_a$ and $T_b$ commute. Let $T_a^mT_b^n = 1$. By @lem:mcgs-partner there is $c$ with $i(a, c) \geq 1$ and $i(b, c) = 0$. So $c = T_a^mT_b^n(c) = T_a^m(c)$, and @eq:mcgs-twist-formula gives $m = 0$. In the same way $n = 0$. So $\langle T_a, T_b \rangle \cong \mathbb{Z}^2$, and @cor:hypg-no-plane applies.
:::

::: check chk:mcgs-graphs
1. How many vertices has the arc graph of the sphere with three marked points?
2. Let $a$ and $b$ be tight with one crossing. Which unicorn paths do the four choices of ends give?
3. In step 2, what happens to the bound if part 2 of @lem:mcgs-unicorn gave the distance $2$ instead of $1$?
:::
