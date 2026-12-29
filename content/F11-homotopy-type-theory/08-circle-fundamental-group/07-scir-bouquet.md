---
title: A bouquet of circles
---

The circle is one point with one loop. A bouquet of circles is one point with one loop for each element of a type $A$. For $A := \mathbf{2}$ it is the figure eight of @fig:scir-two-circles. Its loops are words in the loops and their inverses, and two words give the same loop exactly when they have the same reduced form. We prove this with a code family whose fiber is the set of reduced words, in the same way as for the circle. We need decidable equality on $A$ to reduce words.

::: figure fig:scir-two-circles {fig=f11-scir-two-circles width=0.7}
The bouquet $W_{\mathbf{2}}$, the figure eight. It has one point $\mathrm{pt}$ and two loops $\ell_a$ and $\ell_b$. The loops $\ell_a \bullet \ell_b$ and $\ell_b \bullet \ell_a$ go around both circles in different orders, and they are not equal.
:::

## Words and the bouquet

Let $A : \mathcal{U}_i$ have decidable equality, and let $!_A : A \to \mathbf{1}$ be the unique map. The bouquet on $A$ is
$$ W_A := \mathrm{coeq}(!_A, !_A), \qquad \mathrm{pt} := \iota(\star), \qquad \ell_a := \kappa(a) : \mathrm{pt} = \mathrm{pt} \ \text{ for } a : A . $$
The letters are the elements of $A \times \mathbf{2}$. We write $a^{+}$ for $(a, 1_{\mathbf{2}})$ and $a^{-}$ for $(a, 0_{\mathbf{2}})$. The partner $\bar{x}$ of a letter $x$ has the other sign. We put $\ell_{a^{+}} := \ell_a$ and $\ell_{a^{-}} := \ell_a^{-1}$. So $\ell_{\bar{x}} \bullet \ell_x = \mathrm{refl}$ for each letter $x$.

A word of length $n$ is an element of $(A \times \mathbf{2})^n$, where $X^0 := \mathbf{1}$ and $X^{n+1} := X^n \times X$ by recursion into the universe. The type of words is $\sum_{n : \mathbb{N}} (A \times \mathbf{2})^n$. We write a word as $x_1 \cdots x_n$, and $w x$ for the word $w$ followed by the letter $x$. A word is reduced if no letter stands next to its partner. This condition is a product of negations of path types, so it is a proposition. Let $\mathrm{Red}(A)$ be the type of reduced words. Words have decidable equality by @lem:ntyp-decidable-closure and induction on $n$, so they form a set by @thm:ntyp-hedberg. Then $\mathrm{Red}(A)$ is a set by part 3 of @thm:ntyp-closure.

For a letter $x$ and a reduced word $w$, let $\sigma_x(w)$ be the free reduction of $w x$:
$$ \sigma_x(\varnothing) := x, \qquad \sigma_x(v y) := \begin{cases} v & \text{if } y = \bar{x}, \\ v y x & \text{otherwise}. \end{cases} $$
The test asks for a path $y = \bar{x}$. It is decidable, since letters have decidable equality. In a proof about the first case, path induction on $y = \bar{x}$ lets us take $y \equiv \bar{x}$, and then the word is $w \equiv v \bar{x}$. Two elements of $\mathrm{Red}(A)$ are equal when their words are equal, since being reduced is a proposition. The empty word belongs to the second case, since there the result is $w x$ too. In both cases the result is reduced. For a variable word the two cases are two branches of a case analysis, so a claim about $\sigma_x(w)$ splits into the same two cases. The maps $\sigma_{a^{+}}$ and $\sigma_{a^{-}}$ are inverse to each other. Indeed, if $w \equiv v a^{-}$, then $\sigma_{a^{+}}(w) = v$, and $v$ does not end in $a^{+}$ since $w$ is reduced, so $\sigma_{a^{-}}(v) = v a^{-}$. Otherwise $\sigma_{a^{+}}(w) = w a^{+}$, and $\sigma_{a^{-}}$ removes the last letter. The other composite is the mirror case. So each $\sigma_{a^{+}}$ is an equivalence $\mathrm{Red}(A) \simeq \mathrm{Red}(A)$.

::: example ex:scir-reduce-word (Reducing a word)
Let $A := \mathbf{2}$ with $a := 0_{\mathbf{2}}$ and $b := 1_{\mathbf{2}}$. Start with the empty word and apply $\sigma$ for the letters of $a b b^{-1} a^{-1} b$ in turn:
$$ \varnothing \ \mapsto \ a \ \mapsto \ a b \ \mapsto \ a \ \mapsto \ \varnothing \ \mapsto \ b . $$
The third step cancels $b$ against $b^{-1}$, and the fourth cancels $a$ against $a^{-1}$. So the reduced form of $a b b^{-1} a^{-1} b$ is $b$. The theorem below shows $\ell_a \bullet \ell_b \bullet \ell_b^{-1} \bullet \ell_a^{-1} \bullet \ell_b = \ell_b$ in $W_{\mathbf{2}}$.
:::

