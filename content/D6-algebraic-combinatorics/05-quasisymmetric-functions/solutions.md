---
title: Solutions
---

## Check yourself

::: answer chk:qsym-opening
1. The fillings $(a, b, c)$ with the sum $3$ are $(0, 0, 3)$, $(0, 1, 2)$ and $(1, 1, 1)$ with $b \le c$, and $(0, 2, 1)$ and $(0, 3, 0)$ with $c < b$. This agrees with the counts $3$ and $2$ for $n = 3$.
2. The series $1/((1 - q)(1 - q^2)(1 - q^3))$ starts with $1, 1, 2, 3, 4$. Multiply by $1 + q$ to get $1, 2, 3, 5, 7$.
3. The fillings form the chain $a \le b \le c$, so the generating function is $1/((1 - q)(1 - q^2)(1 - q^3))$.
:::

::: answer chk:qsym-ring
1. $m_{31} = M_{31} + M_{13}$ and $m_{22} = M_{22}$.
2. The compositions $\beta$ with $2 \in D(\beta)$: these are $(2, 2)$, $(1, 1, 2)$, $(2, 1, 1)$ and $(1, 1, 1, 1)$. So $F_{22} = M_{22} + M_{112} + M_{211} + M_{1111}$.
3. With one place, $\rho(1) = \tau(1) = 1$ gives $(2)$. With two places, $\rho(1) = 1, \tau(1) = 2$ and $\rho(1) = 2, \tau(1) = 1$ give $(1, 1)$ twice. So $M_1 M_1 = M_2 + 2 M_{11}$.
:::

::: answer chk:qsym-p-partitions
1. The word is $231$ with the descent set $\{2\}$, so $K_{P, \theta} = F_{3, \{2\}}$.
2. Both orders are linear extensions, so $\mathcal{L}(P, \theta) = \{12, 21\}$ and $h_1^2 = F_{2, \varnothing} + F_{2, \{1\}}$.
3. Sort by the values: $a, c, b$. This gives $w = 321$ and $i = (2, 3, 5)$. The steps are strict at $\operatorname{Des}(w) = \{1, 2\}$.
:::

::: answer chk:qsym-shuffle
1. The shuffles are $123$, $132$ and $312$, with the descent sets $\varnothing$, $\{2\}$ and $\{1\}$. So $F_{2, \varnothing} F_{1, \varnothing} = F_{3, \varnothing} + F_{3, \{2\}} + F_{3, \{1\}}$.
2. $F_{11} = F_{2, \{1\}}$ and $F_1 = F_{1, \varnothing}$, so $F_{11} F_1 = F_{12} + F_{21} + F_{111}$.
3. The shuffles are $2143$, $2413$, $2431$, $4213$, $4231$ and $4321$. Their descent sets are $\{1, 3\}$, $\{2\}$, $\{2, 3\}$, $\{1, 2\}$, $\{1, 3\}$ and $\{1, 2, 3\}$. The set $\{1, 3\}$ occurs twice.
:::

::: answer chk:qsym-schur
1. The tableaux $1\,2\,3 \mid 4$, $1\,2\,4 \mid 3$ and $1\,3\,4 \mid 2$ have the descent sets $\{3\}$, $\{2\}$ and $\{1\}$. So $s_{31} = F_{31} + F_{22} + F_{13}$.
2. The two entries $1$ get $1, 2$. The entries $2$ in the cells $(2, 1)$ and $(1, 3)$ get $3, 4$ from left to right, and the entry $3$ gets $5$. The result $1\,2\,4 \mid 3\,5$ has the descent set $\{2, 4\}$.
3. $D((2, 2)) = \{2\}$, and only $1\,2\,4 \mid 3$ has its descent set in $\{2\}$. So $K_{31, (2, 2)} = 1$.
:::

