---
title: The blossom algorithm and its time
---

A graph with two sides has no odd cycle. In other graphs a search for an augmenting path can meet one, and D3 shows what to do then: shrink the odd cycle, which is called a [[blossom]], to one vertex. This is @alg:gmat-blossom, and @thm:gmat-blossom-correct says that it finds a largest matching. We need the algorithm again in Section 5.5, where the edges have costs. So we now look at how a program carries it out, and how many steps this takes.

Here are the words that we use. A phase starts with a tree at each free vertex. A vertex at an even distance from its root is *outer*, and one at an odd distance is *inner*. D3 calls them even and odd. An inner vertex has a parent, which is outer, and its partner in the matching is outer too. All vertices of a shrunk blossom count as outer. For an outer vertex the search looks at each edge.

## Do not build the small graph

It would be slow to build a new graph for each shrink. The program keeps the graph and has tables with one entry for each vertex:

- `mate`, the partner in the matching;
- `parent`, for each inner vertex;
- `base`, a name of the shrunk vertex that contains $v$: two vertices are in the same one if they have the same base;
- `bridge`, for each vertex that was inner and became outer in a shrink.

The base of a blossom is the vertex where the tree enters it, so the partner of the base is outside. A vertex in no blossom is its own base. When the edge $uv$ joins two outer vertices of the same tree with different bases, the program goes from $u$ and from $v$ toward the root, from base to base, until both ways meet at a base $b$. All vertices on the way before $b$ get the base $b$. This is the shrink.

The table `bridge` solves another problem. Suppose that a later search needs an augmenting path that ends at a vertex $z$ inside the blossom. How do we find the way out of the blossom? If $z$ was outer in the tree, we go to its partner and then to the parent, as before. If $z$ was inner, we must go around the cycle the other way. The way leads over the edge $uv$ that closed the cycle. So we write this edge at $z$, with the end first that is on the side of $z$.

::: example ex:wmat-bridge (A way through a blossom)
Let the graph have the vertices $r, a, b, c, d, e, f, g$ and the edges $ra$, $ab$, $bc$, $bd$, $cd$, $ce$, $ef$, $fg$. The matching is $ab$, $cd$, $ef$, and $r$ and $g$ are free. The search from $r$ makes $a$ inner and $b$ outer, and the search from $g$ makes $f$ inner and $e$ outer. Then $b$ makes $c$ inner and $d$ outer. Now the edge $bd$ joins two outer vertices of one tree. Both ways to the root meet at $b$. So $b$, $c$, $d$ form a blossom with the base $b$, and the program writes at $c$ the bridge from $d$ to $b$.

The edge $ec$ now joins outer vertices of two trees. From $e$ we go $e, f, g$. From $c$ we go back to the bridge, which is $c, d$, then over it to $b$, and then $b, a, r$. The augmenting path is
$$ g, f, e, c, d, b, a, r . $$
The new matching is $gf$, $ec$, $db$, $ar$. It is perfect.
:::

This is the shrink in the program. The function `meet` finds the base $b$.

```go file=examples/C7/matching/cardinality.go region=shrink
b := f.meet(u, v)
in := make([]bool, len(f.base)) // the bases on the cycle
for _, side := range [][2]int{{u, v}, {v, u}} {
    for x := f.base[side[0]]; x != b; x = f.base[f.parent[f.mate[x]]] {
        z := f.mate[x] // an inner vertex; it becomes outer
        f.bridge[z], f.outer[z] = side, true
        in[x], in[z] = true, true
        fresh = append(fresh, z)
    }
}
for x := range f.base {
    if in[f.base[x]] {
        f.base[x] = b
    }
}
```

And this function finds the alternating path from an outer vertex `x` to its root. With a second argument it stops at the vertex `stop`.

```go file=examples/C7/matching/cardinality.go region=path
for {
    if q := f.bridge[x]; q[0] >= 0 { // x was inner: go back to the bridge and over it
        back := f.path(q[0], x)
        slices.Reverse(back)
        p, x = append(p, back...), q[1]
        continue
    }
    p = append(p, x)
    z := f.mate[x]
    if z < 0 {
        return p // x is the root
    }
    p = append(p, z)
    if z == stop {
        return p
    }
    x = f.parent[z]
}
```

## The count

Does this function always give a path? The part before the bridge and the part after it must not meet. This is the first half of the next proof. A step is a look at an edge or an access to an entry of a table.

