---
title: Cells give chains
---

The singular chains of Chapter 6 are defined for each space, and this is their strength. It is also why they are useless for computation. The group $C_2(S^2)$ is free on all continuous maps $\Delta^2 \to S^2$, a set with more elements than $\mathbb{R}$. Homotopy invariance, excision and the long exact sequences of Chapter 7 compute $H_n(S^n)$ without ever writing down a singular cycle. They do not yet give a finite list of numbers from which the homology of a given space can be read.

Simplicial homology does give such a list. The icosahedron in @fig:cell-opening is a simplicial complex whose space is homeomorphic to $S^2$, by radial projection from its centre. Its chain groups are $\mathbb{Z}^{12}$, $\mathbb{Z}^{30}$ and $\mathbb{Z}^{20}$, and its boundary matrices have the sizes $12 \times 30$ and $30 \times 20$. By @thm:shom-snf-homology and @thm:shom-simplicial-singular, the Smith normal forms of these two matrices give $H_0 \cong \mathbb{Z}$, $H_1 = 0$ and $H_2 \cong \mathbb{Z}$. The program of Chapter 6 does this in a moment, but by hand it is a long computation.

The second picture in @fig:cell-opening has one $0$-cell $v$ and one $2$-cell. Suppose that the chains of a CW complex were free on its cells, with a boundary that we can compute. Here the groups would be $\mathbb{Z}$ in degrees $0$ and $2$ and $0$ in degree $1$. Every boundary map would start or end at the group $0$, so it would be $0$, and the homology would be $\mathbb{Z}$, $0$, $\mathbb{Z}$ with no work at all. This chapter shows that this is right. The cellular chain group in degree $k$ is free on the $k$-cells, and the homology of the cellular chain complex is the singular homology of the space.

The boundary of a cell needs care. Take the projective plane, with one cell in each dimension $0$, $1$ and $2$ (@prop:cw-projective). Its $1$-skeleton is a circle $a$ through the point $v$, and the boundary of the $2$-cell runs twice round $a$ in the same direction, as the word $a a$ says. The cellular boundary of the $2$-cell is $2 a$, and the boundary of $a$ is $v - v = 0$. So the complex is
$$ 0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \xrightarrow{0} \mathbb{Z} \to 0 , $$
and its homology is $\mathbb{Z}$ in degree $0$, $\mathbb{Z}/2$ in degree $1$ and $0$ in degree $2$. These are the groups of @prop:shom-rp2, found there from two triangles.

The torus has one vertex $v$, two edges $a$ and $b$ and one $2$-cell, attached along the word $a b a^{-1} b^{-1}$. The boundary of the $2$-cell runs over $a$ once forward and once backward, so the coefficient of $a$ is $1 - 1 = 0$, and the same holds for $b$. All boundaries are $0$, and the homology is $\mathbb{Z}$, $\mathbb{Z}^2$, $\mathbb{Z}$, as for the $7$-vertex torus of Chapter 6 with its $7$, $21$ and $14$ simplices. The Klein bottle has the word $a b a b^{-1}$. The letter $a$ occurs twice forward and $b$ once each way, so the boundary of the $2$-cell is $2 a$, and $H_1 \cong \mathbb{Z} \oplus \mathbb{Z}/2$.

In these examples the coefficient of an edge in the boundary of a $2$-cell counts how often the attaching loop runs over the edge, with signs for the directions. For a cell of higher dimension, attached along a map $S^{k-1} \to X^{k-1}$, the same count is the degree of a map of spheres. The degree is the subject of @sec:cell-degree, and the cellular boundary formula @thm:cell-boundary-formula makes the count precise.

The alternating count of cells is the other half of the story. For the icosahedron it is $12 - 30 + 20 = 2$, and for the sphere with two cells it is $1 - 0 + 1 = 2$. For the projective plane it is $1 - 1 + 1 = 1$, and for the torus and the Klein bottle it is $1 - 2 + 1 = 0$. In each case it is the alternating sum of the ranks of the homology groups. @thm:cell-euler-invariance proves this for each finite CW complex. Then the count depends only on the space, and even only on its homotopy type.

The cells are not unique, and the cellular complex is not an invariant. The sphere $S^2$ has the cell structure with two cells, the icosahedron, and the structure of @fig:cw-sphere-cells with two cells in each dimension. Their cellular complexes differ, and only their homology is the same.

::: check chk:cell-examples
1. Count the vertices, edges and faces of the cube, and check that the alternating sum is $2$.
2. The surface $N_3$ has one vertex, three edges $a_1$, $a_2$, $a_3$ and one $2$-cell with the word $a_1 a_1 a_2 a_2 a_3 a_3$. Find the cellular boundary of the $2$-cell and the group $H_1(N_3)$.
3. The wedge $S^1 \vee S^1 \vee S^2$ has one $0$-cell, two $1$-cells and one $2$-cell, attached to the point. Show that its cellular complex is the same as that of the torus. Are the two spaces homotopy equivalent?
:::
