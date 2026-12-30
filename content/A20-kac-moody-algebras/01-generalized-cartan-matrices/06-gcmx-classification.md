---
title: The lists
---

The tools of @sec:gcmx-forms find every matrix of finite or affine type. The answer is two lists of diagrams. The finite list is the list of A9. The affine list has seven infinite families and seven single diagrams, and each affine diagram is a finite diagram with one more vertex.

## The two lists

We name the diagrams as [@kac1990, Chapter 4] does. In all the diagrams below, the hollow vertex has the number $0$, and the other vertices have the numbers $1, \dots, \ell$, so an affine diagram $X_\ell^{(k)}$ has $\ell + 1$ vertices. An edge with one line is a single edge, and an edge with two or three lines is a double or triple edge. The arrow of a double or triple edge points to the shorter root, as in @sec:gcmx-matrices.

The *finite list* is the list of the Dynkin diagrams of @thm:dynk-diagrams: $A_n$ for $n \ge 1$, $B_n$ for $n \ge 2$, $C_n$ for $n \ge 3$, $D_n$ for $n \ge 4$, and $E_6$, $E_7$, $E_8$, $F_4$, $G_2$. Since our matrix is $A = C^T$, its diagram has the same arrows as in A9 (@sec:gcmx-matrices).

The *untwisted list* is in @fig:gcmx-untwisted. In words:

- $A_1^{(1)}$ is $P_2$ of @eq:gcmx-four, and $A_\ell^{(1)}$ for $\ell \ge 2$ is a cycle of $\ell + 1$ vertices with single edges;
- $B_\ell^{(1)}$ for $\ell \ge 3$ is $B_\ell$ with vertex $0$ joined to vertex $2$ by a single edge;
- $C_\ell^{(1)}$ for $\ell \ge 2$ is the path $0, 1, \dots, \ell$ with double edges at both ends, both arrows pointing inward;
- $D_\ell^{(1)}$ for $\ell \ge 4$ is $D_\ell$ with vertex $0$ joined to vertex $2$;
- $E_6^{(1)}$, $E_7^{(1)}$ and $E_8^{(1)}$ are trees with single edges and one vertex of degree $3$, with arms of $3, 3, 3$, of $2, 4, 4$ and of $2, 3, 6$ vertices, each arm with the centre counted;
- $F_4^{(1)}$ is the path $0 - 1 - 2 \Rightarrow 3 - 4$, and $G_2^{(1)}$ is the path $0 - 2 \Rrightarrow 1$.

::: figure fig:gcmx-untwisted {fig=a20-gcmx-untwisted width=0.98}
The untwisted affine diagrams. The hollow vertex is $\alpha_0$, and the number next to each vertex is its mark $a_i$. The families are drawn for one value of $\ell$, and a dashed edge stands for a path of single edges of any length, also of length $0$. The smallest members of a family do not always fit its drawing, and the list in the text gives them.
:::

The *twisted list* is in @fig:gcmx-twisted:

- $A_2^{(2)}$ is $P_3$ of @eq:gcmx-four with the arrow at vertex $0$, that is, $a_{01} = -4$;
- $A_{2\ell}^{(2)}$ for $\ell \ge 2$ is the path $0, 1, \dots, \ell$ with double edges at both ends, both arrows pointing toward $0$;
- $A_{2\ell-1}^{(2)}$ for $\ell \ge 3$ is $B_\ell^{(1)}$ with the arrow turned round, so that it points toward the fork;
- $D_{\ell+1}^{(2)}$ for $\ell \ge 2$ is the path $0, 1, \dots, \ell$ with double edges at both ends, both arrows pointing outward;
- $E_6^{(2)}$ is the path $0 - 1 - 2 \Leftarrow 3 - 4$, and $D_4^{(3)}$ is the path $0 - 1 \Lleftarrow 2$.

::: figure fig:gcmx-twisted {fig=a20-gcmx-twisted width=0.98}
The twisted affine diagrams, with the marks $a_i$ and the hollow vertex $\alpha_0$ as in @fig:gcmx-untwisted. The dashed edges have the same meaning, and again the list in the text gives the smallest members.
:::

