---
title: The Mayer-Vietoris sequence
---

Section 7.1 split a cycle of $S^2$ into two pieces, one in each cap. The Mayer-Vietoris sequence turns this idea into an exact sequence for each space that is the union of two open sets. It is the homology analogue of the van Kampen theorem of Chapter 3, and it is the usual way to compute homology by hand.

## The sequence

::: theorem thm:exc-mayer-vietoris (The Mayer-Vietoris sequence) {lean="none: the proof needs barycentric subdivision, which Mathlib does not have"}
1. Let $A, B \subseteq X$ be subspaces whose interiors cover $X$. Let $i \colon A \cap B \to A$, $j \colon A \cap B \to B$, $k \colon A \to X$ and $l \colon B \to X$ be the inclusions. There are homomorphisms $\partial \colon H_n(X) \to H_{n-1}(A \cap B)$ such that the sequence
$$ \cdots \to H_n(A \cap B) \xrightarrow{\Phi} H_n(A) \oplus H_n(B) \xrightarrow{\Psi} H_n(X) \xrightarrow{\partial} H_{n-1}(A \cap B) \to \cdots \to H_0(X) \to 0 $$
is exact, with $\Phi(x) = (i_* x, -j_* x)$ and $\Psi(y, z) = k_* y + l_* z$. If $A \cap B$ is nonempty, the same holds for reduced homology.
2. Let $A, B \subseteq X$ with $X = A \cup B$. Suppose that $A$ and $B$ are deformation retracts of open sets $U$ and $V$, and that $A \cap B$ is a deformation retract of $U \cap V$. Then the sequence of part 1 is exact for $A$ and $B$.
:::

::: proof
1. Let $\mathcal{U} = \{ A, B \}$. A chain of $C^{\mathcal{U}}_n(X)$ is a sum $a + b$ of a chain $a$ of $A$ and a chain $b$ of $B$. So the sequence
$$ 0 \to C_\bullet(A \cap B) \xrightarrow{x \mapsto (x, -x)} C_\bullet(A) \oplus C_\bullet(B) \xrightarrow{(a, b) \mapsto a + b} C^{\mathcal{U}}_\bullet(X) \to 0 $$
is exact at the right. If $a + b = 0$, then $a = -b$ is a chain of $A$ and of $B$, so it is a chain of $A \cap B$. So the sequence is exact in the middle, and it is exact at the left. The maps commute with $\partial$. By @thm:exc-long-exact we get a long exact sequence, and @prop:exc-small-chains replaces $H^{\mathcal{U}}_n(X)$ by $H_n(X)$. For reduced homology, add the augmentations onto $\mathbb{Z}$, $\mathbb{Z} \oplus \mathbb{Z}$ and $\mathbb{Z}$ in degree $-1$. The row of these groups is exact, and the same argument applies.
2. Since $A \cup B$ is $X$, so is $U \cup V$, and the interiors of $U$ and $V$ cover $X$. Part 1 gives the sequence for $U$ and $V$. The inclusions of $A$, $B$ and $A \cap B$ are homotopy equivalences, so they induce isomorphisms by @thm:shom-homotopy-invariance. They commute with $\Phi$ and $\Psi$. Replace each group of the sequence by the isomorphic group for $A$, $B$ or $A \cap B$, and the sequence stays exact.
:::

This is the **Mayer-Vietoris sequence in homology**. The map $\partial$ comes from the zigzag of @fig:exc-zigzag. Let $z$ be a cycle of $X$, and write it, after subdivision, as $z = u + v$ with $u$ in $A$ and $v$ in $B$. Then $\partial [z] = [\partial u]$. The chain $\partial u = -\partial v$ lies in $A \cap B$. This is the computation of Section 7.1. For $S^n$ with $n \ge 1$, take the caps $U = \{ x_{n+1} > -\frac{1}{2} \}$ and $V = \{ x_{n+1} < \frac{1}{2} \}$ of @fig:exc-opening. They are contractible, and $U \cap V$ deformation retracts onto the equator $S^{n-1}$. So the reduced sequence gives $\tilde{H}_k(S^n) \cong \tilde{H}_{k-1}(S^{n-1})$, a second proof of @thm:exc-spheres.

Part 2 needs no open sets, and it applies to subcomplexes. If $A$ and $B$ are subcomplexes of a Delta complex $X$ with $X = A \cup B$, then their simplicial chains give a short exact sequence as in the proof, with no subdivision. So the sequence also holds for simplicial homology. Take $U$ and $V$ as in part 2, and let $\mathcal{U} = \{ U, V \}$. The map $\theta$ of @thm:shom-simplicial-singular sends the simplicial chains of $A \cap B$, $A$, $B$ and $X$ into $C_\bullet(U \cap V)$, $C_\bullet(U)$, $C_\bullet(V)$ and $C^{\mathcal{U}}_\bullet(X)$. By part 2 of @thm:exc-long-exact, it maps the simplicial sequence to the singular one, and it commutes with $\partial$. It is an isomorphism on the groups of $A \cap B$, $A$ and $B$, so the five lemma (@prop:exc-five-lemma) makes it an isomorphism on those of $X$. So the two sequences are the same.

