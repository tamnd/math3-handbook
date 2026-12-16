---
title: Solutions
---

## Check yourself

::: answer chk:tsp-axioms
1. No. The union $\{a\} \cup \{b\} = \{a, b\}$ is not in the family.
2. No. Its complement, the set of odd numbers, is infinite.
3. Let $d$ be a metric on $\{0, 1\}$ and $r = d(0, 1)$. Then $B(0, r) = \{0\}$ is open for $d$. In the Sierpiński space the only open set that contains $0$ is $\{0, 1\}$.
:::

::: answer chk:tsp-closed
1. The closed sets are $\varnothing$, $\{0\}$ and $\{0, 1\}$. For $\{1\}$ the closure is $\{0, 1\}$, the interior is $\{1\}$ and the boundary is $\{0\}$. For $\{0\}$ the closure is $\{0\}$, the interior is $\varnothing$ and the boundary is $\{0\}$.
2. By the complement rule, $X \setminus \operatorname{int} A = \overline{X \setminus A}$. So $\partial A = \overline{A} \cap (X \setminus \operatorname{int} A) = \overline{A} \cap \overline{X \setminus A}$, an intersection of two closed sets.
3. Take $A = \mathbb{Q}$. Then $\operatorname{int} A = \varnothing$, so $\overline{\operatorname{int} A} = \varnothing$, and $\overline{A} = \mathbb{R}$.
:::

::: answer chk:tsp-neighbourhoods
1. The set $[0, 1]$ is a neighbourhood of $1/2$, since $(0, 1) \subseteq [0, 1]$. It is not a neighbourhood of $1$, since each open interval about $1$ has points above $1$. The set $\mathbb{Q}$ is not a neighbourhood of $0$, since each open interval about $0$ has irrational points.
2. The only neighbourhood of $0$ is $\{0, 1\}$, so the sequence converges to $0$. The set $\{1\}$ is a neighbourhood of $1$ that misses each term $0$, so $1$ is not a limit.
3. Since $\{x\}$ is a neighbourhood of $x$, a sequence converges to $x$ exactly when $x_n = x$ for all large $n$.
:::

::: answer chk:tsp-bases
1. Yes. If $U$ is open and $x \in U$, then some $(x - r, x + r)$ lies in $U$, and we can take $r < 1/2$. Use part 2 of @thm:tsp-basis-criterion.
2. No: $[0, 1] \cap [1, 2] = \{1\}$ contains no interval $[a, b]$ with $a < b$, so property 2 fails. With $a \le b$ the family contains the sets $[a, a] = \{a\}$. It is a basis, and it generates the discrete topology.
3. The complement $(-\infty, a) \cup [b, \infty)$ is the union of the sets $[a - n, a)$ and $[b, b + n)$ for $n \ge 1$.
:::

::: answer chk:tsp-subbases
1. A finite intersection of rays $(a, \infty)$ is again such a ray, or $\mathbb{R}$. A union of rays $(a_i, \infty)$ is the ray $(a, \infty)$ with $a = \inf a_i$, or $\mathbb{R}$. So the open sets are $\varnothing$, $\mathbb{R}$ and the rays $(a, \infty)$. For the closed rays, $[a, \infty) \cap (-\infty, a] = \{a\}$, so each point is open and the topology is discrete.
2. Yes. Its complement is the set of $0$ and the successor ordinals. Each of these is isolated, so the complement is a union of open sets.
3. It converges to $(1/2, 1)$. No point $(1/2, t)$ lies above $(1/2, 1)$, so each open set about $(1/2, 1)$ contains the points from $(1/2, 1)$ to some $q$ with $q_1 > 1/2$. When $1/2 + 1/n < q_1$, the point $(1/2 + 1/n, 0)$ lies between them.
:::

::: answer chk:tsp-link-n2
1. Yes. For $(a, b)$ with $a > 0$, each point $(x, y)$ of the ball $B((a, b), a)$ has $|x - a| < a$, so $x > 0$. About $(1, 5)$ take the ball of radius $1$.
2. Yes. A ball $B(x, r)$ inside an open set $U$ contains the ball $B(x, \min(r, 1/2))$, so part 2 of @thm:tsp-basis-criterion applies.
:::

## Exercises

::: solution exr:tsp-five-families
1. Yes. A union of rays $(a_i, \infty)$ is $(\inf a_i, \infty)$ or $\mathbb{R}$, and the intersection of two rays is the smaller one.
2. No. The union of the rays $[1/n, \infty)$ is $(0, \infty)$, which is not in the family.
3. Yes. Unions of nonempty members and intersections of two members contain $0$.
4. No. The union of the sets $\{n\}$ for $n \ge 1$ is $\mathbb{N} \setminus \{0\}$, which is neither finite nor $\mathbb{N}$.
5. Yes. If each set of a family is closed under $n \mapsto -n$, so are its unions and intersections.
:::