::: answer chk:qsym-major-index
1. $e_n = F_{n, \{1, \dots, n - 1\}}$ gives $q^{\binom{n}{2}}/(q)_n$, and $h_n = F_{n, \varnothing}$ gives $1/(q)_n$.
2. The tableaux $1\,2 \mid 3\,4$ and $1\,3 \mid 2\,4$ have $\operatorname{maj} = 2$ and $4$. The hooks are $3, 2, 2, 1$ and $n(\lambda) = 2$, so @eq:qsym-major-hook gives $q^2 [4]/[2] = q^2 + q^4$.
3. The words $312$ and $321$ have $\operatorname{comaj} = 2$ and $3$. So the sum is $(q^2 + q^3)/(q)_3$.
:::

::: answer chk:qsym-ribbons
1. The top row has three cells and the bottom row one cell, below the first cell. This is the shape $(3, 1)$ with $\mu = \varnothing$.
2. Both sums run over $\alpha$ itself and $(3)$. So $r_{12} = r_{21} = h_{21} - h_3$.
3. Only $1\,2 \mid 3$ has the descent set $\{2\}$, so $r_{21} = s_{21}$.
:::

::: answer chk:qsym-chromatic
1. $X_G = 2 m_{11} = 2 e_2$. Part 1 gives $p_{11} - p_2$. Each of the two orientations is a chain with a strict labeling, so $X_G = 2 F_{2, \{1\}}$.
2. Six of the eight orientations are acyclic, and each of them is a chain. Each gives $F_{3, \{1, 2\}} = e_3$, so $X_G = 6 e_3$.
3. Yes. Take $a <_P c$ and a third element $b$ that is comparable with neither. Then $\operatorname{inc}(P)$ has the edges $ab$ and $bc$. A poset with three elements is $(\mathbf{3} + \mathbf{1})$-free.
:::

## Exercises

::: solution exr:qsym-f-in-m
By part 2 of @prop:qsym-bases, $F_{21} = M_{21} + M_{111}$ and $F_{12} = M_{12} + M_{111}$. By part 3, $M_{21} = F_{21} - F_{111}$.
:::

::: solution exr:qsym-m1-m11
With two places, $\tau$ is the identity and $\rho(1) \in \{1, 2\}$. This gives $(2, 1)$ and $(1, 2)$. With three places, $\rho(1)$ is any of the three places, and $\tau$ takes the other two. This gives $(1, 1, 1)$ three times. So

$$ M_1 M_{11} = M_{21} + M_{12} + 3 M_{111} = F_{21} + F_{12} + F_{111} , $$

by part 3 of @prop:qsym-bases. For the check take $u = 3$ and $v = 21$. The shuffles $321$, $231$ and $213$ have the descent sets $\{1, 2\}$, $\{2\}$ and $\{1\}$, which gives the same sum.
:::

::: solution exr:qsym-not-symmetric
$M_{12} = \sum_{i < j} x_i x_j^2$ contains $x_1 x_2^2$ but not $x_1^2 x_2$. The exchange of $x_1$ and $x_2$ maps one monomial to the other, so $M_{12}$ is not symmetric. The sum $M_{12} + M_{21}$ contains every $x_i x_j^2$ with $i \ne j$ once, so it is $m_{21}$.
:::

::: solution exr:qsym-descents-221
The five tableaux and their descent sets are

$$ \begin{aligned} & 1\,2 \mid 3\,4 \mid 5 : \{2, 4\} , \quad 1\,2 \mid 3\,5 \mid 4 : \{2, 3\} , \quad 1\,3 \mid 2\,4 \mid 5 : \{1, 3, 4\} , \\ & 1\,3 \mid 2\,5 \mid 4 : \{1, 3\} , \quad 1\,4 \mid 2\,5 \mid 3 : \{1, 2, 4\} . \end{aligned} $$

So $s_{221} = F_{212} + F_{221} + F_{1211} + F_{122} + F_{1121}$. Here $D((2, 2, 1)) = \{2, 4\}$, and only the first tableau has its descent set in $\{2, 4\}$. So $K_{221, 221} = 1$. The package confirms the expansion.
:::

::: solution exr:qsym-ribbon-121
$D(121) = \{1, 3\}$. The compositions $\beta$ with $D(\beta) \subseteq \{1, 3\}$ are $(1, 2, 1)$, $(1, 3)$, $(3, 1)$ and $(4)$. Part 2 of @prop:qsym-ribbon gives

