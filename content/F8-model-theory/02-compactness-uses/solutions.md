---
title: Solutions
---

## Check yourself

::: answer chk:cpct-opening
1. Three sentences for the three vertices, and three for each of the three edges. This makes $3 + 9 = 12$.
2. No. The sentences allow a vertex with two colors. The proof gives such a vertex the least of its colors.
3. The whole graph has a 3-coloring by @thm:cpct-de-bruijn-erdos. It has no 2-coloring, since this would give one for the finite subgraph. So three is the least number of colors.
:::

::: answer chk:cpct-method
1. They make sure that different elements of $X$ have different values in the model. Without them the model can give $c_x$ and $c_y$ the same value for incomparable $x$ and $y$. Then neither $x <' y$ nor $y <' x$, and the order on $X$ is not linear.
2. If a new pair $(u, w)$ had $u = w$, then $y \leq w = u \leq x$, so $y \leq x$, but $x$ and $y$ are incomparable. The relation is also transitive. If $(u, w)$ is new and $w < w'$, then $y \leq w'$ and $(u, w')$ is new. The case $u' < u$ is similar. Two new pairs $(u, w)$ and $(w, w')$ cannot meet, since this gives $y \leq w \leq x$.
3. For $A \neq B$ let $n$ be the least number that is in exactly one of the two sets. Put $A$ before $B$ if $n \in B$. This is the order of the sequences of zeros and ones by the first place where they differ, so it is linear. If $A \subseteq B$ and $A \neq B$, then $n \in B$, so $A$ comes before $B$.
:::

::: answer chk:cpct-ordered-groups
1. No. The element $(0, 1)$ is not neutral, but twice this element is $(0, 0)$. So the group is not torsion-free.
2. Two. Either $1 > 0$, and then all natural numbers $n \geq 1$ are positive by property 1 of @lem:cpct-cone, or $-1 > 0$, and then the order is the reverse one.
3. All pairs with $n > 0$, and the pairs $(m, 0)$ with $m > 0$. The line is $n = 0$ here. It contains other points of the group, and half of them are positive. So a line through the origin does not describe the order completely.
:::

::: answer chk:cpct-universal
1. In $\{\cdot, {}^{-1}, 1\}$ it is universal: the axioms are equations with "for all" in front. In $\{\cdot\}$ it is not. The set $\mathbb{N}$ is a substructure of the additive group $\mathbb{Z}$ in this language, and it is not a group.
2. All nonempty sets. Each nonempty set is a subset of an infinite set, so it is a model of $T_\forall$ by @thm:cpct-universal-part.
3. Yes. Let $\mathfrak{K}$ be a model of $T_\forall$. It is a substructure of a model $\mathfrak{N}$ of $T$. Since $T$ is complete, $\mathfrak{N} \equiv \mathfrak{M}$. By @cor:mstr-common-extension there is an elementary embedding of $\mathfrak{N}$ into an elementary extension of $\mathfrak{M}$. Restrict it to $\mathfrak{K}$.
:::

::: answer chk:cpct-inductive
1. The first with a constant $c$ for the least element: $\forall x \, (c = x \vee c < x)$. In the language with only $<$ it has the form $\exists\forall$. The third is $\forall x \, \exists y \, (y \cdot y = x)$. The second is not a first-order sentence at all. By compactness, a theory with models in which some element has at least $n$ predecessors for each $n$ also has a model with an element that has infinitely many.
2. In the second half of the proof of @lem:cpct-sandwich. If $\forall y \, \neg \theta(m, y)$ were true in $\mathfrak{M}$, it would be in $\Sigma$ and so true in $\mathfrak{N}$, against $\mathfrak{N} \models \theta(m, n)$. The atomic diagram does not contain this sentence.
3. Yes. Let the structure have $n$ elements. All models of its theory $T$ have $n$ elements. In a chain of such models all members have the same universe, and a substructure with the same universe is the same structure. So the union is a member of the chain. Then @thm:cpct-chang-los-suszko applies.
:::

::: answer chk:cpct-joint
1. In $\mathcal{L}_2$. The union of the $\mathfrak{N}_i$ must be a model of $T_2$, and @thm:mstr-elementary-chain gives this only for a chain that is elementary in the full language of $T_2$.
2. Then $T_0$ is a complete theory in the common language. All sentences of $T_1$ and of $T_2$ follow from $T_0$, because each $T_i$ has a model and this model satisfies $T_0$. So each model of $T_0$ is a model of $T_1 \cup T_2$, and the theorem says nothing new.
3. Yes. The common language is empty. Let $T_0$ say that the universe is infinite. In the empty language this theory is complete, since any two countable infinite sets are isomorphic, and each infinite model has a countable infinite elementary substructure. Add $T_0$ to $T_1$ and to $T_2$, and use @thm:cpct-robinson.
:::

::: answer chk:cpct-beth
1. The sentence $\forall x \, \neg P(x)$, which is $\sigma$ itself. It uses only the common symbol $P$, and a subset of the empty set is empty.
2. The language $\mathcal{L} \cup \{R, c\}$ for the left side and $\mathcal{L} \cup \{R', c\}$ for the right side. The common part is $\mathcal{L} \cup \{c\}$.
3. In $(\mathbb{N}, <)$ yes: $x = 0$ is equivalent to $\forall y \, \neg (y < x)$. In $(\mathbb{Z}, <, 0)$ no: $x \mapsto x + 1$ is an automorphism of $(\mathbb{Z}, <)$ that moves $0$. So the same order has two expansions to models of the theory, one with the value $0$ and one with the value $1$ of the constant.
:::

::: answer chk:cpct-ramsey
1. The digit is $0$ if $x$ and $y$ are both even or both odd. So the even numbers are an infinite homogeneous set for the digit $0$. For the digit $1$ there is none: among three numbers two have the same parity.
2. At two places: for $k = 1$, and when one color $d$ is equal to $d_i$ for infinitely many $i$. The step from $X_i$ to $X_{i + 1}$ uses it too, through the induction hypothesis.
3. Put the points on a circle. Give the five pairs of neighbors one color and the five other pairs the second color. Each color class is a cycle with five vertices, and it has no triangle.
:::

::: answer chk:cpct-indiscernibles
1. In $(\mathbb{Q}, <)$ yes, since the sequence is increasing. In $(\mathbb{Q}, <, +)$ no: $x_1 + x_1 = x_2$ is true of $(1, 2)$ and false of $(1, 3)$.
2. Yes, since each $\mathcal{L}(A')$-formula is an $\mathcal{L}(A)$-formula. No member $a_i$ lies in $A$: the formula $x = a_i$ would have a parameter in $A$ and would be true of $a_i$. So it would be true of all members, and they would be equal.
3. For each $\varphi_s$ the color of a $k$-set must decide the truth of $\varphi_s$ on its first $n_s$ elements. If $k < n_s$, there are no such elements.
:::

## Exercises

::: solution exr:cpct-coprime
1. The primes. Two different primes have no common prime factor. In a coloring the vertices of this infinite set must all have different colors, so finitely many colors are not enough.
2. The first $k + 1$ primes $2, 3, 5, \dots$ with all edges between them.
3. For each $n \geq 1$ take a set $V_n$ of $n$ vertices and join all pairs in it. Let the $V_n$ be disjoint, with no edges between them. A set in which all pairs are joined lies in one $V_n$, so it is finite. A coloring with $k$ colors is impossible on $V_{k + 1}$.
:::

::: solution exr:cpct-five-cycle
1. For $i = 1, \dots, 5$ take $P_1(c_i) \vee P_2(c_i) \vee P_3(c_i)$. For each edge $\{i, j\}$ and each color $s \leq 3$ take $\neg (P_s(c_i) \wedge P_s(c_j))$. There are $5 + 5 \cdot 3 = 20$ sentences.
2. There are 30. Let $a_n$ be the number of 3-colorings of a cycle with $n$ vertices. On a path with $n$ vertices there are $3 \cdot 2^{n - 1}$ colorings. In some of them the first and the last vertex have different colors, and these are the colorings of the cycle. In the others the two ends have the same color. Glue the two ends together, and we get the colorings of the cycle with $n - 1$ vertices. So $a_n = 3 \cdot 2^{n - 1} - a_{n - 1}$ for $n \geq 4$. From $a_3 = 6$ we get $a_4 = 24 - 6 = 18$ and $a_5 = 48 - 18 = 30$.
3. Let $\mathfrak{M}$ be a model. The value of $c_1$ is in $P_1$ or in $P_2$, say in $P_1$. Then $c_2$ is not in $P_1$, so it is in $P_2$. In the same way $c_3$ is in $P_1$, $c_4$ in $P_2$ and $c_5$ in $P_1$. But $\{5, 1\}$ is an edge, so $c_5$ and $c_1$ are not both in $P_1$. The other case is the same with the colors exchanged.
:::

::: solution exr:cpct-two-orders
1. Lexicographic: $(-1, 2) < (0, 0) < (0, 1) < (1, -1) < (1, 0)$. For $\alpha = \sqrt{2}$ compare the numbers $m\sqrt{2} + n$. They are $0$ for $(0, 0)$, about $0.41$ for $(1, -1)$, about $0.59$ for $(-1, 2)$, $1$ for $(0, 1)$, and about $1.41$ for $(1, 0)$. So
$$ (0, 0) < (1, -1) < (-1, 2) < (0, 1) < (1, 0) . $$

2. The lexicographic order has the least positive element $(0, 1)$. The other order has none. The numbers $(\sqrt{2} - 1)^k$ for $k \geq 1$ have the form $m\sqrt{2} + n$ with integers $m, n$, they are positive, and they tend to $0$.
3. Each irrational $\alpha$ gives an order $P_\alpha$. If $\alpha < \beta$ are irrational, there is a rational number $\frac{p}{q}$ with $\alpha < \frac{p}{q} < \beta$ and $q \geq 1$. The element $(q, -p)$ has $q\alpha - p < 0 < q\beta - p$. So it is in $P_\beta$ and not in $P_\alpha$. Different irrational numbers give different orders, and there are uncountably many irrational numbers.
:::

::: solution exr:cpct-universal-axioms
*Partial orders*: $\forall x \, \neg (x < x)$ and $\forall x \, \forall y \, \forall z \, (x < y \wedge y < z \to x < z)$.

*Graphs without triangles*: $\forall x \, \neg E(x, x)$, $\forall x \, \forall y \, (E(x, y) \to E(y, x))$, and $\forall x \, \forall y \, \forall z \, \neg (E(x, y) \wedge E(y, z) \wedge E(z, x))$.

*Graphs with a 2-coloring*: the first two graph axioms, and for each odd $n \geq 3$ the sentence
$$ \gamma_n = \forall x_1 \cdots \forall x_n \, \neg \bigl( E(x_1, x_2) \wedge \dots \wedge E(x_{n - 1}, x_n) \wedge E(x_n, x_1) \bigr) . $$
It says that there is no closed walk of the odd length $n$. Along a walk the colors of a 2-coloring change in each step, so the axioms are true in a graph with a 2-coloring. Conversely let them be true. In each connected part choose a vertex $v$, and color $w$ by the parity of its distance from $v$. If two neighbors $w$ and $w'$ had the same parity, the shortest walks from $v$ to $w$ and from $w'$ to $v$ and the edge would give a closed walk of odd length. Its length is at least 3, since a graph has no closed walk of length 1.

Only in the last case is a finite list not enough. Suppose that a finite list has these graphs as models, and let $\varphi$ be its conjunction. By compactness $\varphi$ follows from the graph axioms and finitely many of the $\gamma_n$, say those with $n \leq N$. Take a cycle with an odd number $m > N$ of vertices. A closed walk that does not go around the cycle makes equally many steps in both directions, so its length is even. A closed walk of odd length must therefore go around, and its length is at least $m$. So the cycle satisfies the graph axioms and $\gamma_n$ for $n \leq N$, and it satisfies $\varphi$. But it has no 2-coloring.
:::

::: solution exr:cpct-marriage
1. *The finite case.* We use induction on the size of a finite set $B_0$ of boys, for all sets of girls at the same time. The claim is this: if any $k$ boys in $B_0$ know together at least $k$ of the girls, for each $k$, then there is an injective map $f$ on $B_0$ such that $b$ knows $f(b)$. For $B_0 = \emptyset$ there is nothing to do.

   First suppose that any $k$ boys in $B_0$ know at least $k + 1$ girls, for $1 \leq k < \lvert B_0 \rvert$. Marry one boy $b$ to any girl $g$ that he knows. Any $k$ of the other boys know at least $k$ girls different from $g$. So the hypothesis applies to them, without the girl $g$.

   Otherwise there is a set $S$ of $s$ boys with $1 \leq s < \lvert B_0 \rvert$ that know exactly $s$ girls together. By the hypothesis we can marry the boys in $S$, and this uses all these $s$ girls. Take $k$ of the boys in $B_0 \setminus S$. Together with $S$ they know at least $s + k$ girls, so they know at least $k$ girls outside the $s$ girls. The hypothesis applies to $B_0 \setminus S$ and the other girls.

   *The infinite case.* Let $G$ be the set of girls.

   *Step 1.* Take constants $c_b$ for $b \in B$ and $d_g$ for $g \in G$, and a binary predicate $R$. Read $R(c_b, d_g)$ as "$b$ marries $g$".

   *Step 2.* Let $b$ know exactly the girls $g_1, \dots, g_r$, with $r \geq 1$ by the case $k = 1$. Let $\Sigma$ contain the sentence $R(c_b, d_{g_1}) \vee \dots \vee R(c_b, d_{g_r})$, for each $b \in B$. For $b \neq b'$ and each $g \in G$ let it contain $\neg (R(c_b, d_g) \wedge R(c_{b'}, d_g))$.

   *Step 3.* A finite part mentions finitely many boys. Let $B_0$ be the set of these boys.

   *Step 4.* Let $f$ be the map on $B_0$ from the finite case. Take the universe $B \cup G$ (made disjoint), let each constant name its element, and let $R$ be the set of the pairs $(b, f(b))$ with $b \in B_0$. The finite part is true.

   By compactness $\Sigma$ has a model $\mathfrak{M}$. For $b \in B$ choose the first girl $g$ in the list of $b$ with $\mathfrak{M} \models R(c_b, d_g)$. By the second kind of sentences two boys never choose the same girl.
2. Any $k$ boys know at least $k$ girls: without $b_0$ they know exactly $k$, and with $b_0$ infinitely many. But the boys $b_i$ with $i \geq 1$ must marry $g_i$, so no girl is left for $b_0$. The condition "$b_0$ marries one of $g_1, g_2, \dots$" is not a first-order sentence, so Step 2 fails.
:::

::: solution exr:cpct-tiles
1. Let the tiles be $t_1, \dots, t_r$. Take a constant $c_{x, y}$ for each cell $(x, y) \in \mathbb{Z}^2$, and a unary predicate $T_j$ for each tile, read "the cell has the tile $t_j$". Let $\Sigma$ contain these sentences for each cell $(x, y)$. The first is the disjunction $T_1(c_{x,y}) \vee \dots \vee T_r(c_{x,y})$. For $i \neq j$ take $\neg (T_i(c_{x,y}) \wedge T_j(c_{x,y}))$. Take $\neg (T_i(c_{x,y}) \wedge T_j(c_{x+1,y}))$ if the right side of $t_i$ and the left side of $t_j$ have different colors. Take $\neg (T_i(c_{x,y}) \wedge T_j(c_{x,y+1}))$ if the upper side of $t_i$ and the lower side of $t_j$ have different colors.

   A finite part mentions finitely many cells. They lie in a square of $n \times n$ cells for some $n$. A tiling of this square gives a model of the finite part. The universe is $\mathbb{Z}^2$, each constant names its cell, and $T_j$ is the set of the cells of the square with the tile $t_j$. By compactness $\Sigma$ has a model, and it puts exactly one tile on each cell of the plane such that sides that touch agree. F2 proves the same with propositional variables (@prop:psc-tiling).
2. Yes. A quarter of the plane contains a square of $n \times n$ cells for each $n$. So each square can be covered, and part 1 applies.
3. For each $n \in \mathbb{N}$ take the tile with the color $n$ on the left side, the color $n + 1$ on the right side, and one fixed color above and below. The rows of a square are independent of each other, and a row of $n$ cells can have the tiles $0, 1, \dots, n - 1$. In a row of the plane the number goes down by 1 with each step to the left. A sequence of natural numbers cannot do this without end.
:::

::: solution exr:cpct-tree-path
Let $L_n$ be the finite set of the vertices with distance $n$ from the root. For vertices $u$ and $v$ write $u \leq v$ if $u$ lies on the path from the root to $v$. The tree is infinite and all $L_n$ are finite, so there are vertices of arbitrarily large distance. With $v \in L_n$ there is a vertex in each $L_m$ with $m \leq n$. So no $L_n$ is empty.

*Step 1.* Take a constant $c_v$ for each vertex and a unary predicate $P$, read "$v$ is on the path".

*Step 2.* For each $n$ let $\Sigma$ contain the disjunction of all $P(c_v)$ with $v \in L_n$. It is finite. For any $u, v$ with neither $u \leq v$ nor $v \leq u$ let $\Sigma$ contain $\neg (P(c_u) \wedge P(c_v))$.

*Step 3.* A finite part mentions disjunctions for levels up to some $N$ only.

*Step 4.* Choose $w \in L_N$. Let the universe be the set of all vertices, let $c_v$ name $v$, and let $P$ be the set of all $v \leq w$. There is one such vertex on each level up to $N$, and any two of them are comparable. So the finite part is true.

By compactness $\Sigma$ has a model $\mathfrak{M}$. Let $Q$ be the set of the $v$ with $\mathfrak{M} \models P(c_v)$. On each level there is a vertex in $Q$. Two different vertices on one level are not comparable, so there is exactly one, $v_n$. The vertices $v_n$ and $v_{n + 1}$ are comparable, so $v_n$ lies on the path from the root to $v_{n + 1}$, and they are joined by an edge. So $v_0, v_1, v_2, \dots$ is an infinite path from the root.

Without finite levels this is false. Join the root to infinitely many vertices $w_1, w_2, \dots$, and let a path of length $n$ start at $w_n$. Each path from the root is finite.
:::

::: solution exr:cpct-free-orderable
Let $F(X)$ be the free group on the set $X$. By @prop:cpct-order-local it is enough to order each finitely generated subgroup $H$ of $F(X)$. Finitely many generators of $H$ are words with finitely many letters. Let $Y \subseteq X$ be a finite nonempty set that contains these letters. (If $X$ is empty, the group is trivial and there is nothing to do.)

Then $H$ is contained in the subgroup $F'$ of $F(X)$ that $Y$ generates. This $F'$ is a free group on $Y$. Indeed, each element of the free group on $Y$ has a unique reduced word with letters in $Y$ and their inverses (@thm:pres-reduced-unique). The same word is reduced in $F(X)$, so the homomorphism $F(Y) \to F(X)$ that keeps the letters is injective, and its image is $F'$. So $F'$ is isomorphic to $F_n$ with $n = \lvert Y \rvert \geq 1$. By the assumption $F'$ is orderable, and its subgroup $H$ is orderable with the same order.
:::

::: solution exr:cpct-finite-degree
Suppose that a theory $T$ in $\{E\}$ has exactly these graphs as models. Add a new constant $c$, and for each $n \geq 1$ the sentence
$$ \delta_n = \exists y_1 \cdots \exists y_n \, \Bigl( \bigwedge_{i < j} y_i \neq y_j \wedge \bigwedge_{i} E(c, y_i) \Bigr) . $$
A finite part of $T \cup \{\delta_1, \delta_2, \dots\}$ contains only $\delta_n$ with $n \leq N$ for some $N$. Take the graph with one center and $N$ other vertices, all joined to the center, and let $c$ name the center. It is finite, so it is a model of $T$, and it satisfies the finite part. By compactness there is a model of all the sentences. The value of $c$ has at least $n$ neighbors for each $n$, so infinitely many. But the graph is a model of $T$, a contradiction.

For a fixed $d$ there are axioms: the graph axioms and the sentence "for all $x, y_1, \dots, y_{d + 1}$: if $x$ is joined to all $y_i$, then two of the $y_i$ are equal". They are even universal. The number $d$ is fixed in the sentence, and this makes the difference.
:::

::: solution exr:cpct-left-order
The product is $(m, n)(p, q) = (m + p, (-1)^p n + q)$. Let both factors be in $P$. Then $m, p \geq 0$. If $m + p > 0$, the product is in $P$. If $m = p = 0$, the product is $(0, n + q)$ with $n, q > 0$, and it is in $P$. So $P$ is closed under products.

For $(m, n) \neq (0, 0)$ exactly one of the element and its inverse is in $P$. The inverse is $(-m, -(-1)^m n)$. If $m \neq 0$, exactly one of $m$ and $-m$ is positive. If $m = 0$, the inverse is $(0, -n)$, and exactly one of $n$ and $-n$ is positive.

So the relation $x^{-1}y \in P$ is a linear order. Two different elements are comparable in exactly one way, since $y^{-1}x$ is the inverse of $x^{-1}y$. It is transitive, since $x^{-1}z = (x^{-1}y)(y^{-1}z)$. It is kept by multiplication on the left, because $(ux)^{-1}(uy) = x^{-1}y$.

For the last part take $x = 1$, $y = b$ and $u = a$. We have $b = (0, 1) \in P$, so $1 < b$. But $(ba)^{-1}(1 \cdot a) = a^{-1}b^{-1}a = b = (0, 1)$ is in $P$, because $a^{-1}ba = b^{-1}$. So $ba < a$, and this is $yu < xu$.
:::

::: solution exr:cpct-divisible
1. The axioms are those of abelian groups, which are universal in $\{+, -, 0\}$, and $\forall x \, \exists y \, (ny = x)$ for each $n \geq 1$. They are $\forall\exists$-sentences, so the theory is inductive. It is closed under unions of chains by @thm:cpct-chang-los-suszko. It is not universal, since the divisible group $\mathbb{Q}$ has the substructure $\mathbb{Z}$, which is not divisible. By the easy direction of @thm:cpct-los-tarski this cannot happen for a universal theory.
2. In the union of a chain of torsion groups each element lies in one member, so it has a finite order. But there is no such theory. Suppose that $T$ has the abelian torsion groups as its models. Add a constant $c$ and the sentences $nc \neq 0$ for $n \geq 1$. A finite part contains only sentences with $n < N$ for some $N$. It is true in $\mathbb{Z}/N$ if $c$ has the value $1$. By compactness there is a model of $T$ with an element $c$ of infinite order, a contradiction. So a class can be closed under unions of chains without being the class of models of a theory.
:::

::: solution exr:cpct-many-colors
Give the pair $\{x, y\}$ with $x < y$ the color $x$. The colors are all natural numbers. For $x < y < z$ the pairs $\{x, y\}$ and $\{y, z\}$ have the different colors $x$ and $y$. So no set with three elements is homogeneous.

In the proof of @cor:cpct-finite-ramsey the second step fails. The sentence "at least one of the predicates $P_1, P_2, \dots$ is true of the tuple" would be a disjunction of infinitely many formulas. If we leave it out, the model can have pairs without any color. The infinite theorem, on which the proof rests, is false too, as the example shows.
:::

::: solution exr:cpct-integers
1. Let $(a_i)_{i \in I}$ be an infinite indiscernible sequence in $(\mathbb{Z}, +)$, and let $n \geq 1$. There are only $n$ remainders for the division by $n$. So there are $i < j$ in $I$ with $a_i$ and $a_j$ in the same class modulo $n$. The formula $\exists z \, (x_1 = x_2 + nz)$, where $nz$ is a sum of $n$ copies of $z$, is true of $(a_i, a_j)$. So it is true of $(a_{i'}, a_{j'})$ for all $i' < j'$. Hence $a_{i'} - a_{j'}$ is divisible by each $n \geq 1$, and it is $0$.
2. Use @thm:cpct-indiscernibles with $\mathfrak{M} = (\mathbb{Z}, +)$, $b_n = n$, $A = \emptyset$ and $I = \mathbb{N}$. The formula $x_1 \neq x_2$ is true of all increasing pairs from $(b_n)$, so the $a_i$ are different. The elementary extension $\mathfrak{N}$ is an abelian group in which each element is in one of $n$ classes modulo $n$, because a sentence says this in $\mathbb{Z}$. So the argument of part 1 works again. The differences $a_i - a_j$ are divisible by all integers $n \geq 1$. In $\mathfrak{N}$ such an element need not be $0$.
:::

::: solution exr:cpct-no-universal
In a model of $\sigma$ the element $f(x)$ is a witness for $\exists y \, R(x, y)$, so $\sigma \models \tau$. The language of $\sigma$ is $\{R, f\}$ and the one of $\tau$ is $\{R\}$, so an interpolant is a sentence in $\{R\}$.

Suppose that $\theta$ is a universal interpolant. Take $\mathbb{N}$, let $R$ be the relation $<$, and let $f(x) = x + 1$. Then $\sigma$ is true, so $\theta$ is true in $(\mathbb{N}, <)$. The set $\{0\}$ is a substructure in the language $\{R\}$, and $\theta$ is universal, so $\theta$ is true in it. From $\theta \models \tau$ follows that $\tau$ is true in $\{0\}$. But there is no $y$ in $\{0\}$ with $0 < y$. This is a contradiction. So $\theta$ needs an existential quantifier, although $\sigma$ is universal. The function symbol $f$ hides this quantifier. For example, $\tau$ itself is an interpolant.
:::

::: solution exr:cpct-positive
1. Let $h \colon \mathfrak{M} \to \mathfrak{N}$ be a surjective homomorphism. We show for each positive formula $\varphi(x)$ and each tuple $a$ in $M$: from $\mathfrak{M} \models \varphi(a)$ follows $\mathfrak{N} \models \varphi(h(a))$. We use induction. For atomic formulas this is the definition of a homomorphism. The steps for $\wedge$ and $\vee$ are direct. If $\mathfrak{M} \models \exists y \, \varphi(a, y)$ with a witness $b$, then $h(b)$ is a witness in $\mathfrak{N}$. If $\mathfrak{M} \models \forall y \, \varphi(a, y)$, let $c \in N$. Since $h$ is surjective, $c = h(b)$ for some $b \in M$. From $\mathfrak{M} \models \varphi(a, b)$ follows $\mathfrak{N} \models \varphi(h(a), c)$. Sentences are the case of the empty tuple. Compare @exr:fol-homomorphism-positive for bijective maps.
2. If there were positive axioms, then the image of a torsion-free abelian group under a surjective homomorphism would be torsion-free by part 1. But $\mathbb{Z} \to \mathbb{Z}/2$ is surjective, and $\mathbb{Z}/2$ is not torsion-free.
3. *Step 1.* Take the names of the elements of $N$, and a new constant $d_m$ for each $m \in M$.

   *Step 2.* Let $\Sigma$ be the union of $\operatorname{Diag}_{\mathrm{el}}(\mathfrak{N})$ and the set of all $\theta(d_m)$, where $\theta(x)$ is an atomic formula and $m$ is a tuple in $M$ with $\mathfrak{M} \models \theta(m)$.

   *Step 3.* The finitely many sentences of the second kind in a finite part have a conjunction $\psi(d_m)$, where $m$ is a tuple of different elements of $M$ and $\psi$ is positive.

   *Step 4.* The sentence $\exists x \, \psi(x)$ is positive and true in $\mathfrak{M}$. By the assumption it is true in $\mathfrak{N}$. Give $d_m$ a witness in $N$ as value. Then $\mathfrak{N}_N$ satisfies the finite part.

   By compactness $\Sigma$ has a model. By @prop:mstr-diagram we can take it as an elementary extension $\mathfrak{N}'$ of $\mathfrak{N}$. Let $h(m)$ be the value of $d_m$. The atomic formulas $f(x) = y$, $c = y$ and $R(x)$ are among the $\theta$. So $h$ keeps functions, constants and relations, and it is a homomorphism from $\mathfrak{M}$ to $\mathfrak{N}'$.
:::

::: solution exr:cpct-upward
Since $M$ is infinite, there is a sequence $(b_n)_{n \in \mathbb{N}}$ of different elements of $M$. Use @thm:cpct-indiscernibles with $A = M$ and with $I = \kappa$ in its order as an ordinal. It gives $\mathfrak{N} \succcurlyeq \mathfrak{M}$ and a sequence $(a_i)_{i < \kappa}$ that is indiscernible over $M$. The formula $x_1 \neq x_2$ is true of all increasing pairs from $(b_n)$. So the $a_i$ are different.

No $a_i$ is in $M$. Suppose that $a_i = m \in M$. The $\mathcal{L}(M)$-formula $x_1 = m$ is true of $a_i$, so it is true of all members of the sequence. Then they are all equal, a contradiction.

It remains to make the model small. Let $X = M \cup \{a_i : i < \kappa\}$. Then $\lvert X \rvert = \kappa$, because $\lvert M \rvert \leq \kappa$. We have $\lvert X \rvert + \lvert \mathcal{L} \rvert \leq \kappa \leq \lvert N \rvert$. By @thm:mstr-downward there is $\mathfrak{K} \preccurlyeq \mathfrak{N}$ with $X \subseteq K$ and $\lvert K \rvert = \kappa$. For a formula $\varphi$ and a tuple $m$ in $M$ we have $\mathfrak{M} \models \varphi(m)$ if and only if $\mathfrak{N} \models \varphi(m)$, and this holds if and only if $\mathfrak{K} \models \varphi(m)$. So $\mathfrak{M} \preccurlyeq \mathfrak{K}$. In $\mathfrak{K}$ the same formulas are true of the $a_i$ as in $\mathfrak{N}$. So the sequence is indiscernible over $M$ in $\mathfrak{K}$ too.
:::

::: solution exr:cpct-lyndon
1. Move the negations inside with the rules for $\neg \neg$, $\neg (\alpha \wedge \beta)$, $\neg (\alpha \vee \beta)$, $\neg \forall$ and $\neg \exists$. Each rule keeps the parity of the number of negations above each occurrence of $P$. At the end negations stand only before atomic formulas, and there is none before a formula $P(t)$. So the sentence is built from formulas $P(t)$, and from atomic formulas and negated atomic formulas without $P$, with $\wedge, \vee, \forall, \exists$. We show by induction: if such a formula is true for a tuple and the set $P$, it is true for the same tuple and a larger set $P$. For $P(t)$ this holds because the set is larger, and the formulas without $P$ do not change. The steps for $\wedge, \vee, \forall, \exists$ keep the property, since the universe stays the same.
2. In this part "positive" means a $P$-positive sentence of the language $\{P\}$. The conjunction and the disjunction of positive sentences are positive. Let $\Theta^+$ be the set of all positive sentences that follow from $\sigma$.

   *The model $\mathfrak{N}$.* Suppose that $\Theta^+ \cup \{\neg \theta\}$ has no model. By compactness $\theta$ follows from finitely many sentences in $\Theta^+$, with the conjunction $\theta^+$. (For the empty conjunction take $\forall x \, (x = x)$.) Then $\sigma \models \theta^+$ and $\theta^+ \models \theta \models \tau$. So $\theta^+$ is a positive interpolant, against the assumption. So there is a model $\mathfrak{N}$ of $\Theta^+ \cup \{\neg \theta\}$.

   *The model $\mathfrak{M}$.* Let $\Delta$ be the set of the sentences $\neg \rho$, where $\rho$ is positive and false in $\mathfrak{N}$. Suppose that $\{\sigma\} \cup \Delta$ has no model. Then $\sigma \models \rho_1 \vee \dots \vee \rho_r$ for some such $\rho_i$. (For $r = 0$ take the disjunction with the one member $\exists x \, (x \neq x)$, which is positive and false in $\mathfrak{N}$.) The disjunction is positive, so it is in $\Theta^+$ and true in $\mathfrak{N}$. But each $\rho_i$ is false in $\mathfrak{N}$, a contradiction. So $\{\sigma\} \cup \Delta$ has a model $\mathfrak{M}$. A positive sentence that is true in $\mathfrak{M}$ cannot be false in $\mathfrak{N}$.

   *Countable.* We can assume that $\mathcal{L}_1$ contains only $P$ and the finitely many symbols of $\sigma$. By @thm:mstr-downward we can replace an infinite $\mathfrak{M}$ and an infinite $\mathfrak{N}$ by countable elementary substructures. The same sentences are true in them, so all properties stay.
3. For each $n$ the sentence "there are at least $n$ elements" and its negation do not contain $P$, so both are positive. So $\mathfrak{M}$ and $\mathfrak{N}$ satisfy the same of these sentences. Both are finite with the same number of elements, or both are countably infinite. Let $p$ and $p'$ be the sizes of $P^{\mathfrak{M}}$ and of its complement in $M$. Let $q$ and $q'$ be the sizes of $P^{\mathfrak{N}}$ and of its complement in $N$.

   The sentence "$P$ has at least $n$ elements" is positive. So $p \leq q$. The sentence "at most $n$ elements are not in $P$" can be written as
   $$ \exists x_1 \cdots \exists x_n \, \forall y \, (P(y) \vee y = x_1 \vee \dots \vee y = x_n) , $$
   for $n \geq 1$, and as $\forall y \, P(y)$ for $n = 0$. It is positive too. So $q' \leq p'$.

   We want an injective map $u \colon P^{\mathfrak{M}} \to P^{\mathfrak{N}}$ and an injective map $v \colon N \setminus P^{\mathfrak{N}} \to M \setminus P^{\mathfrak{M}}$ such that the two rests, $P^{\mathfrak{N}}$ without the image of $u$ and $M \setminus P^{\mathfrak{M}}$ without the image of $v$, have the same size. Then a bijection between the rests, $u$, and the inverse of $v$ together form a bijection $h \colon M \to N$. It maps $P^{\mathfrak{M}}$ into $P^{\mathfrak{N}}$, by $u$. There are four cases.

   - If $M$ and $N$ are finite, then $p + p' = q + q'$, and each choice of $u$ and $v$ has rests of the equal sizes $q - p$ and $p' - q'$.
   - If $N$ is infinite and $q$ is finite, then $q'$ is infinite, and so is $p'$. The rest of $u$ has $q - p$ elements. Since $q'$ and $p'$ are both countably infinite, we can choose $v$ such that exactly $q - p$ elements are left.
   - If $M$ is infinite and $p'$ is finite, then $p$ and $q$ are infinite, and $q'$ is finite. The rest of $v$ has $p' - q'$ elements, and we choose $u$ such that exactly $p' - q'$ elements are left.
   - If $q$ and $p'$ are both infinite, we choose $u$ and $v$ such that infinitely many elements are left on both sides. This is possible, because a countably infinite set contains an infinite subset with an infinite complement.
4. Move the structure of $\mathfrak{M}$ to the set $N$ with the bijection $h$. The result is an $\mathcal{L}_1$-structure $\mathfrak{M}'$ on $N$ that is isomorphic to $\mathfrak{M}$, so $\sigma$ is true in it. Its predicate $P$ is $h(P^{\mathfrak{M}})$, a subset of $P^{\mathfrak{N}}$. Replace this set by the larger set $P^{\mathfrak{N}}$ and keep all other symbols. By part 1 $\sigma$ is still true. So $\theta$ is true in the new structure. But $\theta$ contains only the symbol $P$, and the reduct to $\{P\}$ is $\mathfrak{N}$, where $\neg \theta$ is true. This is a contradiction. So there is a $P$-positive interpolant.
:::

::: solution exr:cpct-lean-coloring
The four steps are visible in the proof: the language and the sentences come first, `W` is the set of the vertices in the finite part, and the structure on `V` is its model. If the graph has no vertices, there is nothing to color.

```lean
import Mathlib.ModelTheory.Satisfiability
import Mathlib.Combinatorics.SimpleGraph.Coloring.Vertex

open FirstOrder Language

universe u

/-- A constant for each vertex. -/
inductive ColorFun (V : Type u) : ℕ → Type u
  | vertex (v : V) : ColorFun V 0

/-- A unary relation for each color. -/
inductive ColorRel (k : ℕ) : ℕ → Type
  | color (i : Fin k) : ColorRel k 1

/-- The language with a constant for each vertex and `k` unary relations. -/
abbrev colorLang (V : Type u) (k : ℕ) : Language.{u, 0} := ⟨ColorFun V, ColorRel k⟩

/-- The sentence "the vertex `v` has the color `i`". -/
def hasColor {V : Type u} {k : ℕ} (v : V) (i : Fin k) : (colorLang V k).Sentence :=
  Relations.formula₁ (L := colorLang V k) (.color i)
    (Constants.term (L := colorLang V k) (.vertex v))

/-- One sentence for each vertex, and one for each edge and each color. -/
noncomputable def colorAxiom {V : Type u} (G : SimpleGraph V) (k : ℕ) :
    V ⊕ ({e : V × V // G.Adj e.1 e.2} × Fin k) → (colorLang V k).Sentence
  | .inl v => BoundedFormula.iSup (hasColor v)
  | .inr (e, i) => ∼(hasColor e.1.1 i ⊓ hasColor e.1.2 i)

theorem colorable_of_finite {V : Type u} (G : SimpleGraph V) (k : ℕ)
    (h : ∀ s : Finset V, (G.induce (s : Set V)).Colorable k) : G.Colorable k := by
  classical
  rcases isEmpty_or_nonempty V with hV | hV
  · exact ⟨SimpleGraph.Coloring.mk isEmptyElim (fun {v} => isEmptyElim v)⟩
  let T : (colorLang V k).Theory := Set.range (colorAxiom G k)
  have sat : T.IsSatisfiable := by
    rw [Theory.isSatisfiable_iff_isFinitelySatisfiable]
    intro T₀ hT₀
    change _ ⊆ Set.range _ at hT₀
    rw [← Set.image_univ] at hT₀
    obtain ⟨J, -, rfl⟩ := Finset.subset_set_image_iff.mp hT₀
    -- the finitely many vertices that occur in the finite part
    let W : Finset V := J.biUnion fun
      | .inl v => {v}
      | .inr (e, _) => {e.1.1, e.1.2}
    obtain ⟨C⟩ := h W
    let _ : (colorLang V k).Structure V := {
      funMap := fun | .vertex v, _ => v
      RelMap := fun | .color i, x => ∃ hv : x 0 ∈ W, C ⟨x 0, hv⟩ = i }
    have key (v : V) (i : Fin k) :
        V ⊨ (hasColor v i : (colorLang V k).Sentence) ↔ ∃ hv : v ∈ W, C ⟨v, hv⟩ = i := by
      simp only [hasColor, Sentence.Realize, Formula.realize_rel₁, Term.realize_constants]
      rfl
    have : V ⊨ (↑(J.image (colorAxiom G k)) : (colorLang V k).Theory) := by
      refine ⟨fun φ hφ => ?_⟩
      obtain ⟨j, hj, rfl⟩ := Finset.mem_image.mp (Finset.mem_coe.mp hφ)
      rcases j with v | ⟨e, i⟩
      · have hv : v ∈ W := Finset.mem_biUnion.mpr ⟨_, hj, by simp⟩
        exact BoundedFormula.realize_iSup.mpr ⟨C ⟨v, hv⟩, (key v _).mpr ⟨hv, rfl⟩⟩
      · intro hh
        obtain ⟨h1, h2⟩ := BoundedFormula.realize_inf.mp hh
        obtain ⟨hv, hv'⟩ := (key e.1.1 i).mp h1
        obtain ⟨hw, hw'⟩ := (key e.1.2 i).mp h2
        exact C.valid (v := ⟨e.1.1, hv⟩) (w := ⟨e.1.2, hw⟩) e.2 (hv'.trans hw'.symm)
    exact Theory.Model.isSatisfiable V
  obtain ⟨M⟩ := sat
  have ex (v : V) : ∃ i : Fin k, M ⊨ (hasColor v i : (colorLang V k).Sentence) :=
    BoundedFormula.realize_iSup.mp (M.is_model.realize_of_mem _ ⟨.inl v, rfl⟩)
  choose c hc using ex
  refine ⟨SimpleGraph.Coloring.mk c fun {v w} hvw heq => ?_⟩
  exact M.is_model.realize_of_mem _ ⟨.inr (⟨(v, w), hvw⟩, c v), rfl⟩
    (BoundedFormula.realize_inf.mpr ⟨hc v, heq ▸ hc w⟩)
```
:::
