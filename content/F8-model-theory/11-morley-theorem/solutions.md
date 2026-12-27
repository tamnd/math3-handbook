---
title: Solutions
---

## Check yourself

::: answer chk:mcat-opening

1. $I(T, \aleph_0) = 1$, since all three classes have size $\aleph_0$. In size $\aleph_1$ each class has size $\aleph_0$ or $\aleph_1$, and at least one has size $\aleph_1$. The number of the classes of size $\aleph_1$ is $1$, $2$ or $3$. So $I(T, \aleph_1) = 3$.
2. The spaces of the dimensions $1, 2, 3, \dots$ and $\aleph_0$ all have $\aleph_0$ elements. A space with $\aleph_1$ elements has a basis with $\aleph_1$ elements.
3. The first and the third. Steps 2 and 4 use only that $T$ is ω-stable without Vaughtian pairs.
:::

::: answer chk:mcat-ehrenfeucht-mostowski

1. For the formulas of $\mathcal{L}$ the set $\langle X \rangle$ contains a witness whenever there is one, so it is an elementary substructure for the language $\mathcal{L}$. For a formula that contains the new functions there is no function that gives a witness. So $\langle X \rangle$ can fail to be an elementary substructure for the larger language.
2. It has size $\aleph_1$, by part 2 of @thm:mcat-ehrenfeucht-mostowski.
3. A finite ordinal $j$ has the place "equal to $j$". An infinite ordinal is above all elements of $X$ and has the place $\infty$. So there are $\aleph_0$ places. The place "directly below $x$" does not occur.
4. For the least element $x \in X$ with $x \geq j_k$. It gives a name to the gap in which $j_k$ lies. Without least elements a gap is a cut, and a countable set can have $2^{\aleph_0}$ cuts.
:::

::: answer chk:mcat-omega-stable

1. The realizations must fit into a model of size $\kappa$. We know that $\aleph_1 \leq \kappa$, but we do not know that $2^{\aleph_0} \leq \kappa$.
2. No. For each set $P$ of primes there is a type over $\emptyset$ that says for each prime $p$ if $p$ divides $x$, as in @ex:mcat-not-stable. So $S_1(\emptyset)$ is uncountable, and the theory is not ω-stable.
3. The third step. One infinite class can stay the same while the model grows.
:::

::: answer chk:mcat-prime

1. The set $A$ itself. Each infinite subset of a set is an elementary substructure, by @thm:morr-dimension-model. So a partial elementary map $f \colon A \to N$ is already an elementary embedding of $A$.
2. When we choose the image of $a_\alpha$, the map $f_\alpha$ is already defined on $A_\alpha$. The new map must keep formulas that contain $a_\alpha$ together with earlier elements $a_\beta$. So the image has to have the right type over all of $f_\alpha(A_\alpha)$.
3. A set $B \subseteq M$ with fewer than $\kappa$ elements must lie in one $M_\alpha$ with $\alpha < \kappa$. For $\kappa = \aleph_\omega$ a countable set $B$ can have elements that enter at the steps $\aleph_0, \aleph_1, \aleph_2, \dots$, and then it lies in no $M_\alpha$.
:::

::: answer chk:mcat-vaughtian

1. If $\varphi(\mathfrak{M})$ has $k$ elements, then "$\varphi$ has exactly $k$ solutions" is an $\mathcal{L}(M)$-sentence that is true in $\mathfrak{M}$ and so in $\mathfrak{N}$. Since $\varphi(\mathfrak{M}) \subseteq \varphi(\mathfrak{N})$, the sets are equal.
2. Let $\mathfrak{M}$ have $\aleph_0$ classes of size $\aleph_0$, let $\mathfrak{N}$ be $\mathfrak{M}$ with one more class of size $\aleph_0$, and let $\varphi(x)$ be $x \mathrel{E} a$ with $a \in M$. The solution of @exr:mcat-which-pairs shows $\mathfrak{M} \preccurlyeq \mathfrak{N}$.
3. Item 1 puts into $M'$ a tuple with the type of each given tuple of $N'$. The other direction holds since $\mathfrak{M}' \preccurlyeq \mathfrak{N}'$.
4. The union after $\omega_1$ steps is uncountable, so it is not isomorphic to the countable model $\mathfrak{M}$. Then we cannot put a copy of the pair on top of it.
:::

::: answer chk:mcat-stretch