## The loops of the bouquet

Let $\mathrm{code} : W_A \to \mathcal{U}_i$ be the family that @cor:hits-flattening-coequalizer gives for the maps $!_A, !_A$, with the fiber $\mathrm{Red}(A)$ over $\star$ and the equivalence $\sigma_{a^{+}}$ for each $a$. So $\mathrm{code}(\mathrm{pt}) \equiv \mathrm{Red}(A)$, and there is a path $\mathrm{ap}_{\mathrm{code}}(\ell_a) = \mathrm{ua}(\sigma_{a^{+}})$ for each $a$. As for $\tau$ and $\tau'$ in @eq:scir-tau, there are paths
$$ \tau_x(u) : \mathrm{transport}^{\mathrm{code}}(\ell_x, u) = \sigma_x(u) $$
for each letter $x$ and each $u : \mathrm{Red}(A)$. For $x \equiv a^{+}$ use this path and @lem:uafe-transport-ua. For $x \equiv a^{-}$ use part 2 of @prop:pths-transport-laws, as in @eq:scir-tau, with $\sigma_{a^{-}}$ in place of $\mathrm{pred}$. We use the same name $\mathrm{code}$ as for the circle. For $A := \mathbf{1}$ the two families agree under $S^1 \simeq W_{\mathbf{1}}$, up to the names of the integers.

