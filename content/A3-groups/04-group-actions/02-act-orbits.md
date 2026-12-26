---
title: Orbits and stabilizers
---

Turn the plane by quarter turns about the origin and watch the points of a grid. The point $(2, 1)$ goes to $(-1, 2)$, then to $(-2, -1)$, then to $(1, -2)$, and back. These four points are the places that $(2, 1)$ can reach, and the 25 points of the grid fall into such groups (@fig:act-grid-orbits).

::: figure fig:act-grid-orbits {fig=a3-act-grid-orbits width=0.5}
The group of the four quarter turns about the origin acting on the 25 points $(x, y)$ with $|x|, |y| \leq 2$. The points of one colour form an orbit. The origin is an orbit with one point, and the other 24 points form six orbits of four. The dashed square joins the orbit of $(2, 1)$.
:::

## Orbits

::: definition def:act-orbit (Orbit)
Let $G$ act on $X$ and let $x \in X$. The **orbit** of $x$ is the set
$$ G \cdot x = \{ g \cdot x : g \in G \} $$
of the points to which an element of $G$ moves $x$.
:::

::: lean def:act-orbit
:::

::: proposition prop:act-orbits-partition (Orbits form a partition)
Let $G$ act on $X$. The relation $x \sim y$ when $y = g \cdot x$ for some $g \in G$ is an [[equivalence-relation|equivalence relation]], and its classes are the orbits. So the orbits form a [[partition]] of $X$: each point lies in exactly one orbit.
:::

::: proof
The relation is reflexive, since $x = e \cdot x$. It is symmetric: if $y = g \cdot x$, then $x = g^{-1} \cdot y$. It is transitive: if $y = g \cdot x$ and $z = h \cdot y$, then $z = (hg) \cdot x$. The class of $x$ is the set of all $g \cdot x$, the orbit $G \cdot x$. The classes of an equivalence relation form a partition (@thm:equivalence-partition).
:::

::: lean prop:act-orbits-partition
:::

The proof uses each rule of a group once: the identity for reflexive, inverses for symmetric and products for transitive. The cosets of a subgroup are a special case. The subgroup $H$ acts on $G$ by $h \cdot x = xh^{-1}$ (@pit:act-right-multiplication), and the orbit of $x$ is the left coset $xH$. So @prop:act-orbits-partition proves @prop:cos-cosets-partition again.

## Stabilizers and fixed points

::: definition def:act-stabilizer (Stabilizer)
Let $G$ act on $X$ and let $x \in X$. The **stabilizer** of $x$ is the set
$$ G_x = \{ g \in G : g \cdot x = x \} $$
of the elements that fix $x$.
:::

::: lean def:act-stabilizer
:::

::: proposition prop:act-stabilizer-subgroup (Stabilizers are subgroups)
Let $G$ act on $X$. Then:

1. each stabilizer $G_x$ is a subgroup of $G$;
2. for $g \in G$, the stabilizer of $g \cdot x$ is $g G_x g^{-1}$.
:::

::: proof
1. $e \cdot x = x$, so $e \in G_x$. If $g, h \in G_x$, then $(gh) \cdot x = g \cdot (h \cdot x) = g \cdot x = x$, and $g^{-1} \cdot x = g^{-1} \cdot (g \cdot x) = x$. So $G_x$ is a subgroup by @prop:cos-subgroup-test.
2. @exr:act-stabilizer-conjugate asks you to prove this part.
:::

::: lean prop:act-stabilizer-subgroup
:::

So the points of one orbit have conjugate stabilizers. The stabilizers of the points of different orbits can be different groups, as the next examples show.

::: definition def:act-fixed-points (Fixed points and transitive actions)
Let $G$ act on $X$.

1. For $g \in G$, the **fixed-point set** of $g$ is $X^g = \{ x \in X : g \cdot x = x \}$. The set of the points fixed by every element of $G$ is $X^G$.
2. The action is **transitive** when there is only one orbit, that is, when for all $x, y \in X$ there is a $g \in G$ with $g \cdot x = y$.
:::

::: lean def:act-fixed-points
:::

A point $x$ lies in $X^G$ exactly when its orbit is $\{x\}$, or when $G_x = G$. The kernel of the action is the intersection of all the stabilizers.

