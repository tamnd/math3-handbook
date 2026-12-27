---
title: Solutions
---

## Check yourself

::: answer chk:morr-opening
1. Take the sets $\{a\} \times M^2$ for $a \in M$. They are disjoint, and $(x, y) \mapsto (a, x, y)$ is a definable bijection from $M^2$, which has size at least $2$.
2. For each $x \in \mathbb{C}$ the equation $y^2 = 1 - x^2$ has a solution $y$. So the circle is infinite, and its points show that its size is at least $1$. The map $(x, y) \mapsto x + iy$ is the bijection: $(x + iy)(x - iy) = 1$, so the value is not $0$. For $t \neq 0$ the only point with $x + iy = t$ has $x - iy = 1/t$, so $x = (t + 1/t)/2$ and $y = (t - 1/t)/(2i)$.
3. Each class is definable as the set of the $x$ with $E(x, a)$. It is infinite, so its size is at least $1$. There are infinitely many classes, and they are disjoint.
:::

::: answer chk:morr-rank
1. By part 3 of @prop:morr-rank-rules the larger one of $\operatorname{MR}(X)$ and $\operatorname{MR}(Y \setminus X)$ is $\alpha$. Both can be $\alpha$: let $Y$ be the union of the lines $x = 0$ and $x = 1$ in $\mathbb{C}^2$ and $X$ one of them.
2. The set is $V(f)$ for $f = x(xy - 1)$, so its rank is $1$ by @ex:morr-plane. Directly, $xy = 1$ is in definable bijection with $\mathbb{C} \setminus \{0\}$ and $x = 0$ with $\mathbb{C}$. Both have rank $1$, and part 3 of the rules applies.
3. Suppose that no definable subset of $X$ has rank $\beta$. We show by induction on $\gamma \geq \beta$ that each definable $Z \subseteq X$ with $\operatorname{MR}(Z) \geq \beta$ has $\operatorname{MR}(Z) \geq \gamma$. For $\gamma = \beta$ and for limits this is direct. Let it hold for $\gamma$. The rank of $Z$ is not $\beta$, so it is at least $\beta + 1$. So $Z$ contains infinitely many disjoint definable sets of rank at least $\beta$. By induction their ranks are at least $\gamma$, and $\operatorname{MR}(Z) \geq \gamma + 1$. For $Z = X$ this gives $\operatorname{MR}(X) = \infty$, a contradiction.
:::

::: answer chk:morr-degree
1. $V(f)$ is the union of the parabolas $y = x^2$ and $y = x^2 + 1$ and of the line $y = x$. The parabolas are disjoint. The line meets them where $x^2 - x = 0$ and where $x^2 - x + 1 = 0$, in four points. Each of the three curves is in definable bijection with $\mathbb{C}$, so it has rank $1$ and degree $1$. Finitely many points do not change this. So the rank is $1$ and the degree is $3$.
2. Let $\alpha$ be the common rank. Disjoint subsets of $X$ of rank $\alpha$ are subsets of $Y$, so $\operatorname{MD}(X) \leq \operatorname{MD}(Y)$ by part 2 of @thm:morr-degree. If $\operatorname{MR}(Y \setminus X) = \alpha$, then $\operatorname{MD}(Y) = \operatorname{MD}(X) + \operatorname{MD}(Y \setminus X) > \operatorname{MD}(X)$. If $\operatorname{MR}(Y \setminus X) < \alpha$, then $\operatorname{MD}(Y) = \operatorname{MD}(X)$ by the second rule.
3. Take the type of $\sqrt[3]{2}$. The formula $x^3 = 2$ is in it and has three solutions. Automorphisms of $\mathbb{C}$ move each of the three roots to each other one, so all three have this type. Each formula of the type has all three as solutions. So the least rank is $0$ and the least degree is $3$.
:::

::: answer chk:morr-omega-stable
1. In an elementary extension two elements outside $A$ are exchanged by a permutation that fixes $A$. So the types over $A$ are the types of the elements of $A$, and one type of an element outside $A$, which is realized in an extension. There are $\lvert A \rvert + 1$ types, and $\lvert A \rvert + 1 \leq \kappa$ if $\lvert A \rvert \leq \kappa$ and $\kappa$ is infinite.
2. By @lem:morr-stable-tuples with $A = \emptyset$ each $S_n(\emptyset)$ is countable. This is the definition of a small theory.
:::