::: solution exr:tsp-two-points
There are four: $\{\varnothing, X\}$, $\{\varnothing, \{a\}, X\}$, $\{\varnothing, \{b\}, X\}$ and the discrete topology. For a metric $d$ with $r = d(a, b)$, the balls $B(a, r) = \{a\}$ and $B(b, r) = \{b\}$ are open. So each metric gives the discrete topology, and only the discrete topology is metrizable.
:::

::: solution exr:tsp-cofinite-closure
The closed sets are $\mathbb{Z}$ and the finite sets, and each nonempty open set is infinite with a finite complement. The even numbers are infinite, so their closure is $\mathbb{Z}$. Their interior is $\varnothing$, since the odd numbers are infinite, and the boundary is $\mathbb{Z}$. The set $\{0, 1, 2\}$ is closed, its interior is $\varnothing$, and its boundary is $\{0, 1, 2\}$. The set $\mathbb{Z} \setminus \{0\}$ is open and infinite, so its closure is $\mathbb{Z}$ and its boundary is $\{0\}$.
:::

::: solution exr:tsp-order-nat
1. $\{0\} = (\leftarrow, 1)$ and $\{n\} = (n - 1, n + 1)$ for $n \ge 1$.
2. The same sets show that each $\{n\}$ is open. No point lies above $\omega$, so the basis sets that contain $\omega$ are $[0, \omega]$ and the rays $(a, \to) = (a, \omega]$. Each of them contains all $n > a$. So $\{\omega\}$ is not open, and $n \to \omega$.
:::

::: solution exr:tsp-closure-union
1. By @prop:tsp-closure-limit-points, $x \notin \overline{A} \cup \overline{B}$ exactly when there are open sets $U \ni x$ missing $A$ and $V \ni x$ missing $B$. Then $U \cap V$ is an open set about $x$ that misses $A \cup B$. Conversely, an open set about $x$ that misses $A \cup B$ misses $A$ and $B$.
2. Each $A_i$ lies in the union, so $\overline{A_i}$ lies in its closure. In $\mathbb{R}$ the sets $\{1/n\}$ are closed, and the closure of their union contains $0$.
3. $A \cap B$ lies in $\overline{A}$ and in $\overline{B}$, which are closed. For $A = \mathbb{Q}$ and $B = \mathbb{R} \setminus \mathbb{Q}$, the left side is $\varnothing$ and the right side is $\mathbb{R}$.
:::

::: solution exr:tsp-cofinite-sequences
1. A neighbourhood $N$ of $x$ contains an open set with a finite complement $F$. Each value in $F$ occurs only finitely often, so $x_n \notin F$ for all large $n$, and then $x_n \in N$.
2. The only limit is $0$. Let $N$ be a neighbourhood of $0$, with an open subset whose complement $F$ is finite and misses $0$. The terms $1, 2, 3, \dots$ occur once each, so from some point on each term is $0$ or lies outside $F$. For $x \ne 0$ the open set $\mathbb{N} \setminus \{0\}$ about $x$ misses infinitely many terms.
:::

::: solution exr:tsp-product-order
1. The sets $X$ and $Y$ are unions of basis sets, so the products cover $X \times Y$. If $(x, y) \in (B_1 \times C_1) \cap (B_2 \times C_2)$, choose $B_3 \ni x$ in $B_1 \cap B_2$ and $C_3 \ni y$ in $C_1 \cap C_2$. Then $(x, y) \in B_3 \times C_3 \subseteq (B_1 \times C_1) \cap (B_2 \times C_2)$.
2. The products are the open boxes $(a, b) \times (c, d)$. Each disc about a point contains a box about it, and each box contains a disc. By @prop:tsp-finer-bases the two bases give the same topology.
:::

::: solution exr:tsp-sorgenfrey
1. The complement of $[a, b)$ is open by @chk:tsp-bases. So $(-\infty, 0)$, the complement of the open set $[0, \infty)$, is open, and the two sets are disjoint and cover $\mathbb{R}$.
2. A neighbourhood of $0$ contains some $[0, \varepsilon)$, and $1/n$ lies in it for $n > 1/\varepsilon$. The topology of $\mathbb{R}_{\ell}$ is finer than the standard one, so a limit in $\mathbb{R}_{\ell}$ is a limit in $\mathbb{R}$, and only $0$ is possible. But $[0, 1)$ is an open set about $0$ that contains no $-1/n$.
:::