$$ r_{121} = h_{121} - h_{13} - h_{31} + h_4 = h_{211} - 2 h_{31} + h_4 . $$

The coefficient of $x_1 x_2 x_3 x_4$ in $h_\mu$ is $4!/(\mu_1! \mu_2! \cdots)$. This gives $12 - 2 \cdot 4 + 1 = 5$. By part 5 there are five permutations, namely $2143$, $3142$, $3241$, $4132$ and $4231$.
:::

::: solution exr:qsym-chain-antichain
A chain has one linear extension. Its word lists the labels from the bottom up, and $K_{P, \theta} = F_{n, \operatorname{Des}(w)}$, as in @sec:qsym-p-partitions. An antichain has no relations. So every order is a linear extension, and $\mathcal{L}(P, \theta) = S_n$. Every map $P \to \{1, 2, \dots\}$ is a P-partition, so $K_{P, \theta} = (x_1 + x_2 + \cdots)^n = h_1^n$. This gives @eq:qsym-h1n again.
:::

::: solution exr:qsym-square
Let the vertices be $1, 2, 3, 4$ around the cycle. A color can occur only on an opposite pair $\{1, 3\}$ or $\{2, 4\}$. Count the colorings with a given weight. For $m_{1111}$ there are $24$. For $m_{211}$, choose the pair for the color $1$ in $2$ ways and place $2, 3$ in $2$ ways, so $4$. For $m_{22}$ there are $2$, and there are none for $m_{31}$ and $m_4$. Now $e_{22} = m_{22} + 2 m_{211} + 6 m_{1111}$ and $e_4 = m_{1111}$. So

$$ X_G = 24 m_{1111} + 4 m_{211} + 2 m_{22} = 2 e_{22} + 12 e_4 . $$

The package confirms this. The coefficient of $m_{1111}$ is $24 = 4!$, as part 3 says.
:::

::: solution exr:qsym-chromatic-polynomial
The monomial $\prod_v x_{\kappa(v)}$ becomes $1$ if all colors are at most $m$, and $0$ otherwise. Only finitely many monomials in $x_1, \dots, x_m$ have the degree $n$, so the sum is finite. Hence the value counts the proper colorings with the colors $1, \dots, m$. The same substitution sends $p_k$ to $m$, so $p_\lambda$ goes to $m^{\ell(\lambda)}$. By @eq:qsym-chromatic-p the count is $\sum_{S \subseteq E} (-1)^{\lvert S \rvert} m^{\ell(\lambda(S))}$, a polynomial in $m$. This is the chromatic polynomial of $G$. For the path $X_G = e_{21} + 3 e_3$, and $e_k$ goes to $\binom{m}{k}$. So the count is $m \binom{m}{2} + 3 \binom{m}{3} = m (m - 1)^2$.
:::

::: solution exr:qsym-disjoint-union
A map on the union is a proper coloring exactly when its two restrictions are proper colorings. Conversely, two proper colorings of $G$ and $H$ give one of $G \sqcup H$. The monomial of the pair is the product of the two monomials. So $X_{G \sqcup H} = X_G X_H$. For example, two disjoint edges give $(2 e_2)^2 = 4 e_{22}$.
:::

::: solution exr:qsym-hooks
The entry $1$ lies in the cell $(1, 1)$. A standard tableau of the hook is fixed by the set $S \subseteq \{2, \dots, n\}$ of the $b$ entries below this cell. Each such set is possible, since the column and the first row must increase. If $j + 1 \in S$, then $j$ lies in a higher row, because it is in the first row or higher in the column. If $j + 1 \notin S$, then $j + 1$ lies in the first row. So $\operatorname{Des}(T) = \{s - 1 : s \in S\}$. This set runs once through all $b$-subsets $B$ of $\{1, \dots, n - 1\}$. Hence the sum is $\sum_B q^{\sum B} = q^{b(b+1)/2} \binom{n-1}{b}_q$.

In @eq:qsym-major-hook, $n(\lambda) = 1 + \dots + b = b(b+1)/2$. The hook lengths are $n$ at $(1, 1)$, $a - 1, \dots, 1$ in the row and $b, \dots, 1$ in the column. So the right side is $q^{b(b+1)/2} [n]!/([n] [a-1]! [b]!)$, the same value. The package gives $q^3 (1 + q + 2 q^2 + q^3 + q^4)$ for $(3, 1, 1)$.
:::