## Surfaces from two pieces

::: example ex:exc-mv-torus (The torus)
Write $T^2 = S^1 \times S^1$. Let $U$ be $T^2$ minus the circle $S^1 \times \{ -1 \}$, and let $V$ be $T^2$ minus $S^1 \times \{ 1 \}$ (@fig:exc-mv-torus). Each of them is $S^1$ times an open arc, so it deformation retracts onto a circle $S^1 \times \{ y \}$. Its group $H_1$ is $\mathbb{Z}$ by @thm:shom-hurewicz. The overlap $U \cap V$ is $S^1$ times two arcs, so it has the homotopy type of two circles $\alpha$ and $\beta$. Both of them are homotopic in $U$ to the core circle, and the same holds in $V$. The reduced sequence reads
$$ 0 \to H_2(T^2) \to \mathbb{Z}^2 \xrightarrow{\Phi} \mathbb{Z} \oplus \mathbb{Z} \xrightarrow{\Psi} H_1(T^2) \xrightarrow{\partial} \tilde{H}_0(U \cap V) \to 0 , $$
since $H_2(U) = H_2(V) = 0$ and $\tilde{H}_0(U) = \tilde{H}_0(V) = 0$. With the bases $[\alpha], [\beta]$ and the two cores, $\Phi(s, t) = (s + t, -(s + t))$. Its kernel is generated by $(1, -1)$, so $H_2(T^2) \cong \mathbb{Z}$. Its cokernel is $\mathbb{Z}^2 / \langle (1, -1) \rangle \cong \mathbb{Z}$, and $\tilde{H}_0(U \cap V) \cong \mathbb{Z}$. So $0 \to \mathbb{Z} \to H_1(T^2) \to \mathbb{Z} \to 0$ is exact. It splits since $\mathbb{Z}$ is free, and $H_1(T^2) \cong \mathbb{Z}^2$.
:::

::: figure fig:exc-mv-torus {fig=g5-exc-mv-torus width=0.85}
The torus as two cylinders. (a) The open cylinder $U$ is the torus minus its inner circle, and the open cylinder $V$ is the torus minus its outer circle. (b) Their overlap $U \cap V$ is two open bands, the top half and the bottom half, with the core circles $\alpha$ and $\beta$. In each cylinder, both $\alpha$ and $\beta$ are homotopic to the core circle.
:::

The generator of $H_2(T^2)$ maps to $[\alpha] - [\beta]$. In the zigzag it is a $2$-cycle $u + v$, where $u$ is a chain of $U$ with boundary $\alpha - \beta$. The map $\partial$ sends the class of the circle $z = \{ x \} \times S^1$ to a generator. Here $u$ is the arc of $z$ in $U$ from a point $p$ of one band to a point $q$ of the other, and $\partial u = q - p$.

::: example ex:exc-mv-klein (The Klein bottle)
Cut $K$ into two open Möbius bands $U$ and $V$ (@fig:exc-mv-klein). Each band has the homotopy type of its core circle (@ex:htpy-mobius). The overlap $U \cap V$ is an open annulus with the core circle $\gamma$. The boundary circle of a Möbius band runs twice round the band. So with suitable generators, $i_* [\gamma] = 2$ in $H_1(U) \cong \mathbb{Z}$ and $j_* [\gamma] = 2$ in $H_1(V)$. Now $\Phi(1) = (2, -2)$ is injective, so $H_2(K) = 0$. Its cokernel is $\mathbb{Z}^2 / \langle (2, -2) \rangle$. With the basis $(1, -1)$ and $(0, 1)$ of $\mathbb{Z}^2$, this is $\mathbb{Z}/2 \oplus \mathbb{Z}$. Here $\tilde{H}_0(U \cap V) = 0$, so $H_1(K) \cong \mathbb{Z} \oplus \mathbb{Z}/2$.
:::

::: figure fig:exc-mv-klein {fig=g5-exc-mv-klein width=0.85}
The Klein bottle as two Möbius bands. (a) The square of the Klein bottle: the left and right sides are glued directly, and the top and bottom are glued with a flip. The band $U$ about the glued sides and the band $V$ about the middle vertical line are Möbius bands, since the flip turns each of them over. (b) The overlap is two vertical strips, which the flip joins into one annulus. Its core circle $\gamma$ runs twice round the core of each band.
:::

