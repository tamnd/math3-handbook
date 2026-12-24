---
title: Hypergraphs
---

## The same machine for triples

Nothing in @sec:flga-flags to @sec:flga-semidefinite depends on edges with two vertices. A *3-graph* is a 3-uniform hypergraph. A type is a 3-graph on $[k]$, a flag is a 3-graph with $k$ numbered roots that span the type, and densities, products, averages and certificates are defined with the same words. All proofs stay the same, since they speak only about random sets of vertices. For types of size 1 or 2 there is no choice, since two vertices span no triple.

The main open case is Turán's problem from Chapter 2: find $\pi(K_4^{(3)})$, the largest density of triples such that no four points contain all four of their triples. By @prop:esst-turan-construction it is at least $\frac59$, and Turán conjectured that it is $\frac59$ [@turan1941].

::: example ex:flga-first-bounds (First bounds for the tetrahedron)
Let $\mathcal{G}$ be the class of the 3-graphs without $K_4^{(3)}$. With no squares at all, @thm:flga-certificate says that $\pi(K_4^{(3)})$ is at most the largest density of a member of $\mathcal{G}$ with $m$ vertices. For $m = 4$ this is $\frac34$. For $m = 5$ it is $\frac{7}{10}$, since at most 7 of the 10 triples are possible (@ex:esst-decaen-small).

Now take one square with $m = 4$. Use the type of size 2, and flags of size 3: the flag $e$, in which the two roots and the third vertex are an edge, and the flag $\bar e$, in which they are not. For $i = 0, 1, 2, 3$ there is one 3-graph $T_i$ on 4 vertices with $i$ edges. Choose two roots and call the other vertices $x$ and $y$. The triples of the roots with $x$ and with $y$ are a random pair of the four triples. So in $T_i$ both are edges with probability $\binom i2 / 6$, exactly one is an edge with probability $i(4 - i)/6$, and none with probability $\binom{4-i}{2}/6$. The value of $(e - 2\bar e)^2$ is $1$, $-2$ and $4$ in the three cases. So
$$ [\![ (e - 2 \bar e)^2 ]\!] = 4\, T_0 + T_1 - \tfrac12 T_2 - \tfrac12 T_3 . $$ {#eq:flga-tetrahedron-square}
The edge densities of $T_0, \dots, T_3$ are $0, \frac14, \frac12, \frac34$. With one sixth of the square we get the values $\frac23, \frac{5}{12}, \frac{5}{12}, \frac23$. So $\pi(K_4^{(3)}) \le \frac23$.
:::

This is the bound of de Caen from @thm:esst-decaen, now as a line of arithmetic. It is also the limit of the method for $m = 4$. A certificate can use a matrix with the entries $a, b, c$ for $e^2$, $e\bar e$ and $\bar e^2$, where $a, c \ge 0$ and $b^2 \le ac$. The value of $T_0$ is $c$. The value of $T_3$ is $\frac34 + \frac12(a + b)$, and $a + b \ge a - \sqrt{ac} \ge -\frac c4$. So the bound is at least the larger one of $c$ and $\frac34 - \frac c8$, and this is at least $\frac23$. For the type of size 1 the flags must have size at most 2, and there is only one of them. A better bound needs more vertices.

## The bounds by year

With larger $m$ a computer finds better bounds. The table and @fig:flga-tetrahedron show the upper bounds for $\pi(K_4^{(3)})$ that we found in the literature.

| Year | Upper bound | Source | Status |
|---|---|---|---|
| 1983 | $\frac23 = 0.666\dots$ | de Caen [@decaen1983] | proof, @thm:esst-decaen |
| 1999 | $\frac{3 + \sqrt{17}}{12} = 0.59359\dots$ | Chung and Lu [@chunglu1999] | proof |
| 2010 | $0.561666$ | Razborov [@razborov2010] | flag algebras, numerical computation |
| 2012 | $0.5615$ | Baber [@baber2012] | flag algebras, preprint |
| 2026 | $0.557789$ | Jeong and others [@jeong2026] | preprint of September 2026, not refereed |

::: figure fig:flga-tetrahedron {fig=d7-flga-tetrahedron width=0.9}
Upper bounds for the Turán density of $K_4^{(3)}$ by year. The horizontal line is the lower bound $\frac59 = 0.555\dots$ from Turán's construction. The filled points are proofs in refereed papers, the open circles are numerical results or preprints. The scale on the left begins at 0.55.
:::

The conjecture is still open. In the autumn of 2026 two preprints brought new numbers. Neither was refereed in December 2026, and nothing in this chapter depends on them. A preprint of September 23, 2026 by G. Jeong and others claims the bound $\pi(K_4^{(3)}) < 0.557789$, with an exact certificate for seven vertices and a formal proof in Lean 4 [@jeong2026]. A preprint of October 24, 2026 by B. Lidický and J. Volec solves larger semidefinite programs, and it reports the value $0.55753$ for this problem from numerical computation [@lidickyvolec2026]. We have read the abstracts and have not checked the certificates.

Why is a problem with the simple conjecture $\frac59$ so hard for this method? One reason is that the conjectured best 3-graph is not the only one. There are exponentially many different constructions with the density $\frac59$ [@keevash2011], and @exr:esst-second-construction gives some of them. By @prop:flga-sharp a sharp certificate has to respect every one of them, and this is a long list of forced equations. A. A. Razborov showed that one more condition removes the difficulty. If a 3-graph has no $K_4^{(3)}$, and in addition no four vertices span exactly one edge, then its density is at most $\frac59 + o(1)$ [@razborov2010]. We state this without proof.

## Two relatives

*The tetrahedron without one edge.* Let $K_4^{(3)-}$ be the 3-graph with four vertices and three edges. An iterated construction of P. Frankl and Z. Füredi gives $\pi(K_4^{(3)-}) \ge \frac27 = 0.2857\dots$ [@franklfuredi1984]. R. Baber and J. Talbot proved the upper bound $0.2871$ with flag algebras [@babertalbot2011]. The preprint [@lidickyvolec2026] reports $0.2865$, again from numerical computation. The exact value is not known.

*Tight cycles.* The tight cycle $C_\ell^{(3)}$ has the vertices $0, \dots, \ell - 1$ and all edges $\{i, i+1, i+2\}$ modulo $\ell$. If $\ell$ is divisible by 3, it is contained in a complete 3-partite 3-graph, so its Turán density is 0 (@cor:esst-partite-zero). N. Kamčev, S. Letzter and A. Pokrovskiy proved that for all sufficiently large $\ell$ that are not divisible by 3 the density is $2\sqrt3 - 3 = 0.464\dots$ [@kamcev2024]. We state this without proof. An irrational number cannot come from a certificate with rational matrices in one step, since such a certificate gives a rational bound $B$.

There are also many exact results. V. Falgas-Ravry and E. R. Vaughan found the Turán densities of several families of 3-graphs with the semidefinite method, and their program Flagmatic is free to use [@falgasravry2013].

::: pitfall pit:flga-numerical (Read the word "bound" with care)
Some numbers in the literature come from a solver with floating numbers, and the matrices were not made exact. By @prop:flga-rational a true certificate can be made rational with a small loss. But the output of a solver is not yet a certificate, since its matrices may miss the conditions by a small amount. In a table of bounds, say for each number which kind it is.
:::

::: check chk:flga-hypergraphs
1. How many 3-graphs with 4 vertices are there, up to isomorphism? Why is the number so small?
2. What does @ex:flga-first-bounds with $m = 4$ and no squares give for $\pi(K_4^{(3)-})$?
3. Which of the rows in the table is a complete proof on paper in this book?
:::