::: example ex:act-orbit-examples (Orbits and stabilizers)
1. The quarter turns on the grid (@fig:act-grid-orbits): the orbits have 1 or 4 points. The stabilizer of the origin is the whole group, and the stabilizer of any other point is $\{e\}$. The fixed-point set of the half turn is the origin.
2. $S_n$ acting on $\{1, \dots, n\}$ is transitive. The stabilizer of $n$ is the set of permutations that fix $n$, a copy of $S_{n - 1}$.
3. The subgroup $\langle (1\ 2), (3\ 4\ 5) \rangle$ of $S_5$ has the two orbits $\{1, 2\}$ and $\{3, 4, 5\}$ on $\{1, \dots, 5\}$.
4. $\mathrm{GL}_n(\mathbb{R})$ acting on $\mathbb{R}^n$ has two orbits: $\{\mathbf{0}\}$, and the set of all nonzero vectors, since every nonzero vector is the first column of some invertible matrix. The stabilizer of $\mathbf{e}_1$ is the set of invertible matrices whose first column is $\mathbf{e}_1$.
5. $G$ acting on itself by left multiplication is transitive, since $(yx^{-1}) \cdot x = y$. Every stabilizer is $\{e\}$, since $gx = x$ gives $g = e$.
6. $G$ acting on the left cosets of $H$ is transitive, since $(ba^{-1}) \cdot aH = bH$. The stabilizer of the coset $H$ is $H$ itself, and the stabilizer of $aH$ is $aHa^{-1}$.
7. $G$ acting on itself by conjugation: the orbit of $x$ is the set of its conjugates, and the stabilizer of $x$ is the set of $g$ with $gx = xg$. The fixed points are the elements of the center. @sec:act-class-equation studies this action.
:::

## A program for orbits

To find the orbit of $x$ under the group generated by some permutations, we need not list the group. We start from $x$ and apply the generators until no new point appears. Each element of the group is a word in the generators and their inverses (@prop:cos-words). In a finite group the inverse of $s$ is a power $s^{m - 1}$, where $m$ is the order of $s$, so words in the generators reach every point $g \cdot x$, and the search finds the whole orbit. On the way we record, for each new point, the generator that reached it and the point it came from. This record is the Schreier vector.

::: algorithm alg:act-orbit (Orbit and Schreier vector)
Input: generators $s_1, \dots, s_k$ of a group of permutations of $X$, and a point $x$. Output: the orbit $G \cdot x$, and for each point $y \neq x$ of it a generator index $\mathrm{gen}(y)$ and a point $\mathrm{from}(y)$ with $s_{\mathrm{gen}(y)}(\mathrm{from}(y)) = y$.

1. Put $x$ in the list $O$, and mark it seen.
2. Take the points $y$ of $O$ in turn. For each generator $s_j$:
   | if $z = s_j(y)$ is not seen, mark it seen, set $\mathrm{gen}(z) = j$ and $\mathrm{from}(z) = y$, and add $z$ to the end of $O$.
3. Stop when every point of $O$ has been taken. Return $O$.
:::

```go file=examples/A3/orbit/orbit.go region=orbit
seen := make([]bool, n)
seen[x] = true
orbit = []int{x}
for next := 0; next < len(orbit); next++ {
    y := orbit[next]
    for k, s := range gens {
        z := s[y] // the generator s moves y to z
        if !seen[z] {
            seen[z] = true
            gen[z], from[z] = k, y
            orbit = append(orbit, z)
        }
    }
}
```

The program makes at most $k|X|$ steps, however large the group is. The Schreier vector gives, for each point $y$ of the orbit, an element $u_y$ of the group with $u_y \cdot x = y$: follow $\mathrm{from}$ back from $y$ to $x$ and multiply the generators on the way. The function `Transversal` of the package does this. Chapter 6 uses these elements to find generators of the stabilizer, the first step of the Schreier-Sims method for the order of a permutation group.

::: check chk:act-orbits
1. Find the orbits of $\langle (1\ 3)(2\ 4\ 5) \rangle$ on $\{1, \dots, 6\}$.
2. In $D_4$ acting on the corners of a square, find the stabilizer of corner 1 and of corner 2, and check part 2 of @prop:act-stabilizer-subgroup with $g = r$.
3. Is the action of $D_4$ on the corners transitive? Is the action of $\langle r^2 \rangle$?
:::