An **affine Dynkin diagram** is a diagram of the affine lists. The bounds on $n$ and $\ell$ keep each diagram once. For example, $B_2$ and $C_2$ are the same diagram, so the list has $B_2$ and starts $C_n$ at $n = 3$. The *affine lists* are the untwisted list and the twisted list together. We count $A_1^{(1)}$ and $A_2^{(2)}$ as members of the families $A_\ell^{(1)}$ and $A_{2\ell}^{(2)}$, although their diagrams look different.

::: theorem thm:gcmx-classification (The lists) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Let $A$ be an indecomposable generalized Cartan matrix.

1. $A$ is of finite type exactly when its diagram is in the finite list.
2. $A$ is of affine type exactly when its diagram is in the affine lists.
3. In all other cases, $A$ is of indefinite type.
:::

The proof has four steps. The first two show that the lists contain matrices of the right types. The third is a lemma that does the search. The fourth puts them together.

## The diagrams of the lists have the right types

*Step 1: the affine lists.* Let $A$ be in the affine lists, and let $\delta$ be the vector of the marks in the figures. Then $\delta > 0$. The equation $A\delta = 0$ says $2\delta_i = \sum_{j \ne i} |a_{ij}| \delta_j$ for each $i$. In the diagram, $|a_{ij}|$ is the number of lines if the arrow of the edge points to $i$, and $1$ otherwise. So $A\delta = 0$ is the *harmonic rule*:

