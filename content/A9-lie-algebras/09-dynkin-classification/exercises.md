---
title: Exercises
---

Unless an exercise says otherwise, $\Phi$ is a root system in the Euclidean space $E$ with the base $\alpha_1, \dots, \alpha_n$ and the Cartan matrix $C$. The numbers of the vertices are those of @fig:dynk-opening.

::: exercise exr:dynk-b3-c3 {level=1}
Write down the Cartan matrices of $B_3$ and $C_3$ from the bases of @prop:rsys-classical. Check that each is the transpose of the other, and explain this with the dual root system.
:::

::: exercise exr:dynk-det-an {level=1}
Compute the determinant of the Cartan matrix of $A_n$ for $n = 1, 2, 3, 4$ by row operations or expansions, without the recursion of @prop:dynk-det. Compare with $n + 1$.
:::

::: exercise exr:dynk-rank-two-dim {level=1}
Show that the simple Lie algebras of rank $2$ over $\mathbb{C}$ have the dimensions $8$, $10$ and $14$. What is the dimension of the semisimple algebra of rank $2$ that is not simple?
:::

::: exercise exr:dynk-delete {level=1}
For each vertex of the diagram $E_8$ delete the vertex and its edges. Write down the types of the components that remain.
:::

::: exercise exr:dynk-connected {level=2}
Give a second proof of the first claim of @prop:dynk-connected without @prop:rsys-irreducible-base.

1. Let the diagram be connected. Show that $\alpha_1 + \dots + \alpha_n$ is a root.
2. Conclude that $\Phi$ is irreducible.
3. Let the diagram be the union of two nonempty parts without an edge between them. Show that $\Phi$ is reducible.
:::

::: exercise exr:dynk-rules {level=2}
Prove rules 3 and 4 of @lem:dynk-admissible-rules again by the method of one vector, and find a rule for a whole chain. Let $U$ be an admissible set.

1. Show that the sum $x$ of the vertices of a cycle would satisfy $(x, x) \leq 0$. This gives rule 3.
2. Let $v_1, \dots, v_k$ be a chain of single edges, and let $u_1, \dots, u_l$ be the vertices outside that are joined to it, $u_j$ by $m_j$ edges. Compute $(x, x)$ for $x = 2\sum_i v_i + \sum_j \sqrt{m_j}\,u_j$, and conclude that $m_1 + \dots + m_l \leq 3$.
3. Explain why part 2 contains rule 4, and how it replaces rule 5 in the proof of @thm:dynk-diagrams.
:::

::: exercise exr:dynk-highest-g2 {level=2}
Show that the highest root of $G_2$ is $3\alpha_1 + 2\alpha_2$ with $\alpha_1$ short. Use only the Cartan matrix and @prop:dynk-highest. Which root is the highest among the short ones?
:::

::: exercise exr:dynk-so6 {level=2}
Let $V = \mathbb{C}^4$, and let $\mathfrak{sl}_4$ act on the [[exterior-power|exterior square]] $\Lambda^2V$ (@def:wedge-exterior-power) by $x(v \wedge w) = xv \wedge w + v \wedge xw$.

1. Show that $\omega \wedge \omega' = B(\omega, \omega')\,e_1 \wedge e_2 \wedge e_3 \wedge e_4$ defines a symmetric bilinear form $B$ on $\Lambda^2V$, and that $B$ is not degenerate.
2. Show that $B(x\omega, \omega') + B(\omega, x\omega') = 0$ for all $x \in \mathfrak{sl}_4$.
3. Conclude that $\mathfrak{sl}_4 \cong \mathfrak{so}_6$.
:::

::: exercise exr:dynk-serre-sl3 {level=2}
Show that $e_1 = E_{12}$, $e_2 = E_{23}$, $f_1 = E_{21}$, $f_2 = E_{32}$ and $h_i = [e_i, f_i]$ satisfy the Serre relations of $A_2$ in $\mathfrak{sl}_3$, and that they generate $\mathfrak{sl}_3$.
:::

::: exercise exr:dynk-serre-so5 {level=2}
Let $e_1, e_2$ be root vectors of $\mathfrak{so}_5$ for the simple roots $\alpha_1 = \varepsilon_1 - \varepsilon_2$ and $\alpha_2 = \varepsilon_2$ of $B_2$. Decide with roots and without matrices which of the following elements are $0$: $[e_1, [e_1, e_2]]$, $[e_2, [e_2, e_1]]$, $[e_2, [e_2, [e_2, e_1]]]$. Find the numbers $[h_1, e_2]/e_2$ and $[h_2, e_1]/e_1$, and compare with @ex:dynk-serre-sp4.
:::

::: exercise exr:dynk-diagrams {level=3}
Prove @thm:dynk-diagrams in a second way, without the angles @eq:dynk-arm-angle. Let $U$ be an admissible set with a connected graph.

1. Use part 2 of @exr:dynk-rules to show that the graph is a chain with at most one double edge, or a pair with a triple edge, or a tree $T_{p,q,r}$.
2. For each of the trees $T_{3,3,3}$, $T_{4,4,2}$ and $T_{6,3,2}$ find a combination of the vertices with positive coefficients and the length $0$.
3. Do the same for the chain of five vertices with the double edge between the third and the fourth.
4. Conclude that only the graphs of the nine types remain, and find the arrows.
:::