::: solution exr:qsym-trees-compute
The test `TestTrees` in `examples/D6/quasi/quasi_test.go` does the check. It builds the trees with $n \le 9$ vertices, one for each isomorphism class. It adds a leaf to each tree with $n - 1$ vertices in all ways, and it keeps one tree for each canonical code. The code is the nested list of the subtrees seen from a center of the tree. The test also checks the counts $1, 1, 1, 2, 3, 6, 11, 23, 47$ for $n = 1, \dots, 9$. For each tree it computes the right side of @eq:qsym-chromatic-p, and it finds no two equal expansions.

This suffices. By @prop:symf-power-expansions, the $p_\lambda$ with $\lambda \vdash n$ are a basis of $\Lambda_{\mathbb{Q}}^n$. So two symmetric functions are equal exactly when their coefficients in this basis agree. For a tree, $(V, S)$ is a forest with $n - \lvert S \rvert$ components. So the coefficient of $p_\lambda$ in $X_T$ is $(-1)^{n - \ell(\lambda)}$ times the number of sets $S$ with $\lambda(S) = \lambda$.
:::

::: solution exr:qsym-lean-compositions
Mathlib has the type `Composition n` and the theorem `composition_card`, which gives the number of its elements. We restate it with our name. For $n = 0$ the subtraction in $\mathbb{N}$ gives $2^0 = 1$, the empty composition. For $n = 4$ we chain the theorem with `rfl`, which evaluates $2^{4-1}$ to $8$.

```lean
import Mathlib.Combinatorics.Enumerative.Composition

theorem d6_qsym_compositions (n : ℕ) : Fintype.card (Composition n) = 2 ^ (n - 1) :=
  composition_card n

example : Fintype.card (Composition 4) = 8 :=
  (d6_qsym_compositions 4).trans rfl
```
:::