Both results agree with the Delta complexes of @prop:shom-torus and @prop:shom-klein, with no matrix. The same method works for each space $Y$ that comes from a space $X$ by attaching a $2$-cell along a loop $\varphi$. Let $c$ be the centre of the cell. Take $U$ the space minus $c$ and $V$ the open cell, as in the proof of @thm:svk-attach-cell. Then $U$ deformation retracts onto $X$, $V$ is contractible, and $U \cap V$ is an open disc minus its centre. A circle round $c$ is homotopic in $U$ to $\varphi$, so it maps to the class $[\varphi]$ in $H_1(X)$, by @thm:shom-hurewicz. If $H_2(X) = 0$, the reduced sequence gives
$$ 0 \to H_2(Y) \to \mathbb{Z} \xrightarrow{1 \mapsto [\varphi]} H_1(X) \to H_1(Y) \to 0 . $$ {#eq:exc-two-cell}

## Wedge sums

Let $x_0 \in X$ and $y_0 \in Y$ be points such that $(X, \{ x_0 \})$ and $(Y, \{ y_0 \})$ are good pairs. Then $(X \sqcup Y, \{ x_0, y_0 \})$ is a good pair, and its quotient is the wedge sum $X \vee Y$ (@def:spq-wedge). By @prop:exc-good-pair-quotient, @prop:exc-pair-sequence and the direct sum of chains of a disjoint union,
$$ \tilde{H}_n(X \vee Y) \cong H_n(X \sqcup Y, \{ x_0, y_0 \}) \cong H_n(X, x_0) \oplus H_n(Y, y_0) \cong \tilde{H}_n(X) \oplus \tilde{H}_n(Y) . $$ {#eq:exc-wedge}
By induction, a wedge of $k$ circles has $H_1 \cong \mathbb{Z}^k$ and $H_n = 0$ for $n \ge 2$, and a wedge of spheres of dimensions $n_1, \dots, n_k$ has one copy of $\mathbb{Z}$ in each degree $n_i$. The isomorphism comes from the inclusions of $X$ and $Y$ into $X \vee Y$.

## The surfaces of genus g

By @lem:svk-polygon and @prop:svk-surfaces, the surface $M_g$ is a bouquet $X$ of $2 g$ circles with one $2$-cell, attached along the word $w = a_1 b_1 a_1^{-1} b_1^{-1} \cdots a_g b_g a_g^{-1} b_g^{-1}$. By @eq:exc-wedge, $H_1(X)$ is free on the letters and $\tilde{H}_n(X) = 0$ for $n \ne 1$. The class $[\varphi]$ is the image of $w$ in the abelianization of the free group, which counts each letter with signs. Each letter occurs once with each sign, so $[\varphi] = 0$, and @eq:exc-two-cell gives
$$ H_2(M_g) \cong \mathbb{Z} , \qquad H_1(M_g) \cong \mathbb{Z}^{2 g} . $$
For $N_h$ the word is $a_1 a_1 \cdots a_h a_h$, so $[\varphi] = 2 (a_1 + \cdots + a_h)$, which is not $0$. So $H_2(N_h) = 0$. With the basis $a_1, \dots, a_{h-1}, a_1 + \cdots + a_h$ of $\mathbb{Z}^h$, the quotient is
$$ H_1(N_h) \cong \mathbb{Z}^{h-1} \oplus \mathbb{Z}/2 . $$
In all cases $H_n = 0$ for $n \ge 3$, by the sequence. The homology tells $M_g$ and $N_h$ apart: $H_2$ separates the two families, and $H_1$ gives $g$ and $h$. This is the homology form of @prop:svk-surfaces, and the free part of $H_1$ matches the Betti numbers of Section 6.7.

## The four point circle

Let $S$ be the four point circle of Section 1.7, with open points $a$ and $b$, closed points $c$ and $d$, and $a, b < c, d$. The smallest open sets of $c$ and $d$ are $U_c = \{ a, b, c \}$ and $U_d = \{ a, b, d \}$. They cover $S$ and they are open, so part 1 of @thm:exc-mayer-vietoris applies. In $U_c$ the point $c$ is the greatest element. The constant map at $c$ is above the identity, so the two maps are homotopic by @lem:htpy-finite-order-homotopy, and $U_c$ is contractible. The same holds for $U_d$. The overlap $U_c \cap U_d = \{ a, b \}$ is two open points, a discrete space. The reduced sequence gives
$$ 0 \to H_1(S) \xrightarrow{\partial} \tilde{H}_0(\{ a, b \}) \cong \mathbb{Z} \to 0 , $$
and $\tilde{H}_n(S) = 0$ for $n \ne 1$. So $S$ has the homology of $S^1$, as Section 1.7 promised, although no map $S \to S^1$ is a homotopy equivalence. McCord proved more [@mccord1966]. For each finite $T_0$ space $X$ there is a simplicial complex $\mathcal{K}_X$, whose simplices are the chains of $X$, and a map $|\mathcal{K}_X| \to X$ that induces isomorphisms on all homotopy groups and on all homology groups. For the four point circle, $\mathcal{K}_S$ is a square (@exr:htpy-mccord).

## Computing with the sequence

The sequence also checks computations. Let $A$ and $B$ be subcomplexes of a finite simplicial complex, with $X = A \cup B$. With simplicial chains with rational coefficients, all groups are vector spaces over $\mathbb{Q}$, and the long exact sequence of @thm:exc-long-exact is an exact sequence of vector spaces. The dimension of the $n$-th group of a finite complex is $c_n - r_n - r_{n+1}$, the Betti number $b_n$ of @def:shom-betti. Write $\varphi_n$ for the rank of $\Phi$ in degree $n$. Exactness at the three groups round $H_n(X)$ and @cor:quo-alternating-sum give
$$ b_n(X) = b_n(A) + b_n(B) - \varphi_n + b_{n-1}(A \cap B) - \varphi_{n-1} . $$ {#eq:exc-mv-ranks}
The alternating sum of the terms $\varphi_n$ cancels, so $\chi(X) = \chi(A) + \chi(B) - \chi(A \cap B)$. This also follows from counting simplices.

::: algorithm alg:exc-subdivide (Barycentric subdivision of a simplicial complex)
1. input: a simplicial complex $\mathcal{K}$, as a list of facets, each a set of vertices
2. list all faces of all facets, without repeats; these are the vertices of $\operatorname{Sd} \mathcal{K}$
3. for each facet $\tau$, list the chains $\sigma_0 \subset \sigma_1 \subset \cdots \subset \sigma_d = \tau$ of faces with $\dim \sigma_i = i$
4. return these chains as the facets of $\operatorname{Sd} \mathcal{K}$
:::

A facet of dimension $d$ has $(d + 1)!$ such chains, one for each order of its vertices. For a complex of dimension $2$ with $f_0$ vertices, $f_1$ edges and $f_2$ triangles, the subdivision has $f_0 + f_1 + f_2$ vertices, $2 f_1 + 6 f_2$ edges and $6 f_2$ triangles. For one triangle this is $7$, $12$ and $6$, as in @fig:exc-subdivision.

::: algorithm alg:exc-mv (The ranks of a Mayer-Vietoris sequence)
1. input: two finite simplicial complexes $A$ and $B$, as lists of facets
2. form $X = A \cup B$ and $A \cap B$, the faces that lie in both
3. compute the Betti numbers $b_n$ of $A \cap B$, $A$, $B$ and $X$ from the ranks of their boundary matrices over $\mathbb{Q}$
4. for each $n$, find a basis $z_1, \dots, z_m$ of the $n$-cycles of $A \cap B$ over $\mathbb{Q}$
5. let $\varphi_n$ be the rank of the vectors $(z_i, -z_i)$ together with the boundaries of $A$ and of $B$, minus the rank of these boundaries
6. predict $b_n(X)$ by @eq:exc-mv-ranks, compare it with step 3, and return all the numbers
:::

The package `examples/G5/mayervietoris` follows both algorithms. Its function `Subdivide` gives $25$, $60$ and $36$ simplices for the second subdivision of a triangle. Its function `Sequence` splits the torus with $7$ vertices (@fig:cw-triangulation) into the star of one vertex and the rest. Section 6.3 shows that $7$ vertices is the least number for the torus. The program finds the Betti numbers $1$, $2$ and $1$ from the pieces.

The star $A$ of a vertex is a hexagon cut into $6$ triangles, a disc. The rest $B$ is the torus minus an open disc, which has the homotopy type of $S^1 \vee S^1$. They meet in the link of the vertex, a cycle of $6$ edges. Its class maps to $0$ in $H_1(B)$, since it is the boundary word $a b a^{-1} b^{-1}$, so $\varphi_1 = 0$.

| $n$ | $b_n(A \cap B)$ | $b_n(A)$ | $b_n(B)$ | $\varphi_n$ | $b_n(X)$ by @eq:exc-mv-ranks |
| --- | --- | --- | --- | --- | --- |
| $0$ | $1$ | $1$ | $1$ | $1$ | $1 + 1 - 1 = 1$ |
| $1$ | $1$ | $0$ | $2$ | $0$ | $0 + 2 - 0 + 1 - 1 = 2$ |
| $2$ | $0$ | $0$ | $0$ | $0$ | $0 + 0 - 0 + 1 - 0 = 1$ |

::: check chk:exc-mayer-vietoris
1. Cover $S^1$ by two open arcs that meet in two arcs. What does the reduced sequence give for $H_1(S^1)$?
2. The projective plane is a point with one $1$-cell and one $2$-cell, attached along the loop $a a$. What does @eq:exc-two-cell give?
3. What is the homology of $S^1 \vee S^2$?
:::