1. The formula $\varphi(x) \wedge \neg (x \neq m)$ has at most one solution, so it is not large.
2. In a countable model no formula is large, so there is no place to start. The lemma is even false for each countable $\mathfrak{M}$: the countable set of the formulas $x \neq m$ for $m \in M$ is realized in each proper extension and not in $\mathfrak{M}$.
3. An isomorphism maps the countable set $\varphi(\mathfrak{K})$ to a set that is defined by the same formula with other parameters. We do not know these parameters. So the comparison works only if no choice of parameters gives a countably infinite set.
:::

::: answer chk:mcat-strongly-minimal

1. For $y \neq 0$ there are two solutions, $y$ and $2y$, and for $y = 0$ there is one. The set is never infinite, so $n$ must be at least $2$, and $n = 2$ has the property.
2. That $T$ is ω-stable gives the prime model, and it gives the ranks and degrees among which we choose the least. That there is no Vaughtian pair gives the number $n$, which carries a splitting from $\mathfrak{N}$ to $\mathfrak{M}_0$.
3. The four elements $10$, $12$, $30$ and $32$, which stand above $20$.
:::

::: answer chk:mcat-theorem

1. Part 1 uses it directly. Part 2 uses part 1 two times: to see that $\mathfrak{M}$ is constructed over $A$, and to see that $G$ is onto. Part 3 uses part 1 once. Also the formula $\varphi(x, a)$ comes from @prop:mcat-minimal-formula, which uses it.
2. Two models can embed elementarily into each other and still not be isomorphic. For example, the orders $\mathbb{R}$ and $\mathbb{R} \setminus \{0\}$ are dense without endpoints. Each embeds into the other, and all embeddings are elementary. But in $\mathbb{R}$ each nonempty bounded set has a least upper bound, and in $\mathbb{R} \setminus \{0\}$ the set of the negative numbers has none.
3. They are isomorphic by the theorem. The sets cannot be equal, since then $\mathfrak{M}$ would be a proper elementary substructure of $\mathfrak{N}$ that contains $D(\mathfrak{N}, a')$ and $a'$, against part 1 of @lem:mcat-dimension-decides.
:::

::: answer chk:mcat-beyond

1. In all infinite sizes. It is categorical in $\aleph_0$ because it has one countable model.
2. No. By @thm:mcat-one-or-all the number of countable models would be $1$ or $\aleph_0$.
3. A space of dimension $d \geq 1$ has size $\aleph_1$ if and only if $d \leq \aleph_1$. So the dimensions are $1, 2, 3, \dots, \aleph_0, \aleph_1$, and there are $\aleph_0$ spaces. This is no contradiction, since the language has size $\aleph_1$, and the theorem speaks about sizes above $\lvert \mathcal{L} \rvert$.
:::

## Exercises

::: solution exr:mcat-which-pairs

1. *No.* An infinite definable subset of a set $M$ in one variable is cofinite, so each new element lies in it. For all numbers of variables use @thm:mcat-baldwin-lachlan: the theory is categorical in each uncountable size, so it has no Vaughtian pair.
2. *Yes.* Let $\mathfrak{M}$ be the rational numbers $x < 1$ and $\mathfrak{N} = \mathbb{Q}$. Both are dense orders without endpoints, and this theory has quantifier elimination, so $\mathfrak{M} \preccurlyeq \mathfrak{N}$. The formula $x < 0$ defines the same infinite set in both.
3. *Yes.* Let $\mathfrak{M}$ have $\aleph_0$ classes of size $\aleph_0$, and let $\mathfrak{N}$ have one more such class $C$. We use the test of Tarski and Vaught. Let $\mathfrak{N} \models \psi(c, b)$ with $b$ in $M$ and $c \in C$. Let $C'$ be a class of $\mathfrak{M}$ that contains no entry of $b$. A permutation of $N$ that exchanges $C$ and $C'$ and fixes all other points is an automorphism that fixes $b$. It maps $c$ into $M$, and the image satisfies $\psi(x, b)$. So $\mathfrak{M} \preccurlyeq \mathfrak{N}$. For $a \in M$ the formula $x \mathrel{E} a$ defines the same infinite set in both.
4. *No*, since $\operatorname{ACF}_0$ is categorical in each uncountable size (@cor:mcat-no-pair).
5. *No*, for the same reason (@ex:mcat-group-four).
:::

::: solution exr:mcat-two-classes-count

1. A model is determined by the sizes $\lambda \leq \mu$ of the classes, and its size is $\mu$. For $\aleph_1$ the pairs are $(\aleph_0, \aleph_1)$ and $(\aleph_1, \aleph_1)$. For $\aleph_3$ they are $(\aleph_0, \aleph_3)$, $(\aleph_1, \aleph_3)$, $(\aleph_2, \aleph_3)$ and $(\aleph_3, \aleph_3)$.
2. The three sizes, in increasing order, are $(\aleph_0, \aleph_0, \aleph_1)$, $(\aleph_0, \aleph_1, \aleph_1)$ or $(\aleph_1, \aleph_1, \aleph_1)$. So there are three models.
:::

::: solution exr:mcat-two-sides
The theory of dense linear orders without endpoints is $\aleph_0$-categorical by Cantor's theorem. It is not ω-stable, so by @thm:mcat-omega-stable it is not categorical in any uncountable size. The theory of two infinite classes is a second example.

The theory $\operatorname{ACF}_0$ is $\kappa$-categorical for each uncountable $\kappa$. It is not $\aleph_0$-categorical, since the algebraic closures of $\mathbb{Q}$ and of $\mathbb{Q}(t)$ are countable and have the transcendence degrees $0$ and $1$.

The last question is answered by Morley's theorem, @thm:mcat-morley.
:::

::: solution exr:mcat-vector-prime
*Over $\mathbb{Q}$.* Suppose that $A$ contains a vector $v \neq 0$. Then the span $W$ of $A$ is infinite, and it is its own algebraic closure. So $W$ is the universe of an elementary substructure (part 3 of @thm:morr-dimension-model). Each element of $W$ is the value $t(b)$ of a term on elements $b$ of $A$. So its type over $A$, and over each larger set, is isolated by $x = t(b)$. If we list the elements of $W \setminus A$ in any order, we see that $W$ is constructed over $A$. So $W$ is the prime model over $A$.

If $A \subseteq \{0\}$, choose any $v \neq 0$. All nonzero vectors have the same type over $\emptyset$, by a linear automorphism. So the formula $x \neq 0$ isolates the type of $v$. Then $\mathbb{Q} v$ is constructed over $A$: first $v$, then the multiples of $v$. The prime model is a space of dimension $1$.

*Over $\mathbb{F}_2$.* If $A$ is infinite, then its span is infinite, and it is the prime model as before. If $A$ is finite, its span is finite and is not a model. Let $W$ be a space of dimension $\aleph_0$ that contains $A$, and list its elements as $w_0, w_1, \dots$. The type of $w_i$ over the finite set $A \cup \{w_j : j < i\}$ is isolated. Let $U$ be the finite span of this set. If $w_i \in U$, use a term. If not, use the formula "$x \neq u$ for each $u \in U$", since all vectors outside $U$ have the same type over $U$. So $W$ is constructed over $A$, and the prime model has dimension $\aleph_0$.
:::

::: solution exr:mcat-skolem-rationals

1. The Skolem axiom asks only that $x < f(x)$ if some $y$ with $x < y$ exists. This holds for $f(x) = x + 1$. The map $g(x) = 2x$ is an automorphism of $(\mathbb{Q}, <)$. If the graph of $f$ were definable without parameters, then $g$ would map the graph to itself, and $g(f(x)) = f(g(x))$ for all $x$. But $g(f(x)) = 2x + 2$ and $f(g(x)) = 2x + 1$.
2. For the formula $\varphi(x, y) = (y = y)$ each element is a witness. So every function $h \colon \mathbb{Q} \to \mathbb{Q}$ is a Skolem function for it. Let $h(x) = 0$ for $x \in S$ and $h(x) = 1$ for $x \notin S$. Then the formula $h(x) = 0$ defines $S$ with the parameter $0$. The functions for the other formulas can be chosen in any allowed way. So there is a Skolem expansion of $(\mathbb{Q}, <)$ in which $S$ is definable. In $(\mathbb{Q}, <)$ itself only the finite unions of intervals and points are definable.
:::

::: solution exr:mcat-continuum-types
Let $(a_r)_{r \in \mathbb{R}}$ be the sequence that generates $\mathfrak{M}$. The formula $x_1 < x_2$ is true of $(b_m, b_n)$ for all $m < n$. So by @thm:cpct-indiscernibles we have $a_r < a_s$ for all $r < s$. Let $A = \{a_q : q \in \mathbb{Q}\}$, a countable set. For two real numbers $r < s$ there is a rational $q$ with $r < q < s$. The formula $x < a_q$ is true of $a_r$ and false of $a_s$. So the elements $a_r$ with $r \in \mathbb{R}$ have $2^{\aleph_0}$ different types over $A$. There are no more than $2^{\aleph_0}$ types over a countable set in a countable language.

There is no contradiction, since $(\mathbb{R}, <)$ is not a well-order. For example, the set of the rationals $q > \sqrt{2}$ has no least element, so $a_{\sqrt{2}}$ has no place that is named by one element of $A$.
:::

::: solution exr:mcat-definable-size

1. Let $\varphi(x, b)$ define an infinite set $X$ in $\mathfrak{M}$, and suppose that $\lvert X \rvert < \lvert M \rvert$. By @thm:mstr-downward there is $\mathfrak{M}_1 \preccurlyeq \mathfrak{M}$ that contains the entries of $b$ and of all elements of $X$ and has at most $\lvert X \rvert + \aleph_0 < \lvert M \rvert$ elements. So $M_1 \neq M$, and $\varphi(\mathfrak{M}_1, b) = X = \varphi(\mathfrak{M}, b)$. This is a Vaughtian pair. By @cor:mcat-no-pair there is none, a contradiction.
2. If $T$ had a Vaughtian pair, then by @thm:mcat-two-cardinal there would be a model of size $\aleph_1$ with a countably infinite definable set. This is against the hypothesis. So $T$ is ω-stable without Vaughtian pairs, and by @thm:mcat-baldwin-lachlan it is $\lambda$-categorical for each uncountable $\lambda$.
:::

::: solution exr:mcat-indiscernible-prime
*Independence.* Suppose that the $a_i$ are not algebraically independent. Let $n \geq 1$ be the least number such that some polynomial $h \neq 0$ in $\mathbb{Q}[X_1, \dots, X_n]$ satisfies $h(a_{i_1}, \dots, a_{i_n}) = 0$ for some $i_1 < \dots < i_n$. The equation $h(x_1, \dots, x_n) = 0$ is a formula. By indiscernibility $h(a_{j_1}, \dots, a_{j_n}) = 0$ for all $j_1 < \dots < j_n$. Write
$$ h = \sum_k h_k(X_1, \dots, X_{n-1}) \, X_n^k . $$
Some $h_k$ is not $0$. By the choice of $n$ we have $h_k(a_0, \dots, a_{n-2}) \neq 0$. (For $n = 1$ this is a nonzero number.) So $h(a_0, \dots, a_{n-2}, X)$ is a nonzero polynomial in one variable. But all $a_j$ with $j \geq n - 1$ are roots of it, and these are infinitely many. This is a contradiction.

*The prime model.* Let $k = \mathbb{Q}(a_0, a_1, a_2, \dots)$, and let $L$ be its algebraic closure in $K$. The field $L$ is algebraically closed, so $L \preccurlyeq K$. It is countable. As in @ex:mcat-acf-prime, list the elements outside $A = \{a_i : i \in \mathbb{N}\}$. Each is algebraic over $k$, so it has an isolated type over $A$ and the earlier ones. So $L$ is constructed over $A$ and is the prime model over $A$. The $a_i$ are a transcendence basis of $L$, so the transcendence degree is $\aleph_0$.
:::

::: solution exr:mcat-successor

1. In a model $S$ is a bijection without finite cycles. So the model is a disjoint union of chains, each isomorphic to $(\mathbb{Z}, S)$, and it is determined by the number $\nu \geq 1$ of its chains. By @ex:morr-dimensions each $\nu \geq 1$ occurs. A model with $\nu$ chains has $\nu \cdot \aleph_0$ elements. So the countable models have $1, 2, 3, \dots$ or $\aleph_0$ chains, and there are $\aleph_0$ of them. A model of size $\aleph_1$ has $\aleph_1$ chains, so there is one.
2. The prime model is $(\mathbb{Z}, S)$, with one chain. Let $\mathfrak{M}$ be a model and $A \subseteq M$ not empty. The union $U$ of the chains that meet $A$ is the algebraic closure of $A$, and it is infinite. So $U$ is an elementary substructure by part 3 of @thm:morr-dimension-model. Each element of $U$ has the form $S^k(a)$ or $S^{-k}(a)$ with $a \in A$ and $k \in \mathbb{N}$, so a formula $x = S^k(a)$ or $S^k(x) = a$ isolates its type. So $U$ is constructed over $A$ and is the prime model over $A$. For $A = \emptyset$ take one element $c$ of $\mathbb{Z}$ first. All elements of a model have the same type over $\emptyset$, since the shifts of chains and the exchanges of two chains are automorphisms. So $x = x$ isolates the type of $c$, and $\mathbb{Z}$ is constructed over $\emptyset$.
:::

::: solution exr:mcat-chain-classes

1. *The models.* The set is divided into chains, copies of $(\mathbb{Z}, S)$, and each class of $E$ is a union of chains. There are infinitely many classes. So a model is determined by the following data: for each cardinal $\nu \geq 1$ the number of the classes with exactly $\nu$ chains. Call a countable model *full* if it has $\aleph_0$ classes and each class has $\aleph_0$ chains. All full models are isomorphic.

   *Each countable model $\mathfrak{M}$ has a full elementary extension.* For $a \in M$ consider the formulas $x \mathrel{E} a$ and $S^k(x) \neq b$, $x \neq S^k(b)$ for all $b \in M$ and $k \in \mathbb{N}$. Finitely many of them have a solution $S^l(a)$ with large $l$. So this is a partial type. By @prop:mtyp-realize a countable elementary extension of $\mathfrak{M}$ has in the class of each $a \in M$ a new chain. If we repeat this $\omega$ times, the union has $\aleph_0$ chains in each class. So it is full.

   *Complete.* Each model of $T$ is infinite and has a countable elementary substructure. Any two countable models are elementarily equivalent to the full model. So all models are elementarily equivalent.

   *ω-stable.* Each countable set lies in a countable model $\mathfrak{W}$, so it is enough to show that $S_1(W)$ is countable. Let $p, q \in S_1(W)$ be types of new elements. There is a countable elementary extension $\mathfrak{N}$ of $\mathfrak{W}$ with realizations $c$ of $p$ and $d$ of $q$, and we may suppose that $\mathfrak{N}$ is full. The chains of $c$ and $d$ do not meet $W$. If $c$ and $d$ lie in the class of the same $w \in W$, then the exchange of their chains that maps $c$ to $d$, or a shift of one chain, is an automorphism that fixes $W$. So $p = q$. Suppose that neither $c$ nor $d$ lies in the class of an element of $W$. If their classes are different, both have $\aleph_0$ chains. An exchange of these two classes that maps $c$ to $d$ is an automorphism that fixes $W$. If they are in the same class, exchange chains or shift. So again $p = q$. Hence $S_1(W)$ has one type for each $w \in W$, one for each class of $\mathfrak{W}$ and one more.
2. For each nonempty set $Y \subseteq \{1, 2, 3, \dots\}$ let $\mathfrak{M}_Y$ have $\aleph_0$ classes with exactly $n$ chains for each $n \in Y$, and no other classes. This is a countable model of $T$. From $\mathfrak{M}_Y$ we get $Y$ back as the set of the numbers of chains in a class. So there are at least $2^{\aleph_0}$ countable models. A countable language has at most $2^{\aleph_0}$ structures with the universe $\mathbb{N}$.
3. Let $\mathfrak{M}$ be full, and let $\mathfrak{N}$ be $\mathfrak{M}$ with one more class $C$ of $\aleph_0$ chains. As in the solution of @exr:mcat-which-pairs, an exchange of $C$ with a class of $\mathfrak{M}$ that contains no entry of a given tuple $b$ shows $\mathfrak{M} \preccurlyeq \mathfrak{N}$. For $a \in M$ the infinite set defined by $x \mathrel{E} a$ is the same in both.
:::

::: solution exr:mcat-finite-classes

1. Suppose that $\chi(y)$ says this in all models of $T$. In $\mathfrak{M}$ all classes are finite, so $\mathfrak{M} \models \forall y \, \neg \chi(y)$. This sentence lies in $T$, so no model of $T$ has an infinite class. Now add a constant $c$, and let $\Sigma$ be $T$ with the sentences "the class of $c$ has at least $k$ elements" for all $k$. A finite part of $\Sigma$ is true in $\mathfrak{M}$ if $c$ is an element of a large class. By compactness $T$ has a model with an infinite class. This is a contradiction.
2. In the same way, with two constants $c_1, c_2$ and the sentence $\neg (c_1 \mathrel{E} c_2)$, there is a model $\mathfrak{M}_1$ of $T$ with two different infinite classes $C_1$ and $C_2$. Let $\mathfrak{N}$ be $\mathfrak{M}_1$ with one new point $d$ in the class $C_2$. Let $\mathfrak{N} \models \psi(d, b)$ with $b$ in $M_1$. Take $d' \in C_2$ that is not an entry of $b$. The transposition of $d$ and $d'$ is an automorphism of $\mathfrak{N}$ that fixes $b$, so $\mathfrak{N} \models \psi(d', b)$. By the test of Tarski and Vaught $\mathfrak{M}_1 \preccurlyeq \mathfrak{N}$. The formula $x \mathrel{E} c_1$ defines the infinite set $C_1$ in both. This is a Vaughtian pair.
:::

::: solution exr:mcat-one-predicate
A structure is determined by the sizes $\lambda$ of $P$ and $\mu$ of its complement, and it is infinite if one of them is infinite. For each $n \in \mathbb{N}$ let $T_{n, \infty}$ say that $P$ has exactly $n$ elements and the complement is infinite. Let $T_{\infty, n}$ say the same with the two sets exchanged, and let $T_{\infty, \infty}$ say that both sets are infinite. Each infinite structure is a model of exactly one of these theories. Each theory has no finite models, and it has one countable model. So it is complete by @thm:mstr-vaught. These are all complete theories with infinite models.

- $T_{n, \infty}$ and $T_{\infty, n}$: in a model of infinite size $\kappa$ the infinite set has size $\kappa$. So they are categorical in each infinite size, and have one model of size $\aleph_1$.
- $T_{\infty, \infty}$: a model of size $\kappa$ is a pair $(\lambda, \mu)$ of infinite cardinals with maximum $\kappa$. For $\kappa = \aleph_0$ there is one pair. For $\kappa = \aleph_1$ there are three: $(\aleph_0, \aleph_1)$, $(\aleph_1, \aleph_0)$ and $(\aleph_1, \aleph_1)$. For each uncountable $\kappa$ the pairs $(\aleph_0, \kappa)$ and $(\kappa, \kappa)$ are different. So the theory is categorical only in $\aleph_0$.

For two infinite classes of an equivalence relation the number is $2$ and not $3$, because $E$ does not tell the two classes apart.
:::

::: solution exr:mcat-not-complete

1. Let $T'$ be $T$ together with the sentences "there are at least $n$ elements" for all $n \in \mathbb{N}$. The models of $T'$ are the infinite models of $T$. So $T'$ has a model and no finite models, and it is $\kappa$-categorical. By @thm:mstr-vaught it is complete. By @thm:mcat-morley it is $\lambda$-categorical for each uncountable $\lambda$. The models of $T$ of size $\lambda$ are the models of $T'$ of size $\lambda$. So $T$ is $\lambda$-categorical.
2. Let $T$ be the theory of all vector spaces over $\mathbb{F}_2$. It is categorical in each infinite size. It has the models $0$ and $\mathbb{F}_2$, and the sentence $\forall x \, (x = 0)$ is true in one and false in the other. So $T$ is not complete.
:::

::: solution exr:mcat-atomic

1. By part 1 of @thm:mcat-prime-over there is $\mathfrak{M}_1 \preccurlyeq \mathfrak{M}$ that contains $A$ and is constructed over $A$. The identity of $A$ is a partial elementary map from $\mathfrak{M}$ to $\mathfrak{M}_1$. Since $\mathfrak{M}$ is prime over $A$, the identity extends to an elementary embedding $g \colon \mathfrak{M} \to \mathfrak{M}_1$ that fixes $A$. Let $b$ be a finite tuple in $M$. For each $\mathcal{L}(A)$-formula $\psi$ we have $\mathfrak{M} \models \psi(b)$ if and only if $\mathfrak{M}_1 \models \psi(g(b))$. So $\operatorname{tp}(b / A) = \operatorname{tp}(g(b) / A)$, and this type is isolated by part 3 of @thm:mcat-prime-over.
2. Expand both models by constants for the elements of $A$. The language $\mathcal{L}(A)$ is countable. The identity of $A$ is partial elementary, so $\mathfrak{M}_A$ and $\mathfrak{N}_A$ are models of the same complete theory. Both are countable by part 4 of @thm:mcat-prime-over. By part 1 both are atomic. By @thm:omty-prime-atomic two countable atomic models of a complete theory in a countable language are isomorphic. An isomorphism of the expanded structures fixes each element of $A$.
:::

::: solution exr:mcat-rank-two
*Cosets.* The group $N_2$ is strongly minimal by @ex:morr-components. The definable bijection $x \mapsto x + w$ maps it to the coset $w + N_2$, also in each elementary extension. So each coset is strongly minimal. A definable set that differs from a strongly minimal set by finitely many elements is strongly minimal, since finite sets have rank at most $0$ and do not change rank $1$ and degree $1$.

*No other sets.* Let $X \subseteq N$ be strongly minimal, defined by a formula $\varphi$ over $N$. The automorphisms of the example work over every model. So $S_1(N)$ contains the type of each $w \in N$ and two other kinds of types. For each coset $w + N_2$ there is one type $p_w$, which says that $x \in w + N_2$ and $x \neq n$ for all $n \in N$. And there is one type $q$ of the elements outside all cosets of elements of $N$. The set $X$ is infinite. So $\varphi$ together with $x \neq n$ for all $n \in N$ is a partial type, and $\varphi$ lies in some $p_w$ or in $q$.

*The type $q$ is not possible.* Suppose that $\varphi \in q$. Let $\mathfrak{N}' \succcurlyeq \mathfrak{N}$ contain a realization $c$ of $q$, and let $N'_2 = \{x \in N' : 2x = 0\}$. Take $w \in N \setminus N_2$. The cosets $c + N'_2$ and $c + w + N'_2$ are different, and neither contains an element of $N$. So all their elements have the type $q$ and satisfy $\varphi$. Thus $\varphi(\mathfrak{N}')$ contains two disjoint infinite definable sets. This contradicts that $\varphi$ is strongly minimal.

So $\varphi \in p_w$ for some $w \in N$. Then $X \cap (w + N_2)$ is infinite, since otherwise $p_w$ would contain $\neg \varphi$. Both $X$ and $w + N_2$ are strongly minimal, and an infinite definable subset of each is cofinite in it. So $X \setminus (w + N_2)$ and $(w + N_2) \setminus X$ are finite.
:::

::: solution exr:mcat-lindstrom
*Step 1: the model of size $\kappa$ is existentially closed.* The theory $T$ is inductive (@def:cpct-inductive-theory). Let $\mathfrak{M}$ be a model of $T$ of size $\kappa$. By @thm:qelm-existentially-closed there is an existentially closed model $\mathfrak{N} \supseteq \mathfrak{M}$ of $T$ with $\lvert N \rvert \leq \kappa + \lvert \mathcal{L} \rvert = \kappa$. So $\lvert N \rvert = \kappa$. Since $T$ is $\kappa$-categorical, each model of size $\kappa$ is isomorphic to $\mathfrak{N}$, and so it is existentially closed.

*Step 2: every model is existentially closed.* Suppose that $\mathfrak{K} \subseteq \mathfrak{M}$ are models of $T$, and that a primitive formula $\exists y \, \theta(a, y)$ with $a$ in $K$ is true in $\mathfrak{M}$ and false in $\mathfrak{K}$. Add to $\mathcal{L}$ a unary predicate $P$, constants $c$ for the tuple $a$ and constants $d_i$ for $i < \kappa$. Let $\Sigma$ contain the following sentences:

- the axioms of $T$, and for each axiom $\forall x \, \exists y \, \chi(x, y)$ of $T$ the sentence with all quantifiers restricted to $P$;
- $P$ contains the constants of $\mathcal{L}$ and the entries of $c$, and it is closed under the functions of $\mathcal{L}$;
- $\exists y \, \theta(c, y)$, and no tuple $y$ with entries in $P$ satisfies $\theta(c, y)$;
- $P(d_i)$ and $d_i \neq d_j$ for all $i \neq j$.

A finite part of $\Sigma$ mentions finitely many $d_i$. It is true in $\mathfrak{M}$ with $P = K$ and $c = a$, since $K$ is infinite. By compactness $\Sigma$ has a model. The language has size $\kappa$, so by @thm:mstr-downward there is a model $\mathfrak{M}'$ of size at most $\kappa$. Let $K'$ be the set $P$ in it. It is the universe of a substructure $\mathfrak{K}'$, which is a model of $T$. The $d_i$ show that $\lvert K' \rvert = \kappa$. The formula $\theta$ is quantifier-free, so it has the same meaning in $\mathfrak{K}'$ and in $\mathfrak{M}'$. So $\exists y \, \theta(c, y)$ is true in $\mathfrak{M}'$ and false in $\mathfrak{K}'$. This contradicts step 1.

*Step 3.* By step 2 each model of $T$ is existentially closed in each larger model of $T$. By Robinson's test (@thm:qelm-robinson-test) $T$ is model complete.
:::

::: solution exr:mcat-infinitely-many
The theory is ω-stable without Vaughtian pairs. The proof of @lem:mcat-dimension-decides uses only that the formula is strongly minimal and has its parameters in the prime model. So it holds for $\varphi(x)$, with the empty tuple as $a$.

1. An isomorphism maps $D(\mathfrak{M})$ to $D(\mathfrak{N})$ and bases to bases. Conversely, equal dimensions give an isomorphism by part 2 of the lemma.
2. Let $\mathfrak{K}$ be an uncountable model. By part 3 of the lemma $D(\mathfrak{K})$ has an uncountable basis. Let $\mathfrak{M} \preccurlyeq \mathfrak{K}$ be countable and contain $\aleph_0$ elements of it. An infinite subset of an independent set is independent, and so $\dim \mathfrak{M} = \aleph_0$. If all countable models had dimension $\aleph_0$, then by 1 all of them would be isomorphic, and $T$ would be $\aleph_0$-categorical. So some countable model has a finite dimension.
3. Each element of $D(\mathfrak{M})$ is algebraic over a basis $B_0$, and $\lvert B_0 \rvert = m$. The set $D(\mathfrak{M})$ is infinite, since $\varphi$ is strongly minimal.
4. Suppose that a formula $\theta(x)$ over $B$ isolates $q$. We may suppose that $\theta$ implies $\varphi$. The formula $\theta$ has infinitely many solutions in $\mathfrak{N}$: otherwise all solutions of $\theta$ would be algebraic over $B$, and $q$ contains the negation of each formula over $B$ with finitely many solutions. Since $\varphi$ is strongly minimal, all but finitely many elements of $D(\mathfrak{N})$ satisfy $\theta$.

   Let $B' \subseteq B$ have $m$ elements. By @lem:morr-independent-type a bijection $B_0 \to B'$ is a partial elementary map from $\mathfrak{M}$ to $\mathfrak{N}$. If $\sigma$ is a formula over $B_0$ with exactly $k$ solutions in $D(\mathfrak{M})$, then the formula over $B'$ that corresponds to it has exactly $k$ solutions in $D(\mathfrak{N})$. By 3 there are finite sets of this form with as many elements as we like. So infinitely many elements of $D(\mathfrak{N})$ are algebraic over $B'$, and so over $B$. One of them, $d$, satisfies $\theta$. Let $\sigma$ be a formula over $B$ with finitely many solutions that is true of $d$. Then $\neg \sigma \in q$, so $\theta$ implies $\neg \sigma$. This is a contradiction at $d$.
5. Take such a $B$ with $n$ elements in an uncountable model $\mathfrak{N}$. By @thm:mcat-prime-over there is a countable model $\mathfrak{M}_n \preccurlyeq \mathfrak{N}$ that is constructed over $B$, and the type over $B$ of each of its elements is isolated. The algebraic closure of a subset of $M_n$ is the same in $\mathfrak{M}_n$ and in $\mathfrak{N}$, so $B$ is independent in $D(\mathfrak{M}_n)$. If some $c \in D(\mathfrak{M}_n)$ were not algebraic over $B$, then its type over $B$ would be $q$ by part 4 of @prop:morr-sm-tests. But $q$ is not isolated. So $B$ is a basis, and $\dim \mathfrak{M}_n = n$.

By 1 the models $\mathfrak{M}_n$ with $n \geq m$ are not isomorphic to each other. So $T$ has infinitely many countable models, and by @cor:mcat-countable-models exactly $\aleph_0$.
:::

::: solution exr:mcat-lean
This is the step from a bijection of two bases to an isomorphism of the structures that they generate. For vector spaces the strongly minimal set is the whole space, so the other steps of @lem:mcat-dimension-decides are not needed. Mathlib gives the map as `Module.Basis.equiv`, and `Module.Basis.equiv_apply` gives its values on the basis. The proof was checked with Lean and Mathlib on our test machine.

```lean
import Mathlib.LinearAlgebra.Basis.Basic

example {K V V' ι ι' : Type*} [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup V'] [Module K V'] (b : Module.Basis ι K V)
    (b' : Module.Basis ι' K V') (e : ι ≃ ι') :
    ∃ f : V ≃ₗ[K] V', ∀ i, f (b i) = b' (e i) :=
  ⟨b.equiv b' e, fun i => b.equiv_apply i b' e⟩
```
:::
