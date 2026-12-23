---
title: Properties that survive
---

How do we show that two groups are not quasi-isometric? We need a property that a quasi-isometry cannot destroy.

::: definition def:qiso-invariant (Quasi-isometry invariant)
A property $P$ of finitely generated groups is a **quasi-isometry invariant** if each group that is quasi-isometric to a group with $P$ also has $P$.
:::

To be finite is such a property: a group is finite exactly if its metric is bounded. By @prop:qiso-first an invariant also passes between a group and its subgroups of finite index. So "abelian" and "free" are not invariants. The first interesting invariant concerns loops. The relation $\preceq$ compares Dehn functions up to a constant (@def:wmet-dehn-function).

::: theorem thm:qiso-finitely-presented (Finite presentations and Dehn functions)
Let $G$ and $H$ be finitely generated groups that are quasi-isometric. If $H$ is finitely presented, then so is $G$. The Dehn functions of any two finite presentations of $G$ and of $H$ satisfy $\delta_G \preceq \delta_H$ and $\delta_H \preceq \delta_G$.
:::

::: proof
The idea: carry a loop from $G$ to $H$, fill it there, and carry the filling back.

Let $S$ be a finite generating set of $G$, and let $\langle T \mid Q \rangle$ be a finite presentation of $H$. Let $f \colon G \to H$ be a quasi-isometry with the quasi-inverse $h$. There is an integer $K \geq 1$ such that $f$ and $h$ map neighbours in the Cayley graphs to points at a distance of at most $K$, and $d(h(f(x)), x) \leq K$ for all $x \in G$. For each edge from $x$ to $y$ in $\operatorname{Cay}(G, S)$ choose a shortest path from $f(x)$ to $f(y)$, and take its reverse for the edge from $y$ to $x$. So $f$ carries each path of length $n$ to a path $f_*$ of length at most $Kn$. In the same way $h$ carries paths in $\operatorname{Cay}(H, T)$ to paths in $\operatorname{Cay}(G, S)$. A step back and forth goes to a path back and forth.

Let $\rho \geq 1$ be at least the length of each word in $Q$, and let $M = \max(K\rho, K^2 + 2K + 1)$. Let $R$ be the finite set of all words in $S$ of length at most $M$ that are $1$ in $G$. We claim: a word $w$ in $S$ of length $n$ with $w = 1$ in $G$ is, in the free group on $S$, a product of at most $\delta_H(Kn) + n$ conjugates of elements of $R$ and their inverses.

*Filling.* Let $x_0 = 1, x_1, \dots, x_n = 1$ be the vertices of the closed path of $w$. Its image under $f_*$ is a closed path that starts at $f(1)$ and reads a word $v$ of length at most $Kn$. Since $v = 1$ in $H$, there are $N \leq \delta_H(Kn)$, words $p_i$ and $q_i \in Q \cup Q^{-1}$ such that $v = \prod_{i=1}^N p_i q_i p_i^{-1}$ in the free group on $T$. Apply $h_*$ to the path from $f(1)$ that reads the right side. Each part $q_i$ becomes a closed path of length at most $K\rho$, so it reads an element of $R$. The part $p_i^{-1}$ runs back on the path of $p_i$. Both sides differ only by steps back and forth, so $h_*$ gives the same element of the free group on $S$ for both. So the word $w'$ that $h_* f_*$ of the closed path reads is a product of $N$ conjugates of elements of $R$.