Decoding a word gives a loop. By recursion on the length, let $d_0(\varnothing) := \mathrm{refl}$ and $d_0(w x) := d_0(w) \bullet \ell_x$. So $d_0(x_1 \cdots x_n)$ is equal to $\ell_{x_1} \bullet \cdots \bullet \ell_{x_n}$, and we use $d_0$ on reduced words. It satisfies
$$ d_0(\sigma_x(w)) = d_0(w) \bullet \ell_x \qquad \text{for each letter } x \text{ and each } w : \mathrm{Red}(A) . $$ {#eq:scir-decode-step}
In the case $w \equiv v \bar{x}$, the left side is $d_0(v)$ and the right side is $d_0(v) \bullet \ell_{\bar{x}} \bullet \ell_x = d_0(v)$. In the other case both sides are $d_0(w) \bullet \ell_x$.

For a word $v$ let $\mathrm{red}(v)$ be its reduced form: $\mathrm{red}(\varnothing) := \varnothing$ and $\mathrm{red}(v x) := \sigma_x(\mathrm{red}(v))$. For a reduced word $u$ we have $\mathrm{red}(u) = u$, by induction on the length, since $\sigma_x(w) = w x$ when $w x$ is reduced.

The plan of the proof of part 1 has four steps.

1. Define $\mathrm{decode}$ by part 2 of @lem:scir-coeq-rules with $d_0$ at $\mathrm{pt}$, and check the path over $\ell_a$ with @eq:scir-decode-step.
2. Check (E1): $\mathrm{decode}(\mathrm{pt}, \varnothing)$ is $\mathrm{refl}$.
3. Check (E2) at $\mathrm{pt}$ by induction on the length of a reduced word, and extend it to $W_A$ since $\mathrm{code}(x)$ is a set.
4. Conclude with @lem:pths-encode-decode.

::: theorem thm:scir-bouquet (The loops of a bouquet) {lean="none: Lean has no higher inductive types; the free group itself is in def:pres-free-group of Volume A3"}
Let $A : \mathcal{U}_i$ have decidable equality.

1. For each $x : W_A$ the map $\mathrm{encode}(x, -) : (\mathrm{pt} = x) \to \mathrm{code}(x)$ is an equivalence. At $\mathrm{pt}$ it is an equivalence $\Omega(W_A, \mathrm{pt}) \simeq \mathrm{Red}(A)$, whose inverse sends $x_1 \cdots x_n$ to $\ell_{x_1} \bullet \cdots \bullet \ell_{x_n}$.
2. The type $W_A$ is a $1$-type, and $\pi_1(W_A, \mathrm{pt}) \simeq \mathrm{Red}(A)$.
3. The product $u \cdot v := \mathrm{red}(u v)$ makes $\mathrm{Red}(A)$ a group with the unit $\varnothing$. It is the free group $F(A)$ of @def:pres-free-group. The map $\lvert p \rvert_0 \mapsto \mathrm{encode}(\mathrm{pt}, p)$ is an isomorphism of groups $\pi_1(W_A, \mathrm{pt}) \cong \mathrm{Red}(A)$.

The proof uses the univalence axiom for $\mathcal{U}_i$ and function extensionality.
:::

::: proof
Two facts on $W_A$ play the part of @lem:scir-prop-induction. Let $P$ be a family of propositions over $W_A$. Then an element $b : P(\mathrm{pt})$ gives a section of $P$, by part 2 of @lem:scir-coeq-rules. The value at $\iota(\star)$ is $b$, and each path over $\ell_a$ exists since $P(\mathrm{pt})$ is a proposition. In particular, $\mathrm{code}(x)$ is a set for each $x$, since $\mathrm{isSet}(\mathrm{code}(x))$ is a proposition by part 5 of @thm:ntyp-closure and $\mathrm{Red}(A)$ is a set.

Step 1. Let $R(x) := \mathrm{code}(x) \to (\mathrm{pt} = x)$. Part 2 of @lem:scir-coeq-rules needs $d_0 : R(\mathrm{pt})$ and, for each $a$, a path $\mathrm{transport}^R(\ell_a, d_0) = d_0$. By @prop:pths-transport-functions and part 2 of @thm:pths-transport-paths, the left side is equal to $u \mapsto d_0(\mathrm{transport}^{\mathrm{code}}(\ell_a^{-1}, u)) \bullet \ell_a$. Since $\ell_a^{-1} \equiv \ell_{a^{-}}$, the path $\tau_{a^{-}}(u)$ turns this into $d_0(\sigma_{a^{-}}(u)) \bullet \ell_a$. By @eq:scir-decode-step with $x := a^{+}$ and $w := \sigma_{a^{-}}(u)$, it is $d_0(\sigma_{a^{+}}(\sigma_{a^{-}}(u))) = d_0(u)$. Function extensionality gives the path of functions, and the lemma gives $\mathrm{decode}$ with $\mathrm{decode}(\mathrm{pt}, w) \equiv d_0(w)$.

Step 2. $\mathrm{decode}(\mathrm{pt}, \varnothing) \equiv d_0(\varnothing) \equiv \mathrm{refl}$.

Step 3. The claim $Q(x) := \prod_{c : \mathrm{code}(x)} \mathrm{encode}(x, \mathrm{decode}(x, c)) = c$ is a proposition for each $x$, by part 4 of @thm:ntyp-closure, since $\mathrm{code}(x)$ is a set. So it is enough to prove $Q(\mathrm{pt})$, that is, $\mathrm{transport}^{\mathrm{code}}(d_0(w), \varnothing) = w$ for each reduced word $w$. We use induction on the length of $w$. For $w \equiv \varnothing$ both sides are $\varnothing$. For a reduced word $v x$, the word $v$ is reduced and does not end in $\bar{x}$. Part 1 of @prop:pths-transport-laws, the hypothesis on $v$ and $\tau_x$ give
$$ \mathrm{transport}^{\mathrm{code}}(d_0(v) \bullet \ell_x, \varnothing) = \mathrm{transport}^{\mathrm{code}}(\ell_x, v) = \sigma_x(v) = v x . $$

Step 4. By @lem:pths-encode-decode, $\mathrm{encode}(x, -)$ is an equivalence with inverse $\mathrm{decode}(x, -)$. At $\mathrm{pt}$ the inverse is $d_0$. This proves part 1.

Part 2. By part 1, $\mathrm{pt} = \mathrm{pt}$ is equivalent to the set $\mathrm{Red}(A)$, so it is a set. The claim that $x = x$ is a set is a proposition for each $x$, so it holds for all $x : W_A$ by the first fact above. By @lem:ntyp-loops-level, $W_A$ is a $1$-type. Finally $\lvert \cdot \rvert_0 : (\mathrm{pt} = \mathrm{pt}) \to \pi_1(W_A, \mathrm{pt})$ is an equivalence by @cor:trnc-of-ntype.

Part 3. We claim that $\mathrm{transport}^{\mathrm{code}}(d_0(v), u) = \mathrm{red}(u v)$ for each reduced word $u$ and each word $v$. We use induction on the length of $v$. For $v \equiv \varnothing$ the left side is $u$ by a judgement, and $u = \mathrm{red}(u)$. For $v x$, part 1 of @prop:pths-transport-laws, the path $\tau_x$ and the hypothesis give
$$ \mathrm{transport}^{\mathrm{code}}(d_0(v) \bullet \ell_x, u) = \sigma_x\bigl(\mathrm{transport}^{\mathrm{code}}(d_0(v), u)\bigr) = \sigma_x(\mathrm{red}(u v)) \equiv \mathrm{red}(u v x) . $$
Let $p$ and $q$ be loops at $\mathrm{pt}$, with $u := \mathrm{encode}(\mathrm{pt}, p)$ and $v := \mathrm{encode}(\mathrm{pt}, q)$. By part 1, $q = d_0(v)$. So
$$ \mathrm{encode}(\mathrm{pt}, p \bullet q) = \mathrm{transport}^{\mathrm{code}}(q, u) = \mathrm{transport}^{\mathrm{code}}(d_0(v), u) = \mathrm{red}(u v) . $$

Let $\varphi : \pi_1(W_A, \mathrm{pt}) \to \mathrm{Red}(A)$ be the equivalence of part 2, so $\varphi(\lvert p \rvert_0) = \mathrm{encode}(\mathrm{pt}, p)$. By induction out of the truncation, $\varphi(g \cdot h) = \varphi(g) \cdot \varphi(h)$ for all $g$ and $h$. Each reduced word is $\varphi(g)$ for some $g$, so associativity in $\mathrm{Red}(A)$ follows from associativity in $\pi_1(W_A, \mathrm{pt})$. The unit is $\varphi(\lvert \mathrm{refl} \rvert_0) = \varnothing$, and the inverse of $\varphi(g)$ is $\varphi(g^{-1})$. So $\mathrm{Red}(A)$ is a group and $\varphi$ is an isomorphism. The elements and the product of $\mathrm{Red}(A)$ are those of @def:pres-free-group.
:::

For $A := \mathbf{1}$ the reduced words are $a^n$ and $a^{-n}$, and we get the circle back. @exr:scir-free-hom proves without loops that the product of $\mathrm{Red}(A)$ is associative, and @exr:scir-bouquet-suspension shows $W_A \simeq \Sigma(A + \mathbf{1})$.

The total space $\sum_{x : W_A} \mathrm{code}(x)$ is contractible. This follows from part 1 by @thm:eqvt-fundamental-identity, since $\mathrm{encode}(x, -)$ sends $\mathrm{refl}$ to $\varnothing$. By @cor:hits-flattening-coequalizer the total space is equivalent to the coequalizer of the two maps $(a, w) \mapsto (\star, w)$ and $(a, w) \mapsto (\star, \sigma_{a^{+}}(w))$. We write $w$ for the point $(\star, w)$. So the total space is a graph. Its points are the reduced words, and each letter $a$ joins $w$ to $\sigma_{a^{+}}(w)$. For $A := \mathbf{2}$ it is the tree of @fig:scir-tree, with four edges at each point. Contractible means that the graph is connected and has no cycles, as a tree.

::: figure fig:scir-tree {fig=f11-scir-tree width=0.85}
The total space of the code family over the figure eight, drawn up to length $3$. Each point is a reduced word in $a$ and $b$, starting with the empty word at the center. An edge to the right or left multiplies by $a^{\pm 1}$, and an edge up or down multiplies by $b^{\pm 1}$. The graph is a tree, and it is contractible.
:::

## Sets without decidable equality

For a set $A$ without decidable equality, the test in $\sigma_x$ is not available, and the free group is defined as a set quotient of all words. The fundamental group of $W_A$ is still the free group on $A$. The book uses its van Kampen theorem to describe $\pi_1(\Sigma B)$ for a type $B$ with a point $b$. The group has the elements of $\lVert B \rVert_0$ as generators and the one relation $\lvert b \rvert_0 = e$. The details are left to its exercises [@hottbook2013, Section 8.7.1]. For $B := A + \mathbf{1}$ with the point $\mathrm{inr}(\star)$ this is the free group on $A$. We state it without proof.

Whether $W_A$ is a $1$-type for every set $A$ is a harder question. For $A$ with decidable equality it is part 2 of @thm:scir-bouquet. In the form $W_A \simeq \Sigma(A + \mathbf{1})$, it is a case of Exercise 8.2 of the book [@hottbook2013, Chapter 8, Exercises]. The exercise asks to show that $\Sigma B$ is a $1$-type for each set $B$ with decidable equality. The book records the case of any set $B$ as an open problem. Kraus and Altenkirch proved that $\lVert \Omega \Sigma(A + \mathbf{1}) \rVert_1$ is a set for each set $A$ [@krausaltenkirch2018]. As of December 2026, a preprint of Wärn, not refereed, gives a proof that a pushout of sets along two maps of sets is a $1$-type [@warn2024]. This would answer the question for every set $A$.

::: check chk:scir-bouquet

1. Reduce the word $b a a^{-1} b^{-1} a$ with the maps $\sigma_x$.
2. Where does the proof of @thm:scir-bouquet use decidable equality on $A$?
3. For $A := \mathbf{1}$, which reduced words are there, and which integers do they match?
:::
