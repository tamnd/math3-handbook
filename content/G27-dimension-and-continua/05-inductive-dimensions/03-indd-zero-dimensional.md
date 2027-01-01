---
title: Zero-dimensional spaces
---

From here on, all spaces are separable metric spaces. This section shows that the zero-dimensional ones are the subspaces of the Cantor set, and that being totally disconnected is weaker.

## The Cantor set is universal

We use the Cantor cube $\{ 0, 1 \}^{\mathbb{N}}$ of the sequences $a = (a_0, a_1, \dots)$ with the product topology. The map $h(a) = \sum_{k \ge 0} 2 a_k 3^{-(k+1)}$ is a homeomorphism onto the Cantor set $C$ (@thm:tych-cantor-cube). For a finite word $w = w_0 \cdots w_{L-1}$ of zeros and ones, the cylinder $[w]$ is the set of the $a$ with $a_k = w_k$ for $k < L$. It is clopen, since its complement is a finite union of cylinders. The cylinders form a base, so $\operatorname{ind} C = 0$.

::: theorem thm:indd-universal-zero (The Cantor set is universal) {lean="none: Mathlib has ZeroDimensionalSpace and zeroDimensionalSpace_iff_isTopologicalBasis_isClopen; the embedding in the Cantor set is not yet tied"}
A separable metric space $X$ with $\operatorname{ind} X \le 0$ is homeomorphic to a subspace of the Cantor set $C$. Conversely, each subspace of $C$ has $\operatorname{ind} \le 0$.
:::

::: proof
The converse follows from $\operatorname{ind} C = 0$ and @lem:indd-subspace.

Let $X \ne \varnothing$. By @prop:indd-zero, part 1, $X$ has a countable base of clopen sets. List it as $U_0, U_1, U_2, \dots$, with repetitions if it is finite. Define $g \colon X \to \{ 0, 1 \}^{\mathbb{N}}$ by $g(x)_i = 1$ if $x \in U_i$ and $g(x)_i = 0$ if $x \notin U_i$.

Each coordinate $x \mapsto g(x)_i$ is continuous, since $U_i$ and $X \setminus U_i$ are open. So $g$ is continuous. Let $x \ne y$. The set $X \setminus \{ y \}$ is open and contains $x$, so some $U_i$ has $x \in U_i$ and $y \notin U_i$. Then $g(x)_i \ne g(y)_i$, and $g$ is injective.

For each $i$, $g(U_i) = g(X) \cap \{ a : a_i = 1 \}$, which is open in $g(X)$. Each open $V \subseteq X$ is a union of sets $U_i$, and $g$ is injective, so $g(V)$ is the union of the sets $g(U_i)$ and is open in $g(X)$. So $g$ is a homeomorphism onto $g(X)$, and $h \circ g$ embeds $X$ in $C$.
:::

::: example ex:indd-cantor-square (The square of the Cantor set)
The map $\alpha(a) = ((a_0, a_2, a_4, \dots), (a_1, a_3, a_5, \dots))$ is a bijection from $\{ 0, 1 \}^{\mathbb{N}}$ onto $\{ 0, 1 \}^{\mathbb{N}} \times \{ 0, 1 \}^{\mathbb{N}}$. Each coordinate of $\alpha(a)$ is a coordinate of $a$, and each coordinate of $a$ is a coordinate of $\alpha(a)$. So $\alpha$ and $\alpha^{-1}$ are continuous, and $C \times C$ is homeomorphic to $C$. The map $\alpha$ carries the cylinder of a word of length $2m$ onto a product of two cylinders of words of length $m$ (@fig:indd-cantor-tree). The package `examples/G27/cantor` computes $\alpha$, its inverse and the clopen covers by cylinders.
:::