::: solution exr:qsym-reverse-plane
Let $P$ be the set of cells of $\lambda$, with $(i, j) \le (i', j')$ if $i \le i'$ and $j \le j'$. A map $\pi \colon P \to \{0, 1, \dots\}$ is order-preserving exactly when it increases weakly along the rows and the columns. Indeed, for $(i, j) \le (i', j')$ the cell $(i, j')$ lies in $\lambda$, and we go along row $i$ and then down column $j'$. So the reverse plane partitions are the maps of @eq:qsym-p-partition-q for a natural labeling.

Number the cells row by row from the top, each row from left to right. This labeling $\theta$ is natural, since a cell below or to the right comes later. A linear extension $t_1, \dots, t_n$ gives the standard tableau with the entry $j$ in $t_j$, and each standard tableau arises once in this way. Now $j \in \operatorname{Des}(w)$ exactly when the cell of $j + 1$ comes before the cell of $j$ in our order. It cannot lie to the left in the same row, so it lies in a higher row. Hence $\operatorname{comaj}(w) = c(T)$, and @eq:qsym-p-partition-q gives the first formula.

By @eq:ptab-hillman-grassl, $\sum_T q^{c(T)} = (q)_n / \prod_c (1 - q^{h(c)})$. As in step 2 of the proof of @thm:qsym-major-hook, the factors $(1 - q)^n$ cancel, and this is $[n]!/\prod_c [h(c)]$. For $(2, 2)$ the tableau $1\,2 \mid 3\,4$ has $c = 0$. In $1\,3 \mid 2\,4$ the entry $3$ lies above $2$, so $c = 4 - 2 = 2$. The hooks are $3, 2, 2, 1$, and indeed $1 + q^2 = [4]!/([3][2][2])$. The package finds the same two descent sets $\varnothing$ and $\{2\}$.
:::

::: solution exr:qsym-reciprocity
The substitution keeps the monomials in $x_1, \dots, x_m$, so $\Omega_\theta(m) = K_{P, \theta}(1^m)$. Let $1 \le i_1 \le \dots \le i_n \le m$ have strict steps at $D$. Subtract from $i_j$ the number of elements of $D$ below $j$. This is a bijection onto the weak sequences with values in $\{1, \dots, m - \lvert D \rvert\}$. There are $\binom{m - \lvert D \rvert + n - 1}{n}$ of them. If $m \le \lvert D \rvert$, there are no sequences. The binomial coefficient is also $0$, since its top entry lies in $\{0, \dots, n - 1\}$.

So $\Omega_\theta(m) = \sum_{w \in \mathcal{L}(P, \theta)} \binom{m + n - 1 - \lvert \operatorname{Des}(w) \rvert}{n}$, a polynomial in $m$. The labeling $\bar\theta$ has the same linear extensions. Its words are $\bar w_j = n + 1 - w_j$, so $\operatorname{Des}(\bar w)$ is the complement of $\operatorname{Des}(w)$. Hence $\Omega_{\bar\theta}(m) = \sum_w \binom{m + \lvert \operatorname{Des}(w) \rvert}{n}$. For the polynomial $\binom{x}{n} = x(x - 1) \cdots (x - n + 1)/n!$ we have

$$ \binom{n - 1 - x}{n} = \frac{(n - 1 - x)(n - 2 - x) \cdots (-x)}{n!} = (-1)^n \binom{x}{n} . $$

Put $x = m + \lvert \operatorname{Des}(w) \rvert$ and sum over $w$. This gives $\Omega_\theta(-m) = (-1)^n \Omega_{\bar\theta}(m)$.

For $V$ with the natural labeling, $\Omega(m) = \sum_{a=1}^{m} (m - a + 1)^2 = m(m + 1)(2m + 1)/6$. The reversed labeling is strict, and $\Omega(m) = \sum_{a=1}^{m} (m - a)^2 = (m - 1) m (2m - 1)/6$. This is $(-1)^3$ times the first polynomial at $-m$. The package confirms both for $m \le 5$.
:::

::: solution exr:qsym-path
For a set $S$ of edges of $P_n$, the components of $(V, S)$ are segments of the path. Their lengths from left to right form a composition $\alpha \vDash n$, and $\lvert S \rvert = n - \ell(\alpha)$. Each composition occurs once. So @eq:qsym-chromatic-p gives $X_{P_n} = \sum_{\alpha \vDash n} (-1)^{n - \ell(\alpha)} p_\alpha$. Put $Q(z) = \sum_{k \ge 1} (-1)^{k-1} p_k z^k$. Since $(-1)^{n - \ell(\alpha)} = \prod_i (-1)^{\alpha_i - 1}$,

$$ \sum_{n \ge 0} X_{P_n} z^n = \sum_{r \ge 0} Q(z)^r = \frac{1}{1 - Q(z)} . $$

Let $E(z) = \sum_{i \ge 0} e_i z^i$. By @eq:symf-newton, $z E'(z) = \sum_n n e_n z^n = Q(z) E(z)$. So $1/(1 - Q) = E/(E - z E')$. Finally $E - z E' = 1 - \sum_{i \ge 1} (i - 1) e_i z^i$. For $n = 3$ the coefficient is $e_3 + e_1 e_2 + 2 e_3 = e_{21} + 3 e_3$, as in @sec:qsym-chromatic.
:::

::: solution exr:qsym-omega
For each $D \subseteq \{1, \dots, k - 1\}$ there is a permutation $u$ of $\{1, \dots, k\}$ with $\operatorname{Des}(u) = D$. Cut the places $1, \dots, k$ into maximal blocks of consecutive places joined by steps in $D$. Fill the first block with its smallest numbers in decreasing order, the next block with the next numbers, and so on.

Let $F_{k, D}$ and $F_{l, E}$ be given, with $k, l \ge 1$, and let $n = k + l$. Choose $u$ as above, and $v$ with $\operatorname{Des}(v) = E$ on the letters $k + 1, \dots, n$. Let $\bar x = n + 1 - x$ on letters, applied to each letter of a word. It reverses all comparisons, so $\operatorname{Des}(\bar u)$ is the complement of $\operatorname{Des}(u)$. It also maps $\operatorname{Sh}(u, v)$ onto $\operatorname{Sh}(\bar u, \bar v)$. By @eq:qsym-shuffle twice,

