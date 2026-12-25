---
title: A planarity test
---

A **planarity test** is an algorithm that decides whether a graph is planar. A good test also gives a proof of its answer: a drawing when the graph is planar, and a Kuratowski subgraph when it is not. This section gives the test of G. Demoucron, Y. Malgrange and R. Pertuiset [@demoucron1964]. It draws the graph one path at a time and never takes back a step.

## Fragments

::: definition def:kur-fragment (Fragment)
Let $H$ be a subgraph of $G$. A **fragment** of $G$ with respect to $H$ is of one of two kinds. It is either an edge of $G$ that is not in $H$ but has both ends in $H$, or a component $D$ of $G - V(H)$ together with the edges from $D$ to $H$ and their ends. The vertices of a fragment that lie in $H$ are its **attachments**. If $H$ is drawn, a face of $H$ is [admissible]{.idx} for a fragment when all attachments of the fragment lie on the boundary of the face.
:::

::: lean def:kur-fragment
:::

Each edge of $G$ outside $H$ lies in exactly one fragment. In a drawing of $G$ that extends the drawing of $H$, a fragment $B$ meets $H$ only at its attachments, so $B$ lies in one face of $H$, and this face is admissible for $B$. Two fragments in the same face must not get in each other's way. Let $C$ be a cycle. Two fragments with respect to $C$ [overlap]{.idx} if they have three common attachments, or if they have alternating attachments. The second case means attachments $a_1, b_1$ of the first and $a_2, b_2$ of the second, four different vertices, in the order $a_1, a_2, b_1, b_2$ around $C$.

::: proposition prop:kur-fragments-conflict (Overlapping fragments) {lean="none: needs plane drawings and the Jordan curve theorem"}
Let $C$ be a cycle in a plane graph. Two fragments with respect to $C$ that both lie inside $C$ do not overlap.
:::

::: proof
Suppose first that the attachments alternate as $a_1, a_2, b_1, b_2$. The fragment $B_1$ has a path $P_1$ from $a_1$ to $b_1$. By fact 2 of @thm:kur-plane-facts, $P_1$ divides the inside of $C$ in the drawing of $C \cup P_1$ into two faces, one with $a_2$ and one with $b_2$ on its boundary. A path in $B_2$ from $a_2$ to $b_2$ avoids $P_1$, so it stays in one of these faces and cannot reach both ends, a contradiction.

Suppose next that $B_1$ and $B_2$ have three common attachments $a, b, c$. Neither is an edge, so @lem:kur-tripod gives a vertex $z_i$ of $B_i$ not on $C$ with three paths in $B_i$ to $a$, $b$ and $c$ that meet only at $z_i$. Keep only $C$, $B_1$ and $B_2$ of the drawing, and put a new vertex $z$ outside $C$, joined to $a$, $b$ and $c$. The result is a plane graph with a subdivision of $K_{3,3}$, with the parts $\{a, b, c\}$ and $\{z_1, z_2, z\}$. This contradicts @cor:col-k5-k33.
:::

So in a drawing of $G$ the fragments with respect to a cycle $C$ go to two sides, and overlapping fragments go to different sides. @fig:kur-fragments shows the two cases. In (b) three fragments overlap in pairs, and two sides are not enough.

::: figure fig:kur-fragments {fig=d3-kur-fragments width=0.8}
Fragments with respect to a hexagon $C$. (a) The chords $B_1$ and $B_2$ overlap, and the fragment $B_3$, with one inner vertex, overlaps neither. A drawing puts $B_2$ outside $C$ and $B_1$, $B_3$ inside. (b) The three long diagonals overlap in pairs, so no drawing exists. This graph is $K_{3,3}$.
:::

## The algorithm

We first test 2-connected graphs. A 2-connected graph that is not a cycle has a cycle and some fragments, and each fragment has at least two attachments.

::: algorithm alg:kur-dmp (The test of Demoucron, Malgrange and Pertuiset)
Input: a 2-connected graph $G$ with $n \ge 3$ vertices.

1. if $G$ has more than $3n - 6$ edges, output "not planar"
2. let $H$ be a cycle of $G$, drawn with two faces
3. while $H \ne G$:
4. find the fragments of $G$ with respect to $H$, and the admissible faces of each
5. if some fragment has no admissible face, output "not planar"
6. if some fragment has only one admissible face, choose it and that face; otherwise choose any fragment $B$ and any admissible face $F$
7. choose a path $P$ in $B$ between two attachments, draw $P$ in $F$, and put $H := H \cup P$
8. output the drawing of $H$
:::

The path $P$ in step 7 divides $F$ into two faces, whose boundaries we know by fact 2 of @thm:kur-plane-facts. So the program never draws: it keeps a list of faces, each a cycle of vertices, and replaces $F$ by two shorter lists. @fig:kur-dmp runs the algorithm on the cube.

::: figure fig:kur-dmp {fig=d3-kur-dmp width=1.0}
@alg:kur-dmp on the cube. The graph $H$ is in bold, and the rest of the cube is dashed. (a) $H$ is a 4-cycle. The one fragment has the inside and the outside as admissible faces, and the algorithm chooses the inside. (b) After one path, the fragment that is left has one admissible face, shaded. (c) The final drawing.
:::

The heart of the program is the loop of steps 3 to 7. Here `faces` holds the faces of $H$ as lists of vertices, and the function `split` cuts a face along a path:

```go file=examples/D3/planarity/planarity.go region=dmp
for len(edgeH) < m {
    frags := fragments(adj, inH, edgeH)
    best, bestFaces := -1, []int(nil)
    for i, fr := range frags {
        var ok []int // the admissible faces of fr
        for j, f := range faces {
            if containsAll(f, fr.att) {
                ok = append(ok, j)
            }
        }
        if len(ok) == 0 {
            return nil, false // a fragment with no admissible face: G is not planar
        }
        if best == -1 || len(ok) == 1 && len(bestFaces) > 1 {
            best, bestFaces = i, ok
        }
    }
    fr, j := frags[best], bestFaces[0]
    p := fragmentPath(adj, inH, fr)
    f1, f2 := split(faces[j], p) // the path cuts face j into two faces
    faces[j] = f1
    faces = append(faces, f2)
    addPath(p)
}
```

::: theorem thm:kur-dmp (Correctness of the test) {lean="none: a statement about a planarity test algorithm"}
@alg:kur-dmp stops after fewer than $m$ rounds of the loop. It outputs a drawing of $G$ if $G$ is planar, and "not planar" otherwise.
:::

::: proof
Each round adds at least one edge to $H$, so the loop ends. A drawing that the algorithm outputs is a drawing of $G$, since $H = G$ at the end. Step 1 is correct by @prop:planar-edge-bound. It remains to show that a planar $G$ never reaches the output "not planar" in step 5.

Call the drawing of $H$ good if some drawing of $G$ has the same faces on $H$. The first cycle is good, since every cycle in a drawing has the inside and the outside. Suppose that $H$ is good, with a drawing $\tilde G$ of $G$. Each fragment then lies in an admissible face in $\tilde G$, so step 5 does not stop. If $B$ has one admissible face $F$, then $B$ lies in $F$ in $\tilde G$, and $H \cup P$ is again good. If every fragment has at least two admissible faces, a fragment $B$ may lie in a face $F' \ne F$ in $\tilde G$. Then one can exchange the fragments of $\tilde G$ in $F$ and $F'$ that have both as admissible faces. This moves $B$ into $F$ and gives a drawing of $G$, and so $H \cup P$ is good. The details of this exchange are in [@bondymurty1976, Section 9.8].
:::

A direct program finds the fragments again in each round. With $m \le 3n - 6$ there are $O(n)$ rounds, and each round takes $O(n^2)$ steps to compare the attachments with the faces, so the test runs in $O(n^3)$ steps. Better bookkeeping gives $O(n^2)$. J. Hopcroft and R. Tarjan found a test that runs in $O(n)$ steps [@hopcroft1974].

A graph is planar if and only if each of its blocks is planar. Indeed, two drawings that share one vertex $x$ can be glued, as in the proof of @lem:kur-three-connected-reduction. So the function `Embed` splits the graph into blocks, runs the test on each block, and joins the drawings at the cut vertices.

## A certificate for the answer "not planar"

A drawing given by its faces is easy to check: trace the faces and test Euler's formula, as in @def:kur-rotation-system. The answer "not planar" also needs a proof, and Kuratowski's theorem says that one always exists.

::: corollary cor:kur-certificate (Kuratowski subgraphs can be found) {lean="none: rests on Kuratowski's theorem"}
Let $G$ be a graph that is not planar. Remove the edges of $G$ one at a time, and put each edge back at once if the rest is planar. The edges that remain form a Kuratowski subgraph of $G$.
:::

::: proof
Let $K$ be the subgraph that remains. It is not planar, since each step keeps a nonplanar graph. For each edge $e$ of $K$, the graph at the time of the test of $e$ became planar without $e$, and $K - e$ is a subgraph of that graph. So $K - e$ is planar for each edge $e$ of $K$. By @thm:kur-kuratowski, $K$ has a Kuratowski subgraph $K'$. If $K'$ missed an edge $e$ of $K$, then $K'$ would be a subgraph of the planar graph $K - e$. So $K'$ has all edges of $K$.
:::

::: algorithm alg:kur-certificate (A Kuratowski subgraph)
Input: a graph $G$ that is not planar.

1. for each edge $e$ of $G$: if $G - e$ is not planar, put $G := G - e$
2. output the edges of $G$
:::

This takes $m$ runs of the test, and the loop is three lines in `examples/D3/planarity`:

```go file=examples/D3/planarity/planarity.go region=certificate
for _, e := range g.Edges() {
    k := [2]int{min(e[0], e[1]), max(e[0], e[1])}
    delete(keep, k)
    if planar() {
        keep[k] = true // e is needed: without it the rest is planar
    }
}
```

The tests run the program on all graphs with at most 6 vertices. Up to isomorphism there are 156 graphs with 6 vertices, and 142 of them are planar. Each answer comes with its certificate, and the tests check it: the faces of each drawing satisfy Euler's formula, and each Kuratowski subgraph is a subdivision of $K_5$ or $K_{3,3}$. For the Petersen graph the program finds a subdivision of $K_{3,3}$, as in @fig:kur-subdivision.

::: check chk:kur-planarity-test
1. Which fragments does $K_4$ have with respect to a 4-cycle, and how many admissible faces does each have?
2. Why does each fragment of a 2-connected graph have at least two attachments?
3. How many runs of the test does @alg:kur-certificate need for $K_{3,3}$ with one more edge?
:::