::: answer chk:morr-strongly-minimal
1. No. The first set and its complement in the union are both infinite. The rank is $1$ and the degree is $1 + 1 = 2$.
2. By test 3 of @prop:morr-sm-tests, for the formula $f(x) = y$, there is a $k$ such that each fiber has at most $k$ elements or misses at most $k$ elements of $D$. A finite fiber in the infinite set $D$ is of the first kind. So all fibers have at most $k$ elements, and this holds in each elementary extension $\mathfrak{N}$. There let $X' \subseteq D'$ be definable. The sets $f^{-1}(X')$ and $f^{-1}(D' \setminus X')$ split $D$, so one of them is finite, and so is its image. And $D'$ is infinite, since $D$ is infinite and the fibers are finite.
3. Each integer $5 + k$ is definable from $5$, so $\operatorname{acl}(\{5\}) = \mathbb{Z}$. The translations are automorphisms, so no nonempty finite set is definable over $\emptyset$, and $\operatorname{acl}(\emptyset) = \emptyset$. So $9 \in \operatorname{acl}(\{5\})$ and $9 \notin \operatorname{acl}(\emptyset)$. The exchange property asks for $5 \in \operatorname{acl}(\{9\})$, and indeed $S^4(5) = 9$ defines $5$ from $9$.
:::

::: answer chk:morr-pregeometry
1. $\{(1,1,0), (1,0,0)\}$. The vectors are independent, $(0,1,0)$ is their difference and $(2,0,0)$ is twice the second one.
2. Property 1 holds, since $\operatorname{cl}(X) = X$. Properties 2 and 3 are direct: if $B$ has at least two elements, a subset with two elements already has the closure $X$. For exchange let $c \in \operatorname{cl}(B \cup \{b\})$ and $c \notin \operatorname{cl}(B)$. Then $B$ has at most one element. If $B = \emptyset$, then $c = b$. If $B = \{a\}$, then $c \neq a$, so $\operatorname{cl}(\{a, c\}) = X$ contains $b$. Two different elements are independent, and their closure is $X$. So the dimension is $2$.
3. Over $\mathbb{Q}$ the countable models have the dimensions $1, 2, 3, \dots$ and $\aleph_0$, so there are $\aleph_0$ of them. Over $\mathbb{F}_2$ a space of finite dimension is finite. So the only dimension is $\aleph_0$, and there is one countable model.
:::

::: answer chk:morr-rank-dimension
1. The parts $x = y$ and $y = z$ are in definable bijection with $D^2$, so both have rank $2$ and degree $1$. They meet in the set $x = y = z$ of rank $1$. So the rank is $2$ and the degree is $2$.
2. The field $\mathbb{Q}(\pi, \pi^2, \sqrt{2})$ is algebraic over $\mathbb{Q}(\pi)$, and $\pi$ is transcendental. So the rank is $1$.
3. Only for $b = 0$. The fiber over $x = c$ is $\{y : b y^2 = b c\}$. It is a subset of $\mathbb{C}$, so its rank is never $2$, and condition 1 fails. If $b \neq 0$, each fiber has at most two points, so no $c$ has a fiber of rank $1$ and condition 2 fails. If $b = 0$, each fiber is $\mathbb{C}$, and condition 2 holds.
:::

::: answer chk:morr-groups
1. By @ex:morr-sm-examples $V$ is strongly minimal: the scalars $0$ and $1$ add nothing to the language of groups. A definable subgroup of finite index is infinite, so it is cofinite, and it has no second coset. The kernels of the nonzero linear forms $V \to \mathbb{F}_2$ have index $2$, but they are not definable.
2. $G$ is the union of $H = \{x = y\}$ and $\{x = -y\}$, which is a coset of $H$. The group $H$ is isomorphic to $\mathbb{C}^*$, by a definable map, so it is connected. As in part 1 of @ex:morr-components, $G^\circ = H$. The rank is $1$ and the degree is the index $2$.
3. The choice of $a_i$ uses $b_j p = p$, a left translation. The choice of $b_j$ uses $q a_i = q$, a right translation.
:::

::: answer chk:morr-fields
1. By step 3 there is a $c \in K$ with $c^3 - c = a$. For $e \in \mathbb{F}_3$ we have $(c + e)^3 - (c + e) = c^3 - c + e^3 - e = a$. So $c$, $c + 1$ and $c + 2$ are three solutions.
2. In $\mathbb{R}$ step 2 fails: the nonzero squares form a definable subgroup of index $2$ in $\mathbb{R}^\times$. In $\overline{\mathbb{F}_p}(t)$ step 3 fails: $t$ is not a $p$-th power.
3. Step 6 finds a pair $(F', F(\zeta))$ of smaller degree, and its field $F'$ is a finite extension of $K$ that need not be $K$. So the least degree has to be taken over all pairs.
:::

## Exercises

::: solution exr:morr-first-ranks
The set with $5$ points has rank $0$ by part 2 of @prop:morr-rank-rules, and its degree is $5$. The empty set has rank $-\infty$ and no degree. The set $M$ without $5$ points is infinite, so its rank is at least $1$. Its definable subsets are finite or cofinite (@ex:morr-sm-examples), also in elementary extensions. So the rank is $1$ and the degree is $1$.
:::

::: solution exr:morr-square
$M$ is strongly minimal, so $\operatorname{MR}(M^2) = 2$ by @thm:morr-rank-dimension. For a direct proof of "$\geq$" take the columns $\{a\} \times M$. For the second part choose $a \in M$ and let
$$ X = \{(x, y) : x = a\} \cup \{(x, y) : y = a\} \cup \{(x, y) : x = y\} . $$
Each of the three sets is in definable bijection with $M$, so it has rank $1$ and degree $1$. Any two of them meet only in $(a, a)$. So $X$ has rank $1$ and degree $3$.
:::

::: solution exr:morr-cross
$X$ is the union of the lines $x = 0$ and $y = 0$, which meet in one point. Each line has rank $1$ and degree $1$. So $\operatorname{MR}(X) = 1$ and $\operatorname{MD}(X) = 2$. We have $\operatorname{MR}(\mathbb{C}^2) = 2$ and $\operatorname{MD}(\mathbb{C}^2) = 1$. Since $X$ has smaller rank, the complement has rank $2$ and degree $1$.
:::

::: solution exr:morr-three-vectors
We have $w = u - 2v$, so $\{u, v\}$ spans all three vectors. No two of the three are proportional. So the dimension is $2$, and the bases are the three sets $\{u, v\}$, $\{u, w\}$ and $\{v, w\}$. Over $\{v\}$ the vector $u$ is not in the closure of $\emptyset$, which is the line of $v$, and $w$ is in the closure of $u$. So $\dim(u, w / v) = 1$. Then $\dim(u, v, w) = 2 = 1 + 1 = \dim(v) + \dim(u, w / v)$.
:::

::: solution exr:morr-orders
Let $\varphi$ and the infinite set $D$ be defined with the finite set $F$ of parameters. Add constants $c_r$ for $r \in \mathbb{Q}$ and names for the elements of $M$. Consider the elementary diagram of $\mathfrak{M}$ with the sentences $c_r \in D$ for all $r$ and $\varphi(c_r, c_s)$ for $r < s$. A finite part mentions finitely many constants $c_r$. Choose as many different elements of $D$ and give them to the constants in their order. So $\mathfrak{M}$ satisfies this part. By compactness some elementary extension $\mathfrak{N}$ has elements $c_r$ as required.

Let $A$ consist of $F$ and all $c_r$. It is countable. For $t \in \mathbb{R} \setminus \mathbb{Q}$ let $\Sigma_t(x)$ consist of $x \in D$, of $\varphi(c_r, x)$ for all rational $r < t$ and of $\varphi(x, c_s)$ for all rational $s > t$. An element $c_q$ with $q$ close enough to $t$ satisfies a given finite part. So $\Sigma_t$ is a partial type. If $t < t'$ and $t < q < t'$ with $q \in \mathbb{Q}$, then $\Sigma_t$ contains $\varphi(x, c_q)$ and $\Sigma_{t'}$ contains $\varphi(c_q, x)$. No element satisfies both. So $S_1(A)$ has at least $2^{\aleph_0}$ elements.
:::

::: solution exr:morr-integers
1. For a binary string $s = s_0 \cdots s_{n-1}$ let $r_s = \sum_{i<n} s_i 2^i$, and let $\varphi_s(x)$ say that $x = 2^n y + r_s \cdot 1$ for some $y$. This is a formula with the parameter $1$, since $2^n y$ and $r_s \cdot 1$ are sums. It defines the coset $r_s + 2^n \mathbb{Z}$, which is the disjoint union of the cosets $r_s + 2^{n+1} \mathbb{Z}$ of $\varphi_{s0}$ and $r_s + 2^n + 2^{n+1} \mathbb{Z}$ of $\varphi_{s1}$. For an infinite binary sequence the formulas along it have solutions and each one implies the earlier ones, so they form a partial type. Two different sequences give contradictory types. So $S_1(\{1\})$ has $2^{\aleph_0}$ elements.
2. Work in an $\aleph_0$-saturated elementary extension $Z$ of $\mathbb{Z}$. Suppose that $\operatorname{MR}(Z)$ is an ordinal $\alpha$, and let $d$ be the degree. The map $x \mapsto 2x$ is a definable bijection from $Z$ to $2Z$, so $2Z$ has rank $\alpha$ and degree $d$. The same is true for $1 + 2Z$. But $Z$ is the disjoint union of $2Z$ and $1 + 2Z$, since this holds in $\mathbb{Z}$. So its degree is $2d$, a contradiction.
:::

::: solution exr:morr-predicates
For disjoint finite sets $I, J \subseteq \mathbb{N}$ let $C(I, J)$ be the set of the elements that lie in $P_i$ for $i \in I$ and not in $P_j$ for $j \in J$. The hypothesis passes to an $\aleph_0$-saturated elementary extension. We show there by induction on $\alpha$ that each $C(I, J)$ has rank at least $\alpha$. For $\alpha = 0$ this is the hypothesis, and limits are direct. Let $m$ be larger than all elements of $I \cup J$. For $n \in \mathbb{N}$ put
$$ D_n = C(I \cup \{m + n\}, \ J \cup \{m, m + 1, \dots, m + n - 1\}) . $$
These are disjoint subsets of $C(I, J)$, and by induction each has rank at least $\alpha$. So $\operatorname{MR}(C(I, J)) \geq \alpha + 1$. For $I = J = \emptyset$ this is the claim.

For $X \subseteq \mathbb{N}$ the formulas $P_i(x)$ for $i \in X$ and $\neg P_j(x)$ for $j \notin X$ form a partial type over $\emptyset$. Different sets $X$ give contradictory types, so $S_1(\emptyset)$ has at least $2^{\aleph_0}$ elements. The number of formulas is countable, so there are not more.
:::

::: solution exr:morr-rank-omega
1. The class of $x$ in $E_{i+1}$ fixes the entries $x_j$ with $j > i$. The entry $x_i$ is free, and its value gives the class in $E_i$. So there are infinitely many classes of $E_i$ in each class of $E_{i+1}$. This is expressed by sentences, so it holds in each $\aleph_0$-saturated elementary extension $\mathfrak{N}$. By induction on $i$ each class of $E_i$ in $\mathfrak{N}$ has rank at least $i$: a class of $E_0$ is a point, and a class of $E_{i+1}$ contains infinitely many disjoint classes of $E_i$. So $\operatorname{MR}(M) \geq i$ for each $i$, and $\operatorname{MR}(M) \geq \omega$.
2. *Homogeneity.* Let $A \subseteq N$ be finite and let $X \subseteq N$ be defined with the relations $E_0, \dots, E_k$ and with parameters in $A$. Let $1 \leq l \leq k + 1$, where $E_{k+1}$ means here that all elements are in relation. Let $C$ be a class of $E_l$ and $O$ the set of the elements of $C$ that are not in relation $E_{l-1}$ to an element of $A$. We claim that $X$ contains $O$ or is disjoint from $O$. Suppose that $c \in O \cap X$ and $c' \in O \setminus X$. For the language of $E_0, \dots, E_k$ take a countable elementary substructure $\mathfrak{N}'$ of $\mathfrak{N}$ that contains $A$, $c$ and $c'$. In it each class of $E_{i+1}$ with $i \leq k$ is the union of exactly $\aleph_0$ classes of $E_i$. So, going down from $E_{l-1}$ to $E_0$, we can match classes with classes. This gives an isomorphism from the class of $c$ in $E_{l-1}$ to the class of $c'$ in $E_{l-1}$ that maps $c$ to $c'$. If the two classes are different, exchange them by it and its inverse. If they are equal, use it on this class. Let all other elements be fixed. This is an automorphism of $\mathfrak{N}'$ that fixes $A$ and maps $c$ to $c'$, a contradiction.

   *Upper bounds.* First let $l \geq 1$ and let $C$ be a class of $E_l$. We show by induction on $l$ that its rank is $l$. Let $X, Y \subseteq C$ be disjoint and definable, and choose $k \geq l$ and $A$ for both. One of the two, say $X$, is disjoint from $O$. So $X$ lies in finitely many classes of $E_{l-1}$, and its rank is at most $l - 1$. So $C$ does not contain two disjoint definable sets of rank at least $l$, and $\operatorname{MR}(C) \leq l$. Now let $X, Y \subseteq N$ be disjoint and definable, with $k$ and $A$ for both. By the claim for $l = k + 1$ one of them lies in finitely many classes of $E_k$, so its rank is at most $k$. So there are no two disjoint definable sets of rank at least $\omega$. This gives $\operatorname{MR}(M) = \omega$ and $\operatorname{MD}(M) = 1$.
:::

::: solution exr:morr-product
Let $X$ and $Y$ be defined over $A$. We use @thm:morr-rank-dimension in a saturated enough extension. For $a \in X$ and $b \in Y$
$$ \dim(a, b / A) = \dim(a / A) + \dim(b / A \cup a) \leq \operatorname{MR}(X) + \operatorname{MR}(Y) . $$
Indeed the first term is at most $\operatorname{MR}(X)$, and the second one is at most $\operatorname{MR}(Y)$, since $Y$ is also defined over $A \cup a$. Conversely choose $a \in X$ with $\dim(a/A) = \operatorname{MR}(X)$. Then choose $b \in Y$ with $\dim(b / A \cup a) = \operatorname{MR}(Y)$. For this pair equality holds. So the largest dimension of an element of $X \times Y$ is $\operatorname{MR}(X) + \operatorname{MR}(Y)$.
:::

::: solution exr:morr-separably-closed
If $K$ were perfect, then each finite extension of $K$ would be separable, so there would be no proper one, and $K$ would be algebraically closed. So $K$ is not perfect. By @thm:sepn-perfect-fields its characteristic is a prime $p$, and the map $f(x) = x^p$ is not onto. It is an injective endomorphism of the group $(K, +)$, and it is definable. If $K$ were ω-stable, $f$ would be onto by part 4 of @thm:morr-chains. The chain of the hint shows the reason: apply the injective map $f$ again and again to $K \supsetneq K^p$, and get $K^{p^n} \supsetneq K^{p^{n+1}}$ for each $n$. This is an infinite descending chain of definable subgroups.
:::

::: solution exr:morr-additive-group
Let $H$ be a definable subgroup. It is finite or cofinite. If it is finite, then $H = 0$, since for $h \neq 0$ the elements $h, 2h, 3h, \dots$ are different. If it is cofinite and $H \neq \mathbb{C}$, then a second coset $c + H$ is cofinite as well. But two cofinite subsets of $\mathbb{C}$ meet, and two different cosets do not. So $H = \mathbb{C}$.

Let $f$ be a definable endomorphism. Its kernel and its image are definable subgroups. If the kernel is $\mathbb{C}$, then $f = 0$. Otherwise the kernel is $0$. Then $f$ is injective and its image is not $0$, so the image is $\mathbb{C}$.
:::

::: solution exr:morr-divisible
Let $V$ be a model. For $n \geq 1$ and $x \in V$ there is exactly one $y$ with $ny = x$, since $V$ is divisible and torsion-free. So $V$ is a vector space over $\mathbb{Q}$, where $y = \frac{m}{n} x$ if and only if $ny = mx$. This formula is in the language with $+$ and $0$. So $V$ has the same definable sets as a group and as a vector space. Each nonzero vector space over $\mathbb{Q}$ is a model. By @ex:morr-sm-examples the theory of the nonzero vector spaces over $\mathbb{Q}$ is complete and strongly minimal. So $T$ is complete, and each definable subset of a model is finite or cofinite.

The elements of the span of $A$ over $\mathbb{Q}$ are definable over $A$. The elements outside the span $W$ all have the same type over $A$, and in a model $V$ with $V \neq W$ there are infinitely many of them. So they are not algebraic, and $\operatorname{acl}(A)$ is the span of $A$. The countable models are the spaces of dimension $1, 2, 3, \dots$ and $\aleph_0$, so there are $\aleph_0$ of them.
:::

::: solution exr:morr-domain
Let $a \in R$ with $a \neq 0$. The map $x \mapsto ax$ is a definable endomorphism of the group $(R, +)$. It is injective, since $R$ has no zero divisors. By part 4 of @thm:morr-chains it is onto. So there is a $b$ with $ab = 1$. So each nonzero element has an inverse, and $R$ is a field. By @thm:morr-macintyre it is algebraically closed.
:::

::: solution exr:morr-centralizers
1. $C(S)$ is the intersection of the groups $C(\{s\})$ for $s \in S$. Each of them is definable, by the formula $xs = sx$. By part 3 of @thm:morr-chains finitely many of them have the same intersection.
2. Since $S$ is abelian, $S \subseteq C(S)$. A larger set has a smaller centralizer, so $C(C(S)) \subseteq C(S)$. Let $x, y \in C(C(S))$. Then $y \in C(S)$, and $x$ commutes with each element of $C(S)$, so $xy = yx$. So $C(C(S))$ is abelian. It is definable by part 1. Each $s \in S$ commutes with each element of $C(S)$, so $S \subseteq C(C(S))$.
:::

::: solution exr:morr-reineke
By @prop:morr-connected-degree the degree of $G$ is $1$, so $G$ is strongly minimal by @prop:morr-sm-tests. So each definable subset of $G$ is finite or cofinite. A proper definable subgroup is not cofinite, since it has a second coset. So it is finite. Suppose that $G$ is not abelian.

1. The center $Z$ is a proper definable subgroup, so it is finite. For $a \notin Z$ the same is true for $C(a) \neq G$.
2. Let $a \notin Z$. The class $a^G = \{g^{-1} a g : g \in G\}$ is definable, and $g \mapsto g^{-1} a g$ has as fibers cosets of the finite group $C(a)$. So $a^G$ is infinite, and so it is cofinite. Two cofinite sets meet, and two classes that meet are equal. So all elements outside $Z$ are in one class.
3. Suppose that $a^2 \in Z$ for some $a \notin Z$. By part 2 the square of each element outside $Z$ is in $Z$, and so is the square of each element of $Z$. So in the group $G/Z$ each element has the square $1$, and such a group is abelian. So $g^{-1} a g \in aZ$ for each $g \in G$. The set $aZ$ is finite, but the class of $a$ is infinite, a contradiction.
4. Let $a \notin Z$. Then $a^{-1} \notin Z$, so by part 2 there is a $b$ with $b^{-1} a b = a^{-1}$. If $b \in Z$, then $a = a^{-1}$ and $a^2 = 1 \in Z$, against part 3. So $b \notin Z$, and $b^2 \notin Z$ by part 3. By part 2 the elements $b$ and $b^2$ are conjugate, so the finite groups $C(b)$ and $C(b^2)$ have the same number of elements. Since $C(b) \subseteq C(b^2)$, they are equal. Now $b^{-2} a b^2 = b^{-1} a^{-1} b = a$, so $a \in C(b^2) = C(b)$. Then $a^{-1} = b^{-1} a b = a$, so $a^2 = 1$, against part 3. So $G$ is abelian.
:::

::: solution exr:morr-fiber-rank
Let $X$, $Y$ and $f$ be defined over $A$. By @prop:morr-rank-definable the statement "each fiber over $Y$ has rank $k$" is a first-order condition. So it passes to elementary extensions, and we work in a saturated enough one. Let $a \in X$ and $b = f(a)$. Then $b \in \operatorname{acl}(A \cup a)$, so
$$ \dim(a / A) = \dim(a, b / A) = \dim(b / A) + \dim(a / A \cup b) . $$
The first term is at most $\operatorname{MR}(Y)$. The second one is at most $k$, since $a$ lies in the fiber over $b$, which is defined over $A \cup b$. So $\operatorname{MR}(X) \leq \operatorname{MR}(Y) + k$ by @thm:morr-rank-dimension. Conversely choose $b \in Y$ with $\dim(b/A) = \operatorname{MR}(Y)$, and then $a$ in the fiber over $b$ with $\dim(a / A \cup b) = k$. This gives equality.

Let $f$ map the matrix with the rows $(a, b)$ and $(c, d)$ to $(a, b)$. The image is $\mathbb{C}^2 \setminus \{(0, 0)\}$, of rank $2$. The fiber over $(a, b)$ is the line $ad - bc = 1$ in the plane of $(c, d)$, of rank $1$. So $\operatorname{MR}(\operatorname{SL}_2(\mathbb{C})) = 3$.
:::

::: solution exr:morr-abelian-subgroup
1. The pairs of rank and degree are ordered by the rank first, and each nonempty set of such pairs has a least element. So $H$ exists. By part 1 of @thm:morr-chains a proper definable subgroup of $H$ has a smaller pair, so by the choice of $H$ it is finite. A definable subgroup of finite index in the infinite group $H$ is infinite, so it is $H$. So $H$ is connected.
2. If $H$ is not abelian, then $Z$ is a proper definable subgroup of $H$, so it is finite. For $a \in H \setminus Z$ the centralizer of $a$ in $H$ is a proper definable subgroup, so it is finite. The map $h \mapsto h^{-1} a h$ from $H$ onto the class of $a$ has cosets of this group as fibers. So by part 6 of @prop:morr-rank-rules the class has the rank of $H$.
3. By @prop:morr-connected-degree the degree of $H$ is $1$. So $H$ does not contain two disjoint definable sets of the rank of $H$. So any two classes of elements outside $Z$ meet, and then they are equal.
4. We have now the first two parts of @exr:morr-reineke for the group $H$, and the classes outside $Z$ are infinite. Parts 3 and 4 of its solution use only these facts. So they give a contradiction, and $H$ is an infinite definable abelian subgroup of $G$.
:::

::: solution exr:morr-lean
The finite set in the third property is a `Finset`. All five fields (the first property has two) follow from lemmas of Mathlib. The proof was checked with Lean and Mathlib on our test machine.

```lean
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas

structure F8.Pregeometry (X : Type*) where
  cl : Set X → Set X
  subset_cl : ∀ B, B ⊆ cl B
  cl_cl : ∀ B, cl (cl B) = cl B
  mono : ∀ B C, B ⊆ C → cl B ⊆ cl C
  finitary : ∀ B c, c ∈ cl B → ∃ B₀ : Finset X, (B₀ : Set X) ⊆ B ∧ c ∈ cl B₀
  exchange : ∀ B b c, c ∈ cl (insert b B) → c ∉ cl B → b ∈ cl (insert c B)

def F8.spanPregeometry (K V : Type*) [Field K] [AddCommGroup V] [Module K V] :
    F8.Pregeometry V where
  cl B := Submodule.span K B
  subset_cl _ := Submodule.subset_span
  cl_cl _ := congrArg _ Submodule.span_span
  mono _ _ h := Submodule.span_mono h
  finitary _ _ h := Submodule.mem_span_finite_of_mem_span h
  exchange _ _ _ h h' := mem_span_insert_exchange h h'
```
:::