$$ \psi(F_{k, D}) \psi(F_{l, E}) = \sum_{w \in \operatorname{Sh}(u, v)} F_{n, \operatorname{Des}(\bar w)} = \psi \Bigl( \sum_{w \in \operatorname{Sh}(u, v)} F_{n, \operatorname{Des}(w)} \Bigr) = \psi(F_{k, D} F_{l, E}) . $$

The case of degree $0$ holds since $\psi(1) = 1$. By additivity $\psi$ is a ring homomorphism.

Let $T \in \operatorname{SYT}(\lambda)$, and let $T'$ be its transpose, of shape $\lambda'$. The rows of $T'$ are the columns of $T$. So $j \in \operatorname{Des}(T')$ exactly when $j + 1$ lies in a column of $T$ to the right of $j$. By @lem:qsym-descent-cells this happens exactly when $j \notin \operatorname{Des}(T)$. Transposition is a bijection $\operatorname{SYT}(\lambda) \to \operatorname{SYT}(\lambda')$. So @eq:qsym-schur gives $\psi(s_\lambda) = s_{\lambda'}$, and this is $\omega(s_\lambda)$ by @thm:schf-omega. The $s_\lambda$ span $\Lambda$, so $\psi = \omega$ on $\Lambda$.
:::

::: solution exr:qsym-sinks
Step 1. Let $\theta$ be a strict labeling of $P$, with $\lvert P \rvert = n$. We show that $\varphi(K_{P, \theta}) = t^{\#\max P}$, where $\max P$ is the set of maximal elements. By @eq:qsym-fundamental-lemma, $\varphi(K_{P, \theta})$ is a sum of $(t - 1)^{n-k}$ over the pairs $(w, k)$ with $0 \le k \le n$, where $w \in \mathcal{L}(P, \theta)$ has $w_1 > \dots > w_k$ and $w_{k+1} < \dots < w_n$. Let $w$ come from $t_1, \dots, t_n$, and put $S = \{t_{k+1}, \dots, t_n\}$.

The set $S$ is an antichain. Indeed, for $k < i < j$ we have $\theta(t_i) < \theta(t_j)$, while $t_i <_P t_j$ would give $\theta(t_i) > \theta(t_j)$. An element above some $s \in S$ would come after $s$, so it would lie in $S$ and be comparable with $s$. Hence $S \subseteq \max P$.

Conversely, let $S \subseteq \max P$ and $k = n - \lvert S \rvert$. List $P \setminus S$ by decreasing labels, and then $S$ by increasing labels. This is a linear extension. If $s <_P t$, then $s \notin S$ and $\theta(s) > \theta(t)$, so $s$ comes first. It is the only pair with this set $S$, because the two monotone runs fix the order. So the pairs correspond to the subsets of $\max P$, and $\varphi(K_{P, \theta}) = \sum_{S} (t - 1)^{\lvert S \rvert} = t^{\#\max P}$.

Step 2. Let $C$ be the disjoint union of chains with $\lambda_1, \lambda_2, \dots$ elements, with a strict labeling. Its P-partitions increase strictly along each chain, so $K_{C, \theta} = e_\lambda$. It has $\ell(\lambda)$ maximal elements, so $\varphi(e_\lambda) = t^{\ell(\lambda)}$.

Step 3. In $P_o$ the maximal elements are the sinks of $o$. By @eq:qsym-chromatic-fund and step 1, $\varphi(X_G) = \sum_o t^{\#\text{sinks of } o}$. By step 2, $\varphi(X_G) = \sum_\lambda c_\lambda t^{\ell(\lambda)}$. Compare the coefficients of $t^j$.

For the claw, @eq:qsym-claw gives $4$, $3$ and $1$ for $j = 1, 2, 3$. The center sends arcs to $r$ leaves. It is the one sink for $r = 0$, and otherwise the $r$ leaves are the sinks. This gives $1 + 3 = 4$, $3$ and $1$ orientations. The test `TestSinks` checks the statement for all graphs on at most five vertices.
:::