*Comparing.* Let $c_j$ be the word of a shortest path from $x_j$ to $h(f(x_j))$, with $c_n = c_0$. It has a length of at most $K$. Let $s_j$ be the letter of $w$ from $x_{j-1}$ to $x_j$, and let $e_j$ be the word of the image of this edge under $h_*f_*$. It has a length of at most $K^2$. Then $r_j = s_j c_j e_j^{-1} c_{j-1}^{-1}$ reads a closed path of length at most $1 + K + K^2 + K$, so $r_j \in R$. We get
$$ w = s_1 \cdots s_n = \prod_{j=1}^n r_j \, c_{j-1} e_j c_j^{-1} . $$ {#eq:qiso-ladder}
Move all $r_j$ to the left. They become conjugates, and what is left is $c_0 e_1 \cdots e_n c_n^{-1} = c_0 w' c_0^{-1}$. This proves the claim.

So $\langle S \mid R \rangle$ is a finite presentation of $G$ with $\delta_G(n) \leq \delta_H(Kn) + n$, and $\delta_G \preceq \delta_H$. Now $G$ is finitely presented too, so we can exchange the two groups. For other finite presentations use @prop:wmet-dehn-invariant.
:::

::: example ex:qiso-free-plane (The free group and the plane)
The free group $F_2 = \langle a, b \mid \varnothing \rangle$ has the Dehn function $0$. The group $\mathbb{Z}^2$ has $\delta(4n) \geq n^2$ by @prop:wmet-area-square, and this is not $\preceq 0$. So $\mathbb{Z}^2$ is not quasi-isometric to $F_2$, and in the same way not to $\mathbb{Z}$.
:::

These are the invariants of this book, each with two groups that it tells apart.

| Invariant | Two groups | Proof |
| --- | --- | --- |
| to be finitely presented | $F_2$ and the lamplighter group | this section; Chapter 6 for the example |
| growth of the Dehn function | $F_2$ and $\mathbb{Z}^2$ | this section |
| dimension $n$ of $\mathbb{Z}^n$ | $\mathbb{Z}^2$ and $\mathbb{Z}^3$ | @sec:qiso-cones |
| growth of the balls | $\mathbb{Z}^3$ and $H(\mathbb{Z})$ | Chapter 3 |
| to be hyperbolic | $\pi_1(M_2)$ and $\mathbb{Z}^2$ | Chapter 4 |
| number of ends | $F_2$ and $\pi_1(M_2)$ | Chapter 5 |
| to be amenable | $F_2$ and $BS(1, 2)$ | Chapter 7 |

## Quasi-isometric, but not commensurable

Commensurable groups are quasi-isometric. The converse is false. For a finite group $F$ let $F \wr \mathbb{Z}$ be the set of the pairs $(\varphi, p)$, where $p \in \mathbb{Z}$ and $\varphi \colon \mathbb{Z} \to F$ has $\varphi(m) \neq 1$ for only finitely many $m$. The product is
$$ (\varphi, p)(\psi, q) = (\varphi \cdot \psi_p, \; p + q) \qquad \text{with } \psi_p(m) = \psi(m - p) . $$ {#eq:qiso-wreath}
This is the [[wreath-product|wreath product]]. For $F = \mathbb{Z}/2$ it is the lamplighter group (@def:wmet-lamplighter). Now each lamp has $|F|$ states. The step $t = (1, 1)$ and the elements $(\varphi, 0)$ with $\varphi(m) = 1$ for all $m \neq 0$ generate the group.

::: proposition prop:qiso-wreath (Two groups with one Cayley graph)
The groups $\mathbb{Z}/60 \wr \mathbb{Z}$ and $A_5 \wr \mathbb{Z}$ are quasi-isometric, but not commensurable.
:::

::: proof
In $F \wr \mathbb{Z}$, right multiplication by $t^{\pm 1}$ changes $p$ to $p \pm 1$. Right multiplication by the other generators changes the value $\varphi(p)$ into each other element of $F$. This description does not use the product of $F$. Both $\mathbb{Z}/60$ and $A_5$ have $60$ elements. A bijection $\beta$ between them with $\beta(1) = 1$ gives the bijection $(\varphi, p) \mapsto (\beta \circ \varphi, p)$, which keeps neighbours in both directions. So it is an isometry of the word metrics.

$\mathbb{Z}/60 \wr \mathbb{Z}$ has the abelian normal subgroup of all $(\varphi, 0)$ with the quotient $\mathbb{Z}$, so it is solvable, and so are its subgroups. We show that each subgroup $K$ of finite index in $G = A_5 \wr \mathbb{Z}$ contains a copy of $A_5$, which is not solvable. By making $K$ smaller we may assume that $K$ is normal. Let $A_m \cong A_5$ be the subgroup of all $(\varphi, 0)$ with $\varphi = 1$ outside $m$. Since $A_5$ is simple (@thm:alt-a5-simple), $A_m \cap K$ is $1$ or $A_m$. Suppose that it is $1$ for each $m$. Then $G \to G/K$ is injective on each $A_m$. The finite group $G/K$ has only finitely many subgroups, so $A_m$ and $A_l$ have the same image for some $m \neq l$. Elements of $A_m$ and $A_l$ commute, so this image is abelian, a contradiction.
:::

So a group can be quasi-isometric to a solvable group and have no solvable subgroup of finite index. This example is due to Dyubina [@dyubina2000].

::: check chk:qiso-invariants
1. Is "to have an element of order $2$" a quasi-isometry invariant?
2. In the proof of @thm:qiso-finitely-presented take $G = H$ and $f = h = \operatorname{id}$, with one generating set. Which $K$, $M$ and $R$ do you get?
3. How many neighbours has a vertex in the Cayley graph of $A_5 \wr \mathbb{Z}$ that the proof uses?
:::