::: proposition prop:wmat-cardinality-time (Time for a largest matching) {lean="none: the statement counts the steps of an algorithm"}
Let $G$ be a graph with $n$ vertices and $m$ edges, without loops. The blossom algorithm with the four tables finds a largest matching after at most $n/2 + 1$ phases. Each phase takes $O(n^2 + m)$ steps. So a graph without parallel edges needs $O(n^3)$ steps.
:::

::: proof
The program makes the same choices as @alg:gmat-blossom, and it writes them into tables. So by @thm:gmat-blossom-correct the last matching is a largest one, if the paths of the program are correct.

*The paths.* We show this claim by induction over the events of a phase. For each outer vertex $x$, the function gives an alternating path $P(x)$ from $x$ to the root of its tree. If $x$ is not the root, then $P(x)$ starts with the edge of the matching at $x$. It runs inside the blossom of $x$ to the base, and then it visits only shrunk vertices on the tree path from there to the root.

At the start $P(x) = x$ for each root. When $u$ makes $v$ inner and the partner $w$ of $v$ outer, then $P(w)$ is $w, v$ and then $P(u)$. The vertices $v$ and $w$ were not in the forest, so this is a path.

Now let the edge $uv$ close a cycle, and let both ways to the root meet at the base $b$. The paths of the old outer vertices do not change, and they have the claimed form for the new blossom too. Let $z$ be a new outer vertex, on the side of $u$. It was inner, and it is on the tree path from the blossom of $u$ to $b$. So $P(u)$ visits $z$, and it comes to $z$ from the partner of $z$. The function gives $P(z)$ in two parts. The first part is $P(u)$ from $u$ to $z$, in the reverse direction. It starts at $z$ with an edge of the matching, and it stays in shrunk vertices on the side of $u$ before $b$. The second part is $P(v)$. It stays in shrunk vertices on the side of $v$, in the one with the base $b$, and in those after it. So the two parts have no common vertex. The first part ends at $u$ with the edge of the matching at $u$. The edge $uv$ is not in the matching. If $v$ is not the root, then $P(v)$ starts with an edge of the matching. So $P(z)$ is alternating.

When an edge $uv$ joins two trees, the reverse of $P(u)$, the edge $uv$ and $P(v)$ form an augmenting path, because the trees have no common vertex.

*The phases.* Each phase except the last one adds an edge to the matching. So there are at most $n/2 + 1$ phases.

*One phase.* The search looks at each edge at most twice, once from each end. To add two vertices to the forest takes a constant number of steps, and it happens at most $n/2$ times. One shrink walks along two ways of at most $n$ vertices and then goes once through the table `base`. This is $O(n)$. Each shrink makes at least one inner vertex outer, because $u$ and $v$ have different bases. Inner vertices have different partners, so a phase makes at most $n/2$ vertices inner. So there are at most $n/2$ shrinks, with $O(n^2)$ steps together. The function `path` calls itself at most once for each vertex of the path, and it copies at most $n$ entries in each call. So a path takes $O(n^2)$ steps, and a phase finds two of them at most. Together this is $O(n^2 + m)$. Without parallel edges we have $m \le n(n-1)/2$.
:::

Parallel edges do not help a matching. You can remove them first with a table of $n^2$ entries.

D3 has a short form of this count for its own program. The proof here adds the paths through nested blossoms. The bound $O(n^3)$ is for the worst case. In the example above the program looks at only a few edges before it finds the path.

What happens if the last phase finds no path, but free vertices are left? Then the inner vertices of the last forest form a set $A$ such that $G - A$ has more than $\lvert A \rvert$ components with an odd number of vertices. Each of these components needs a partner in $A$ in a perfect matching. We shall meet this set again in Section 5.6.

::: pitfall pit:wmat-bridge (The parent is not enough)
A program that goes from $c$ to its partner $d$ and then to the parent of $d$ fails in the example: $d$ was never inner, and it has no parent. A vertex that was inner has its own parent, but the way over this parent does not start with an edge of the matching.
:::

::: check chk:wmat-time
1. In the example, let the edge $de$ take the place of $ce$. Which augmenting path does the program find now? Does it need the bridge?
2. Why do the two ends of the edge that closes a cycle have different bases?
3. A phase makes 7 vertices inner. How many vertices are outer when no blossom has been shrunk and there are 3 trees?
4. The program could stop a phase at the first augmenting path or go on and look for more paths. Which of the two does the proof count?
:::