$$ 2 \delta_i = \sum_{j \text{ joined to } i} m_{ij} \delta_j , \qquad m_{ij} = \begin{cases} \text{the number of lines,} & \text{if the arrow points to } i, \\ 1, & \text{otherwise.} \end{cases} $$ {#eq:gcmx-harmonic}

You check it at each vertex of the figures. For example, at vertex $3$ of $F_4^{(1)}$ the rule reads $2 \cdot 4 = 2 \cdot 3 + 2$, and at vertex $2$ it reads $2 \cdot 3 = 2 + 4$. In a family, the marks are constant along a dashed path, so at an inner vertex of that path the rule reads $2c = c + c$. The vertices near the ends look as in the drawn sample. For the smallest $\ell$ of a family, the ends meet, and you check the rule directly. For example, $C_2^{(1)}$ is $0 \Rightarrow 1 \Leftarrow 2$ with the marks $1, 2, 1$, and at vertex $1$ the rule reads $2 \cdot 2 = 2 \cdot 1 + 2 \cdot 1$. So $A\delta = 0$. The diagram is connected, so $A$ is indecomposable, and it is of affine type by part 2 of @cor:gcmx-vector-test. `TestMarks` repeats this check for all diagrams of the lists with at most $9$ vertices.

*Step 2: the finite list.* Remove vertex $0$ from an affine diagram. From $X_\ell^{(1)}$ this leaves $X_\ell$ in each case of @fig:gcmx-untwisted: $A_1^{(1)}$ gives $A_1$, the cycle $A_\ell^{(1)}$ gives the path $A_\ell$, and $C_2^{(1)}$ gives $C_2 = B_2$. So each diagram of the finite list is a connected proper subdiagram of an affine diagram, and it is of finite type by @prop:gcmx-affine-submatrix.

## The search

::: lemma lem:gcmx-exclusion (Exclusion) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Let $A$ be indecomposable, and suppose that $A$ contains no matrix of the affine lists. Then the diagram of $A$ is in the finite list.
:::

::: proof
Recall from @sec:gcmx-forms that $A$ contains $B'$ if some vertices of $A$ carry $B'$ with entries of the same or a larger absolute value. So "no matrix of the affine lists inside" rules out each configuration below, and we name the affine diagram that rules it out. Let $n$ be the size of $A$. For $n = 1$, $A = (2)$ is $A_1$. Let $n \ge 2$; the diagram is connected.

(a) *Edges.* Let $a_{ij} \ne 0$ with $|a_{ij}| \ge |a_{ji}|$. If $|a_{ji}| \ge 2$, the pair contains $A_1^{(1)} = P_2$. If $|a_{ji}| = 1$ and $|a_{ij}| \ge 4$, it contains $A_2^{(2)}$. So each edge has one, two or three lines.

(b) *Cycles.* A cycle of $k \ge 3$ vertices contains $A_{k-1}^{(1)}$. So the diagram is a tree.

(c) *Branch points.* A vertex with four neighbours contains $D_4^{(1)}$. Let two vertices $u \ne v$ have three neighbours each. Take the path from $u$ to $v$ in the tree, with the two neighbours of $u$ and the two neighbours of $v$ off the path. These vertices contain $D_m^{(1)}$, where $m + 1$ is their number. So at most one vertex has degree $3$, and none has more.

(d) *A triple edge.* Let $i, j$ carry a triple edge with the arrow at $i$, and let $n \ge 3$. Some third vertex $k$ is joined to $i$ or to $j$. If $k$ is joined to $j$, then $k - j \Rrightarrow i$ contains $G_2^{(1)}$. If $k$ is joined to $i$, then the arrow points to the middle vertex, and the three vertices contain $D_4^{(3)}$. So a triple edge occurs only for $n = 2$, and then $A$ is $G_2$.

(e) *Double edges.* From now on, no edge is triple. Let there be two double edges. Choose two of them with no double edge on the path between them. This path $p_0, p_1, \dots, p_m$, with $m \ge 2$, has double edges $p_0 p_1$ and $p_{m-1} p_m$ and single edges between. If both arrows point inward, it contains $C_m^{(1)}$; if both point outward, $D_{m+1}^{(2)}$; if they point the same way, $A_{2m}^{(2)}$. So there is at most one double edge.

Let there be a double edge and a vertex $b$ of degree $3$. Take the path $b = p_0, \dots, p_m$ to the far end $p_m$ of the double edge, with $m \ge 1$, and add the two neighbours of $b$ off the path. If the arrow points to $p_m$, away from the fork, these vertices contain $B_{m+2}^{(1)}$. If it points to $p_{m-1}$, they contain $A_{2m+3}^{(2)}$. So a diagram with a double edge is a path.

(f) *The path with one double edge.* Let the double edge have $s$ vertices on one side, itself included, and $t$ on the other, with $s \ge t$. If $s \ge 3$ and $t \ge 2$, five vertices around the double edge form the path $q_1 - q_2 - q_3 = q_4 - q_5$, with $q_1, q_2, q_3$ on the side of $s$. If the arrow points to $q_4$, they carry $F_4^{(1)}$. If it points to $q_3$, they carry $E_6^{(2)}$. What is left: $t = 1$, which gives $B_n$ if the arrow points to the end vertex and $C_n$ if not; or $s = t = 2$, which is $F_4$ with one of its two numberings.

(g) *Single edges.* A path is $A_n$. Otherwise there is one vertex of degree $3$, and the tree is $T_{p,q,r}$, with arms of $p \le q \le r$ vertices, each counted with the centre. If $p \ge 3$, it contains $T_{3,3,3} = E_6^{(1)}$. Let $p = 2$. If $q \ge 4$, it contains $T_{2,4,4} = E_7^{(1)}$. If $q = 2$, it is $D_{r+2}$. If $q = 3$ and $r \ge 6$, it contains $T_{2,3,6} = E_8^{(1)}$. What is left is $T_{2,3,3} = E_6$, $T_{2,3,4} = E_7$ and $T_{2,3,5} = E_8$.

In each case that is left, the diagram is in the finite list.
:::

@fig:gcmx-exclusion shows the order of the steps. The lemma never uses the type of $A$. It is a statement about diagrams.

::: figure fig:gcmx-exclusion {fig=a20-gcmx-exclusion width=0.95}
The search of @lem:gcmx-exclusion. Steps (a), (b) and (c) make the diagram a tree with at most one branch point. Then the largest edge decides the branch. The grey lines name the affine diagrams that each step uses.
:::

::: proof
We now prove @thm:gcmx-classification. *Step 4.* Let $A$ be of finite type. If $A$ contained a matrix of the affine lists, part 1 of @cor:gcmx-contains would make $A$ affine or indefinite. So $A$ contains none, and @lem:gcmx-exclusion puts its diagram in the finite list. Conversely, Step 2 shows that each diagram of the finite list is of finite type. This proves part 1.

Let $A$ be of affine type. If $A$ contained no matrix of the affine lists, its diagram would be in the finite list by @lem:gcmx-exclusion, and $A$ would be of finite type by Step 2. This is not possible, since the three types exclude each other (@thm:gcmx-trichotomy). So $A$ contains some $B'$ of the affine lists, and part 1 of @cor:gcmx-contains says that $A$ is $B'$ after a relabelling. Conversely, Step 1 shows that each diagram of the affine lists is of affine type. This proves part 2. Part 3 follows from @thm:gcmx-trichotomy.
:::

Part 1 gives the list of @thm:dynk-diagrams a second time, now from the matrix only. A9 starts from a root system and uses its inner product. The proof here uses Perron roots and positive vectors, and no form.

The test `TestClassification` checks the theorem by an exhaustive search. A connected matrix of finite or affine type keeps a connected submatrix of finite type when a leaf of a spanning tree goes. So the program builds all candidates one vertex at a time, from the matrices of finite type, with all products $a_{ij} a_{ji} \le 4$. It finds the lists exactly, for the finite type up to size $8$ and for the affine type up to size $9$. The program builds $X^{(1)}$ from the highest root of $X$, by @prop:gcmx-highest-root.

## Transposes

By part 2 of @thm:gcmx-trichotomy, $A^T$ has the same type as $A$. By @sec:gcmx-matrices, $A^T$ has the diagram of $A$ with each arrow turned round. So this operation sends the finite list to itself, and it sends the affine lists, taken together, to themselves. In the finite list, it exchanges $B_n$ and $C_n$. It fixes $F_4$ and $G_2$ after a renumbering: $F_4$ read from vertex $4$ to vertex $1$, and $G_2$ with its two vertices exchanged. In the affine lists, it fixes the symmetric matrices $A_\ell^{(1)}$, $D_\ell^{(1)}$, $E_6^{(1)}$, $E_7^{(1)}$, $E_8^{(1)}$, and

$$ \bigl(B_\ell^{(1)}\bigr)^T \cong A_{2\ell-1}^{(2)}, \quad \bigl(C_\ell^{(1)}\bigr)^T \cong D_{\ell+1}^{(2)}, \quad \bigl(F_4^{(1)}\bigr)^T \cong E_6^{(2)}, \quad \bigl(G_2^{(1)}\bigr)^T \cong D_4^{(3)} , $$ {#eq:gcmx-transposes}

where $\cong$ means equal after a relabelling. The diagram $A_{2\ell}^{(2)}$ goes to itself, read from $\ell$ to $0$. So each twisted diagram except $A_{2\ell}^{(2)}$ is the transpose of an untwisted one. The name $X_N^{(r)}$ of a twisted diagram records an automorphism of order $r$ of the simple Lie algebra of type $X_N$, which builds the Lie algebra of the diagram [@kac1990, Chapter 8]. The chapter on affine algebras and loop algebras does this for $A_2^{(2)}$. `TestTransposes` checks @eq:gcmx-transposes for $\ell \le 8$.

::: check chk:gcmx-classification

1. Check the harmonic rule @eq:gcmx-harmonic at each vertex of $E_6^{(2)}$ and of $D_4^{(3)}$ in @fig:gcmx-twisted.
2. The tree $T_{2,3,7}$ has single edges. Which affine diagram does it contain, and what is its type?
3. The path $1 \Rightarrow 2 - 3 \Leftarrow 4$ has two double edges, both arrows pointing inward. Which step of @lem:gcmx-exclusion rules it out, and with which affine diagram?
:::