::: exercise exr:dynk-cartan-determines {level=3}
Prove @thm:dynk-cartan-determines in a second way, with reflections. Let $f$ be the linear map with $f(\alpha_i) = \alpha'_i$, and let $s_i$ and $s'_i$ be the reflections of $\alpha_i$ and $\alpha'_i$. Show $f \circ s_i = s'_i \circ f$, then $f(\Phi) = \Phi'$ with part 3 of @prop:rsys-add-simple, and then that $f$ keeps all pairings.
:::

::: exercise exr:dynk-f4 {level=3}
Let $\Phi_l$ be the set of the $24$ long vectors in part 1 of @prop:dynk-exceptional-roots, and $\Phi_s$ the set of the $24$ short ones. Let $T$ be the linear map of $\mathbb{R}^4$ with $T(x) = \tfrac12(x_1 + x_2, x_1 - x_2, x_3 + x_4, x_3 - x_4)$.

1. Show that $T$ multiplies all lengths by $1/\sqrt2$, that $T(\Phi_l) = \Phi_s$ and that $2T(\Phi_s) = \Phi_l$.
2. Show with $T$ that $\Phi_l \cup \Phi_s$ is a root system. You only have to check the reflections of long roots by hand.
3. Show that it is irreducible, and find its type by counting.
:::

::: exercise exr:dynk-e8 {level=3}
In $\mathbb{R}^9$, let $E$ be the space of the vectors with coordinate sum $0$, let $h = \tfrac13(1, \dots, 1)$ and
$$ \Psi = \{\varepsilon_i - \varepsilon_j : i \neq j\} \cup \{\pm(h - \varepsilon_i - \varepsilon_j - \varepsilon_k) : i < j < k\} . $$

1. Show that $\Psi$ has $240$ elements and is a root system. Describe it as the set of all vectors of length $\sqrt2$ in a set that is closed under sums.
2. Show that $\varepsilon_i - \varepsilon_{i+1}$ for $1 \leq i \leq 7$ and $h - \varepsilon_1 - \varepsilon_2 - \varepsilon_3$ form a base with the diagram $E_8$.
3. Conclude that $\Psi$ is isomorphic to the set of the $240$ vectors in part 2 of @prop:dynk-exceptional-roots.
:::

::: exercise exr:dynk-octonions {level=4 source=baez2002}
Let $\mathbb{O}$ be the space of the quadruples $(a, b, u, w)$ with $a, b \in \mathbb{C}$ and $u, w \in \mathbb{C}^3$, with the product
$$ (a, b, u, w)(a', b', u', w') = (aa' + u \cdot w', \ bb' + w \cdot u', \ au' + b'u - w \times w', \ a'w + bw' + u \times u') . $$
These are the octonions over $\mathbb{C}$. Let $p = (1, 0, 0, 0)$ and $m = (0, 1, 0, 0)$, so $p + m$ is the unit.

1. For $A \in \mathfrak{sl}_3$ and $x, y \in \mathbb{C}^3$ show that the following maps are derivations: $D_A(a, b, u, w) = (0, 0, Au, -A^\mathsf{T}w)$, $D_x(a, b, u, w) = (-x \cdot w, x \cdot w, (a - b)x, x \times u)$ and $D^y(a, b, u, w) = (-y \cdot u, y \cdot u, y \times w, (a - b)y)$.
2. Show that every derivation of $\mathbb{O}$ is a sum $D_A + D_x + D^y$. So $\operatorname{Der}(\mathbb{O})$ has the dimension $14$.
3. Show that $\operatorname{Der}(\mathbb{O})$ is simple of type $G_2$.
:::

::: exercise exr:dynk-gabriel {level=4 source=gabriel1972}
Let $f \colon V_1 \to V_2$ and $g \colon V_2 \to V_3$ be a representation of the quiver $1 \to 2 \to 3$ over a field $k$, with spaces of finite dimension.

1. Show that it is a direct sum of copies of the six representations in @ex:dynk-quiver-a3.
2. Show that these six are indecomposable and that their dimension vectors are the positive roots of $A_3$.
3. Do the same for the quiver $1 \to 2 \leftarrow 3$.
:::

::: exercise exr:dynk-compute {level=2 compute=true}
Write a program that lists all connected matrices of finite type of rank at most $4$, with entries $0$, $-1$, $-2$ or $-3$ off the diagonal (@alg:dynk-posdef). Check that there are $1$, $5$, $15$ and $88$, and $1$, $3$, $3$ and $5$ up to reordering. For each type compare the number of its matrices with $n!$ divided by the number of symmetries of the diagram.
:::

::: exercise exr:dynk-lean {level=2 lean=true}
In Mathlib the class `RootPairing.EmbeddedG2` says that a crystallographic reduced root pairing contains two roots with the pairing $-3$. Prove in Lean that an irreducible root pairing with this property has twelve roots. Use `RootPairing.EmbeddedG2.card_index_eq_twelve`.

```lean
import Mathlib

example (ι R M N : Type*) [CommRing R] [CharZero R] [IsDomain R] [Finite ι]
    [AddCommGroup M] [Module R M] [AddCommGroup N] [Module R N]
    (P : RootPairing ι R M N) [P.EmbeddedG2] [P.IsIrreducible] :
    Nat.card ι = 12 := by
  sorry
```
:::