::: solution exr:tsp-minimal-basis
Let $\mathcal{B}$ be a basis. Since $U_x$ is open and contains $x$, there is a $B \in \mathcal{B}$ with $x \in B \subseteq U_x$. The open set $B$ contains $x$, so $U_x \subseteq B$, and $B = U_x$. The sets $U_x$ form a basis by @thm:tsp-basis-criterion, since each open $U \ni x$ contains $U_x$.
:::

::: solution exr:tsp-interior-axioms
The open sets must be the sets $U$ with $i(U) = U$, so there is at most one topology. These sets form a topology. First, $i(X) = X$, and $i(\varnothing) \subseteq \varnothing$. The rule for $A \cap B$ gives the intersection of two of them. The rule also shows that $A \subseteq B$ implies $i(A) = i(A \cap B) = i(A) \cap i(B) \subseteq i(B)$. If $i(U_j) = U_j$ for each $j$ and $U = \bigcup_j U_j$, then $U_j = i(U_j) \subseteq i(U)$, so $U \subseteq i(U) \subseteq U$.

The interior of $A$ in this topology is $i(A)$. The set $i(A)$ is open, since $i(i(A)) = i(A)$, and it lies in $A$. If $U = i(U)$ lies in $A$, then $U = i(U) \subseteq i(A)$. So $i(A)$ is the largest open set inside $A$.
:::

::: solution exr:tsp-seven
1. The proof of @thm:tsp-fourteen gives $cicU = cU$ for open $U$. With $U = iB$ this is $cici = ci$. For a closed set $F$, $iF \subseteq F$ gives $ciF \subseteq F$ and $iciF \subseteq iF$. Also $iF \subseteq ciF$ gives $iF \subseteq iciF$. So $iciF = iF$, and with $F = cB$ this is $icic = ic$.
2. Since $ii = i$ and $cc = c$, a word in $i$ and $c$ shortens to an alternating word. By part 1, an alternating word with four or more letters shortens further. The alternating words with at most three letters are the seven of the list.
3. The sets are $A$, $iA = (0, 1) \cup (1, 2)$, $cA = [0, 2] \cup \{3\} \cup [4, 5]$, $icA = (0, 2) \cup (4, 5)$, $ciA = [0, 2]$, $iciA = (0, 2)$ and $cicA = [0, 2] \cup [4, 5]$. Look at which of the points $0$, $1$, $3$, $9/2$ and $4 + \sqrt{2}/2$ each set contains. The seven patterns are 00110, 00000, 11111, 01011, 11000, 01000 and 11011, all different.
:::

::: solution exr:tsp-fourteen-distinct
The orbit of $A$ under closure and complement is closed under $i = kck$. So it contains the seven sets of @exr:tsp-seven and their complements. The seven sets differ and each contains $1/2$. Their complements differ and do not contain $1/2$, so these are 14 different sets. By @thm:tsp-fourteen there are no more.
:::

::: hint exr:tsp-kuratowski-paper
For part 1, if $A \subseteq B$ then $c(B) = c(A \cup B) = c(A) \cup c(B)$. Then $A \subseteq (A \setminus B) \cup B$ gives $c(A) \subseteq c(A \setminus B) \cup c(B)$.
:::

::: hint exr:tsp-hausdorff-axioms
For part 1, let $x \in U_y \cap U_z$. Axiom (C) gives neighbourhoods of $x$ inside $U_y$ and inside $U_z$, and (B) gives a third one inside both. For part 2, each $U_x$ is a basis set, so it is open. Conversely, an open set about $x$ contains a basis set $U_y \ni x$, and (C) gives a $U_x \subseteq U_y$. For part 3 try the indiscrete topology on two points.
:::

::: solution exr:tsp-count-compute
1. The program prints 1, 1, 4, 29, 355, 6942 and 209 527.
2. The rule $y \in U_x$ defines a preorder: it is reflexive, and transitive by the second rule for the sets $U_x$. It is antisymmetric exactly when the sets $U_x$ differ. The counts are 1, 1, 3, 19, 219, 4231 and 130 023 for $n = 0, \dots, 6$.
3. The largest orbit has $2n$ sets for $1 \le n \le 6$.
4. One answer has $U_0 = \{0, \dots, 6\}$, $U_1 = \{1, 2\}$, $U_2 = \{2\}$, $U_3 = \{3, 4\}$, $U_4 = \{4\}$, $U_5 = U_6 = \{5, 6\}$, and the set $A = \{2, 3, 5\}$.
:::

::: solution exr:tsp-lean
Mathlib has both facts:

```lean
example {X : Type*} [TopologicalSpace X] (s : Set X) :
    IsOpen s ↔ ∀ x ∈ s, s ∈ nhds x :=
  isOpen_iff_mem_nhds

example {X : Type*} [TopologicalSpace X] (s t : Set X) :
    closure (s ∪ t) = closure s ∪ closure t :=
  closure_union
```
:::
