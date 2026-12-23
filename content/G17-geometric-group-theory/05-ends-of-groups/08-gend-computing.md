---
title: "Computing and accessibility"
---

A computer sees only a finite piece of a Cayley graph. What can it say about the ends?

::: algorithm alg:gend-components (Counting the parts outside a ball)
Input: a finite generating set, a normal form for the elements, and $n < R$. Output: the number $c(n, R)$ of the components of $B(R) \setminus B(n)$ that contain an element of length $R$.

1. Compute the lengths in $B(R)$ by @alg:wmet-ball.
2. For each element of length $R$ that is not in a part yet, start a new part. Add neighbours of length $n + 1, \dots, R$ as long as there are new ones.
:::

Let $c(n)$ be the number of the infinite components of $X \setminus B(n)$. Then $c(n) \leq c(n, R)$ for each $R$: from an element of length at least $R$ in an infinite component a shortest path towards $1$ stays in the component until it passes the length $R$. For the same reason $c(n, R)$ does not increase with $R$. For large $R$ both numbers are equal. Each part contains one of the finitely many elements of length $n + 1$. A finite component does not reach the length $R$, and two elements in one component are joined by a path that lies in some $B(R)$. But the program does not know which $R$ is large enough. So $c(n, R) = 1$ proves that at most one component outside $B(n)$ is infinite, and a larger value proves nothing.

| $c(3, R)$ | $R = 4$ | $5$ | $6$ | $7$ | $8$ |
| --- | --- | --- | --- | --- | --- |
| $\mathbb{Z}^2$ | 16 | 1 | 1 | 1 | 1 |
| $H(\mathbb{Z})$ | 82 | 24 | 1 | 1 | 1 |
| $BS(1, 2)$ | 36 | 1 | 1 | 1 | 1 |
| $L_2$ | 22 | 20 | 13 | 3 | 1 |
| $\mathbb{Z}/2 * \mathbb{Z}/3$ | 6 | 6 | 6 | 6 | 6 |

@fig:gend-components shows $c(n)$ for small $n$.

::: figure fig:gend-components {fig=g17-gend-components width=0.8}
The number $c(n)$ of the infinite components outside the ball of radius $n$ for five groups. The scale of $c(n)$ is logarithmic. For $\mathbb{Z}^2$ and $L_2$ the number is always $1$.
:::

::: algorithm alg:gend-narrow (Narrow cuts)
Input: a Cayley graph $X$ and $n < R$ with $c(n, R) = c(n) \geq 2$. Output: a number $k_n$.

1. Divide the infinite components of $X \setminus B(n)$ into two nonempty classes. Let $P$ and $Q$ be the sets of the elements of length $R$ in the two classes. Compute by flows the largest number of paths in $B(R)$ from $P$ to $Q$ with no common edge.
2. Do this for all divisions, and let $k_n$ be the smallest number.
:::

Shrink $P$ to a source and $Q$ to a sink, and replace each edge by two opposite arcs of capacity $1$. Then the max-flow min-cut theorem (@thm:flw-max-flow-min-cut and @thm:flw-integrality) shows that the number in step 1 is the least number of edges that separate $P$ from $Q$ in $B(R)$ (see @exr:flw-menger-undirected). This theorem is in Chapter 9 of D12, *Algorithms*. Only this program uses it, so the rest of the chapter needs nothing from D12. Let $A$ be the side of $P$. Each element of length more than $R$ lies in one of the two classes, and we add those of the first class to $A$. This gives a cut of $X$ with the same boundary. So $k \leq k_n$. Conversely, let $A$ be a cut of $X$ such that each edge of $\partial A$ has an end point in $B(n)$. Then each component of $X \setminus B(n)$ lies on one side, so $A$ gives a division, and $k_n \leq |\partial A|$. So $k_n = k$ for all large $n$, but again the program does not know when. It proves $k \leq k_n$. In @ex:gend-narrow the other half came from infinite paths with no common edge.

The program finds $k_n = 3$ for $\mathbb{Z}$ with the generators $1$ and $2$. It finds $2$ for the ladder, and $1$ for $F_2$ and $\mathbb{Z}/2 * \mathbb{Z}/3$. All narrow cuts through one edge come from the proof of @lem:gend-finitely-many. The search removes the edge, takes a shortest path between its end points, and tries each edge of the path.

```go file=examples/G17/ends/ends.go region=cuts
// Cuts returns each set A of vertices with e.U in A and e.V not in A whose
// boundary has k edges and whose two sides are connected.
func (g Graph) Cuts(e Edge, k int) [][]bool {
    var found [][]bool
    removed := map[Edge]bool{e.norm(): true}
    var search func()
    search = func() {
        edges, side := g.path(e.U, e.V, removed)
        if side != nil {
            if len(removed) == k && g.connectedSides(side, e.V, removed) && !contains(found, side) {
                found = append(found, side)
            }
            return
        }
        if len(removed) == k {
            return
        }
        for _, f := range edges {
            removed[f] = true
            search()
            delete(removed, f)
        }
    }
    search()
    return found
}
```

For a finite graph the list is complete. In a ball $B(R)$ of a Cayley graph it contains each narrow cut through $e$ if $R$ is large, but it can also contain cuts of the ball that are not cuts of $X$.

## Accessible groups

If $G$ has more than one end, then it acts on a tree as in @thm:gend-structure-tree. The stabilizers of the vertices can have more than one end again, and we can cut them too. Does this come to an end? Chapter 6 asks this with splittings, and we ask it with cuts.

::: definition def:gend-accessible (Accessible group)
Let $G$ be a finitely generated group with the Cayley graph $X$ for a finite generating set. $G$ is an **accessible group** if there is a number $n$ with the following property. For any two different ends of $X$ there is a cut $A$ with $|\partial A| \leq n$ such that $A$ contains one of the two ends and $A^*$ contains the other.
:::

This does not depend on the generating set. Let $S'$ be another one, and let $C$ be the largest length of an element of $S'$ for the old generators. We replace each new edge by a path of at most $C$ old edges. If the new edge leaves $A$, then its path contains an edge of $\partial A$. Each old edge lies on at most $2C|S'|$ of these paths. So the new boundary of $A$ has at most $2C|S'|n$ edges.

A group with at most two ends is accessible. $F_2$ and $\mathbb{Z}/2 * \mathbb{Z}/3$ are accessible with $n = 1$. Thomassen and Woess proved that $G$ is accessible exactly if the cutting stops: finitely many steps lead to groups with at most one end [@thomassenwoess1993]. We state two theorems of Dunwoody without proof.

::: theorem thm:gend-dunwoody (Dunwoody, stated)
1. Each finitely presented group is accessible [@dunwoody1985].
2. There is a finitely generated group that is not accessible [@dunwoody1993].
:::

So the group in part 2 has no finite presentation. For each $n$ its Cayley graph has two ends that no cut with at most $n$ edges separates.

::: pitfall
A narrow cut separates some ends, but not all. The graph of $(\mathbb{Z} \times \mathbb{Z}/2) * \mathbb{Z}/2$ consists of ladders that are joined by single edges. It has cuts with one edge, but the two ends of one ladder need two.
:::

::: check chk:gend-computing
1. The program gives $c(5, 9) = 4$ for some group. What do you know about $c(5)$ and about the number of ends?
2. Why is $c(n, R) = 1$ for one pair $(n, R)$ no proof that $G$ has one end?
3. Which $n$ works in @def:gend-accessible for the ladder?
:::