::: figure fig:indd-cantor-tree {fig=g27-indd-cantor-tree width=0.95}
On the left, the first four levels of the binary tree. Each node is a word $w$, and its leaves below give the cylinder $[w]$; the bottom row shows the matching intervals of the Cantor set. On the right, the alternate-digit map sends the cylinder $[0110]$ to the product of the cylinders $[01]$ and $[10]$, a small square in $C \times C$.
:::

## Brouwer's theorem

The Cantor set is compact, zero-dimensional, and has no isolated points (@thm:cpt-cantor-set). Brouwer proved that these three properties determine it [@brouwer1910]. The proof builds finer and finer partitions of a space into clopen pieces, labelled by words like the cylinders.

::: proposition prop:indd-cantor-unique (Brouwer's theorem) {lean="none: Mathlib has ZeroDimensionalSpace and TotallyDisconnectedSpace; Brouwer's characterization of the Cantor set is not yet tied"}
Let $X$ be a nonempty compact metric space with $\operatorname{ind} X \le 0$ and no isolated points. Then $X$ is homeomorphic to the Cantor set.
:::

::: proof
Step 1. Let $K \subseteq X$ be a nonempty clopen set and $\varepsilon > 0$. Then $K$ is the union of finitely many disjoint nonempty clopen sets of diameter less than $\varepsilon$. For each $x \in K$ choose a clopen $U_x$ with $x \in U_x \subseteq K \cap B(x, \varepsilon/3)$; it has diameter less than $\varepsilon$. The set $K$ is closed in the compact $X$, so it is compact, and finitely many of these sets, $U_1, \dots, U_r$, cover it. The sets $U_i \setminus (U_1 \cup \dots \cup U_{i-1})$ are clopen and disjoint, and the nonempty ones do the work.

Step 2. Let $K \subseteq X$ be a nonempty clopen set and $N \ge 1$. Then $K$ is the union of $N$ disjoint nonempty clopen sets. We use induction on $N$, and $N = 1$ is clear. Given $N$ such pieces, take one of them, $P$. It is open in $X$, so it is not a single point, since $X$ has no isolated points. Take $p \ne q$ in $P$, and a clopen $U$ with $p \in U \subseteq P \setminus \{ q \}$. Then $U$ and $P \setminus U$ are nonempty and clopen, and they replace $P$.

Step 3. Let $K_1, \dots, K_s$ be nonempty clopen sets and $\varepsilon > 0$. Then there is an $m \ge 1$ such that each $K_j$ is the union of exactly $2^m$ disjoint nonempty clopen sets of diameter less than $\varepsilon$. By Step 1, $K_j$ is the union of $r_j$ such sets. Choose $m \ge 1$ with $2^m \ge r_j$ for each $j$. Split one of the $r_j$ pieces of $K_j$ into $2^m - r_j + 1$ pieces by Step 2. The new pieces lie in the old one, so their diameters are less than $\varepsilon$, and $K_j$ now has $2^m$ pieces.

Step 4. We build integers $0 = L_0 < L_1 < L_2 < \dots$ and, for each word $w$ of length $L_k$, a nonempty clopen set $P_w$. The sets $P_w$ with $w$ of length $L_k$ are disjoint and cover $X$, they have diameter less than $2^{-k}$ for $k \ge 1$, and $P_{wv} \subseteq P_w$. Start with $P_{\varnothing} = X$ for the empty word. Given level $k$, apply Step 3 to the sets $P_w$ with $\varepsilon = 2^{-(k+1)}$. It gives $m \ge 1$, and we label the $2^m$ pieces of $P_w$ as $P_{wv}$ with $v$ of length $m$. Put $L_{k+1} = L_k + m$.

Step 5. For $a \in \{ 0, 1 \}^{\mathbb{N}}$ write $a | L$ for the word $a_0 \cdots a_{L-1}$. The sets $P_{a | L_k}$ are closed, nonempty and nested, so their intersection is not empty (@thm:tcpt-fip). Their diameters tend to $0$, so the intersection is a single point, which we call $f(a)$. If $a$ and $b$ agree on the first $L_k$ coordinates, then $f(a)$ and $f(b)$ lie in $P_{a | L_k}$, so $d(f(a), f(b)) < 2^{-k}$. So $f$ is continuous.

If $a \ne b$, they differ at some coordinate below some $L_k$. Then $P_{a | L_k}$ and $P_{b | L_k}$ are disjoint, so $f(a) \ne f(b)$. Let $x \in X$. At each level, exactly one piece contains $x$. The piece at level $k + 1$ lies in some piece $P_w$ at level $k$, and that piece contains $x$. So these pieces are $P_{a | L_k}$ for one sequence $a$, and $f(a) = x$. So $f$ is a continuous bijection from the compact space $\{ 0, 1 \}^{\mathbb{N}}$ onto the Hausdorff space $X$, so it is a homeomorphism. With @thm:tych-cantor-cube, $X$ is homeomorphic to $C$.
:::

For compact metric spaces, $\operatorname{ind} X \le 0$ is equivalent to being [[totally-disconnected|totally disconnected]] (@def:mcon-totally-disconnected), by @exr:indd-compact-zero. So Brouwer's theorem also characterizes $C$ as the nonempty compact metric space that is totally disconnected and has no isolated points. Without compactness the two properties differ, as the next example shows.

## Erdős space

Let $\ell^2$ be the Hilbert space of the real sequences $x = (x_1, x_2, \dots)$ with $\lVert x \rVert^2 = \sum_i x_i^2 < \infty$ (@def:ms-sequence-spaces). We write $e_k$ for the sequence with $1$ at place $k$ and $0$ elsewhere, and $\langle x, y \rangle = \sum_i x_i y_i$.

::: definition def:indd-erdos-space (Erdős space) {lean="none: Mathlib has lp for the space of square-summable sequences; Erdős space is not yet tied"}
**Erdős space** is the subspace $E$ of $\ell^2$ of the sequences whose coordinates are all rational.
:::

Erdős proved that $E$ is not zero-dimensional [@erdos1940]. Hurewicz and Wallman give the proof below [@hurewicz1941, Chapter II, Example II 11; Chapter III, Example III 5]. For each $x \in E$ the translation $y \mapsto y + x$ maps $E$ onto $E$ and is an isometry. So all points of $E$ look the same.

::: proposition prop:indd-erdos (Erdős space) {lean="none: Mathlib has TotallyDisconnectedSpace and lp; Erdős space is not yet tied"}
Erdős space $E$ is totally disconnected, and $\operatorname{ind} E = 1$.
:::

::: proof
Each coordinate map $x \mapsto x_i$ is continuous on $\ell^2$, since $\lvert x_i - y_i \rvert \le \lVert x - y \rVert$.

Totally disconnected. Let $x \ne y$ in $E$. They differ at some place $i$, say $x_i < y_i$. Choose an irrational $t$ with $x_i < t < y_i$. The set $\{ z \in E : z_i < t \}$ is open in $E$, and it equals $\{ z \in E : z_i \le t \}$, which is closed, since no point of $E$ has $z_i = t$. It contains $x$ and not $y$. So no connected subset of $E$ contains both $x$ and $y$, and each component of $E$ is a point.

$\operatorname{ind} E \le 1$. Let $x \in E$ and $\varepsilon > 0$. The open ball $B(x, r) \cap E$ with $0 < r < \varepsilon$ has its boundary in $E$ inside the sphere $\{ z \in E : \lVert z - x \rVert = r \}$. The translation by $-x$ maps this set onto $S = \{ z \in E : \lVert z \rVert = r \}$. So it suffices to show $\operatorname{ind} S \le 0$.

Let $y \in S$ and $\rho > 0$. Choose $\eta > 0$ with $2(\eta^2 + r \eta) < \rho^2$, then $N$ with $\sum_{i > N} y_i^2 < \eta^2$, and then $\delta > 0$ with $2(\eta^2 + r \eta + r \delta \sqrt{N}) < \rho^2$. Let $z \in S$ with $\lvert z_i - y_i \rvert < \delta$ for $i \le N$. By the Cauchy-Schwarz inequality, $\sum_{i \le N} \lvert y_i \rvert \le \sqrt{N} r$ and $\lvert \sum_{i > N} z_i y_i \rvert \le r \eta$. So
$$ \begin{aligned} \langle z, y \rangle &= \sum_{i \le N} y_i^2 + \sum_{i \le N} (z_i - y_i) y_i + \sum_{i > N} z_i y_i \\ &\ge r^2 - \eta^2 - \delta \sqrt{N} r - r \eta , \end{aligned} $$
and $\lVert z - y \rVert^2 = 2 r^2 - 2 \langle z, y \rangle \le 2(\eta^2 + r \eta + r \delta \sqrt{N}) < \rho^2$. Now choose irrational numbers $t_i, s_i$ with $y_i - \delta < t_i < y_i < s_i < y_i + \delta$ for $i \le N$, and let $Q = \{ z \in S : t_i < z_i < s_i \text{ for } i \le N \}$. Then $y \in Q \subseteq B(y, \rho)$, and $Q$ is open in $S$. Its closure in $S$ lies in $\{ z \in S : t_i \le z_i \le s_i \text{ for } i \le N \}$, which equals $Q$, since the coordinates of $z$ are rational. So $Q$ is clopen in $S$, and $\operatorname{ind} S \le 0$.

$\operatorname{ind} E \ge 1$. We show that no clopen set $U$ of $E$ has $0 \in U \subseteq \{ z : \lVert z \rVert < 1 \}$. Suppose that $U$ is one. We build rational numbers $a_1, a_2, \dots$ such that the points $p^k = (a_1, \dots, a_k, 0, 0, \dots)$ lie in $U$ and $p^k + \frac1k e_k \notin U$; put $p^0 = 0$. Given $p^{k-1} \in U$, consider $q_j = p^{k-1} + \frac{j}{k} e_k$ for $j = 0, 1, \dots, k$. Then $q_0 \in U$, and $\lVert q_k \rVert \ge 1$, so $q_k \notin U$. Let $j$ be the least index with $q_{j+1} \notin U$, and put $a_k = j/k$. Then $p^k = q_j \in U$ and $p^k + \frac1k e_k = q_{j+1} \notin U$.

Each $p^k$ lies in $U$, so $\sum_{i \le k} a_i^2 = \lVert p^k \rVert^2 < 1$ for each $k$. So $a = (a_1, a_2, \dots)$ lies in $\ell^2$, and in $E$. Since $\lVert a - p^k \rVert^2 = \sum_{i > k} a_i^2 \to 0$, we get $p^k \to a$, and $a \in U$ because $U$ is closed in $E$. But also $p^k + \frac1k e_k \to a$, and these points lie in $E \setminus U$, which is closed in $E$. So $a \notin U$. This is false. So $\operatorname{ind} E \ne 0$, and $E \ne \varnothing$, so $\operatorname{ind} E = 1$.
:::

The proof shows more: by translations and by scaling with rational factors, each nonempty clopen set of $E$ is unbounded (@exr:indd-erdos-clopen). The space $E$ is also homeomorphic to $E \times E$ (@exr:indd-erdos-square).

::: check chk:indd-zero-dimensional
1. Write down the cylinder sets of $\{ 0, 1 \}^{\mathbb{N}}$ of length $2$, and the intervals of $C$ that $h$ gives for them.
2. Why does Brouwer's theorem fail for the space $\{ 0 \} \cup \{ 1/n : n \ge 1 \}$?
3. In the proof that $\operatorname{ind} E \ge 1$, why does some $j < k$ have $q_{j+1} \notin U$?
:::
