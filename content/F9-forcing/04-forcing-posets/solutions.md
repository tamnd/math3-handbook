---
title: Solutions
---

## Check yourself

::: answer chk:fpos-opening
1. No. The piece $p_3$ says that 0 is in $b$ and that 1 and 2 are not. All this is true of $a_5$ too. The extension $p_3 \cup \{(3, 1)\}$ meets the demand, since $3 \notin a_5$. Another one is $p_3 \cup \{(5, 0)\}$.
2. The first is not a demand: a piece with $5 \in b$ has no extension that meets it. The second is a demand, since each piece leaves some multiple of 5 free. The third is a demand too. Given a piece, take a large $m$ and decide all free numbers less than $m$, the even ones for $b$ and the odd ones against $b$. If $m$ is large enough, the even numbers win.
3. Let $n \in \omega$, and let $D$ be the set of the pieces $p$ with $p(q) = 1$ for some prime $q \ge n$. Each piece decides only finitely many numbers, so some prime $q \ge n$ is free, and $D$ is a demand. It is in $M$, since $M$ can define it. So $b$ contains a prime $q \ge n$. This holds for each $n$.
:::

::: answer chk:fpos-posets
1. $p$ and $q$ are compatible, with the greatest common extension $\{(0, 1), (3, 0), (5, 1)\}$. $p$ and $r$ are compatible, with $\{(0, 1), (3, 0), (5, 0)\}$. $q$ and $r$ are incompatible, because of the place 5.
2. It is not dense, since a condition with four elements has no extension in it. It is predense: a condition with at most three elements has an extension with exactly three, and a larger condition extends one with three. The downward closure is $\{p : |p| \ge 3\}$.
3. Let $m < n$. The sequences $0^m 1$ and $0^n 1$ differ at the place $m$, so they are incompatible. Let $s$ be any sequence. If $s = 0^n$, then $s$ is an initial part of $0^n 1$. If not, let $k$ be the number of zeros before the first 1 in $s$. Then $0^k 1$ is an initial part of $s$. So $s$ is compatible with a member of the set.
4. Let $b$ be infinite. If $b \cap X$ is infinite, it is an extension of $b$ in the set. If not, then $b \setminus X$ is infinite, and it is in the set. So the set is dense. It is open, since a subset of $a$ keeps the property of $a$.
:::

::: answer chk:fpos-generic
1. There are 9 filters. A filter $G$ is finite here, so it contains a common extension $p$ of all its members, and $G = \{q : p \le q\}$. Each of the nine conditions gives a different filter. The four conditions with two values form a dense set. So a generic filter contains one of them, and these four filters meet all dense sets. There are 4 generic filters.
2. Yes to both questions. The set $\{p : |p| \ge 1000\}$ is dense and in $M$, so there is a $q \in G$ with at least 1000 elements. A subset of $q$ with exactly 1000 elements is weaker than $q$, so it is in $G$. The conditions with 1000 places in a row where the value is 1 also form a dense set in $M$.
3. Suppose that $G \cap D$ is finite. Then there is an $r \in G$ with $r \le d$ for all $d \in G \cap D$. Let $D' = \{d \in D : r \not\le d\}$. This set is in $M$ and $G \cap D' = \emptyset$. We show that $D'$ is dense, and this is a contradiction. Let $p \in \mathbb{P}$, let $q_1, q_2$ be incompatible extensions of $p$, and take $d_1, d_2 \in D$ with $d_1 \le q_1$ and $d_2 \le q_2$. If $r \le d_1$ and $r \le d_2$, then $r$ is a common extension of $q_1$ and $q_2$. This is impossible, so $d_1$ or $d_2$ is in $D'$.
:::

::: answer chk:fpos-what-it-does
1. For each $N$ the set of the conditions $p$ with $p(n) = p(n + 1) = p(n + 2)$ for some $n \ge N$ is in $M$. It is dense: take $n \ge N$ larger than all elements of $\operatorname{dom}(p)$, and add three equal values. So there is such an $n \ge N$ for each $N$.
2. Let $\alpha < \lambda$. Then $\alpha + 1 < \lambda$. The set of the $p$ with $p(n) = \alpha$ and $p(n + 1) = \alpha + 1$ for some $n$ is in $M$, and it is dense, since we can choose $n$ larger than all elements of $\operatorname{dom}(p)$.
3. Let $N \in \omega$. The set of the $p$ with $p(\alpha, n) = p(\beta, n)$ for some $n \ge N$ is in $M$. It is dense: take a column $n \ge N$ in which $p$ decides nothing, and add two equal values.
4. No. By part 3 of @prop:fpos-equivalent, $G$ meets each predense set in $M$.
:::

::: answer chk:fpos-baire
1. $U_D$ is the set of all $x$ with at least one value 1. This is $2^\omega$ without the constant sequence 0. It is dense, since $D$ is predense. (The set $D$ is dense too: we can add the value 1 at a free place.)
2. The set $D = \{p : p(k) \ne a(k) \text{ for some } k \in \operatorname{dom}(p)\}$. If $x \ne a$, then a short part of $x$ is in $D$. And $a$ is in no $N_p$ with $p \in D$.
3. Yes. The function $p = \{(0, 1), (1, 5), (2, 6)\}$ is strictly increasing, so part 3 of @thm:fpos-back-and-forth with $A = B = \mathbb{Q}$ gives the isomorphism. The second map does not exist: $0 < 1$, but the values are 1 and 0.
:::

::: answer chk:fpos-completion
1. The first set is regular open, since its closure is $[0, 1] \cup [2, 3]$. The closure of $\mathbb{R} \setminus \{0\}$ is $\mathbb{R}$, so $\neg \neg U = \mathbb{R}$. For the third set $\neg \neg U = (0, 2) \cup (3, 4)$.
2. The regular open sets are $\emptyset$, $\{a\}$, $\{b\}$ and $\mathbb{P}$. The algebra has 4 elements, with the atoms $e(a) = \{a\}$ and $e(b) = \{b\}$.
3. Let $b = \bigvee \{e(d) : d \in D\}$. Then $b \ne 1$ if and only if $\neg b \ne 0$, that is, if and only if $e(p) \le \neg b$ for some $p$. This says $e(p) \wedge b = 0$. By the law for infinite joins it is the same as $e(p) \wedge e(d) = 0$ for all $d \in D$, that is, $p \perp d$ for all $d \in D$. There is such a $p$ if and only if $D$ is not predense.
4. By part 2 of @thm:fpos-completion, $e(a) \le e(b)$ says that $c \cap b$ is infinite for each infinite $c \subseteq a$. If $a \setminus b$ is finite, this is true. If $a \setminus b$ is infinite, it fails for $c = a \setminus b$.
:::

::: answer chk:fpos-embeddings
1. One is $q \restriction E = \{(0, 1), (4, 0)\}$, and another one is $\{(0, 1), (2, 0), (4, 0)\}$. Each extension of a reduction is a reduction.
2. $j(0, 0, 2) = 11001$. From $0101 = 0^1\, 1\, 0^1\, 1$ we get $s = (1, 1)$. A function $\omega \to \omega$ gives a sequence with infinitely many ones. So the sequences with only finitely many ones are missing.
3. Let $q \in \mathbb{Q}$, and take $p \in \mathbb{P}$ with $i(p) \le q$. Let $r$ and $r'$ be incompatible extensions of $p$. Then $i(r)$ and $i(r')$ are incompatible, and both are below $i(p) \le q$.
:::

::: answer chk:fpos-homogeneous
1. The common places are 1 and 4. At the place 1 the automorphism exchanges the values 1 and 0. At the place 4 both values are 0, so nothing changes there. We get $i(p) = \{(0, 1), (1, 0), (4, 0)\}$ and $i(q) = \{(1, 1), (4, 0), (5, 1)\}$. Now $i(p) \cup q$ is a condition.
2. Yes. The only incompatible pair is $a, b$. The map that exchanges $a$ and $b$ is an automorphism, and it sends $a$ to $b$.
3. The first is invariant. Exactly $2^{|p|}$ conditions are weaker than $p$ or equal to $p$, and an automorphism keeps this number. The second is not invariant: the exchange of the places 0 and 1 is an automorphism, and it sends $\{(0, 0)\}$ to $\{(1, 0)\}$.
:::

::: answer chk:fpos-computing
1. $19 = 2 \cdot 9 + 0 \cdot 3 + 1$. So the value at 0 is 0, the place 1 is free, and the value at 2 is 1. The condition is $\{(0, 0), (2, 1)\}$. The condition $\{(0, 1), (2, 0)\}$ has the number $2 \cdot 1 + 1 \cdot 9 = 11$.
2. $n(\mathbb{1}) = \emptyset$, $n(a) = \{b\}$ and $n(b) = \{a\}$. The intersections are $\mathbb{P}$ (of no set), $\emptyset$, $\{b\}$ and $\{a\}$. These are the four regular open sets.
3. If no extension of $p_{k - 1}$ is in $D_k$, then the search in step 2 goes through infinitely many conditions and finds nothing.
:::

## Exercises

::: solution exr:fpos-fn32-size
For each of the 3 places there are three cases: no value, the value 0 or the value 1. So there are $3^3 = 27$ conditions. In $\operatorname{Fn}(n, k)$ there are $k + 1$ cases for each of the $n$ places, and so $(k + 1)^n$ conditions.
:::

::: solution exr:fpos-no-meet
Let $\mathbb{P} = \{\mathbb{1}, a, b, c, d\}$, where $c$ and $d$ are both below $a$ and below $b$, and where nothing else is comparable except with $\mathbb{1}$. The common extensions of $a$ and $b$ are $c$ and $d$. Neither of them is below the other, so there is no greatest one.
:::

::: solution exr:fpos-even-size
Let $p$ be a condition. If $|p|$ is even, then $p$ is in the set. If $|p|$ is odd, then we add a value at a free place and get an extension with an even number of elements. So the set is dense. It is not open: $\emptyset$ is in the set, and its extension $\{(0, 0)\}$ is not.
:::

::: solution exr:fpos-minimal-conditions
Let $D$ be dense and $m$ minimal. Some $d \in D$ extends $m$, so $d = m$ and $m \in D$.

Let $p \in \mathbb{P}$. If $p$ is not minimal, take an extension $p_1 \ne p$. If $p_1$ is not minimal, take an extension $p_2 \ne p_1$, and so on. No condition can come twice: if $p_i = p_j$ with $i < j$, then $p_j \le p_{i + 1} \le p_i = p_j$, and so $p_{i + 1} = p_i$, against the choice. Since $\mathbb{P}$ is finite, we come to a minimal condition below $p$.
:::

::: solution exr:fpos-minimal
*Part 1.* The set $G = \{q : p \le q\}$ contains $\mathbb{1}$, and it is closed upward. Any two members have the common extension $p \in G$. If $D$ is dense, then some $d \in D$ extends $p$. So $d = p$, and $p \in G \cap D$.

*Part 2.* Let $G$ be the set of all $q$ that are compatible with $p$. It contains $\mathbb{1}$, and it is closed upward. Let $q, q' \in G$. Take a common extension $r$ of $p$ and $q$, and a common extension $r'$ of $p$ and $q'$. Both $r$ and $r'$ extend $p$, so by hypothesis they have a common extension $s$. Then $s \le p$, so $s \in G$, and $s$ extends $q$ and $q'$. If $D$ is dense, then some $d \in D$ extends $p$, and $d \in G$.
:::

::: solution exr:fpos-no-full-generic
Let $G$ be a filter. Its members are pairwise compatible, so $g = \bigcup G$ is a function. If $g$ has no value at some $n$, then $G$ misses the dense set $\{p : n \in \operatorname{dom}(p)\}$. If $g$ has a value at each $n$, let $D$ be the set of the conditions that differ from $g$ at some place. It is dense by @ex:fpos-dense, and $G$ misses it, since each member of $G$ is a part of $g$.
:::

::: solution exr:fpos-values-on-set
The set is $J$. For $j \in J$ let $D_j = \{p : p(n) = j \text{ for some } n \in A \cap \operatorname{dom}(p)\}$. It is in $M$, since $A \in M$. It is dense: $A$ is infinite and $p$ is finite, so some $n \in A$ is free. So $G$ meets $D_j$, and $g$ takes the value $j$ on $A$.

For $A \notin M$ it can fail. Fix $j_0 \in J$ and let $A = \{n : g(n) = j_0\}$. This set is infinite: for each $N$ the first part, for the set $\omega \setminus N \in M$, gives an $n \ge N$ with $g(n) = j_0$. But $\{g(n) : n \in A\} = \{j_0\} \ne J$. By the first part, this $A$ is not in $M$.
:::

::: solution exr:fpos-infinitely-often
Let $k, N \in \omega$. The set of the conditions $p$ with $p(n) = k$ for some $n \ge N$ is in $M$ and dense, since some $n \ge N$ is free. So $g(n) = k$ for some $n \ge N$. As $N$ was any number, $g$ takes the value $k$ infinitely often.

Let $f \in M$. The set of the $p$ with $p(n) > f(n)$ for some $n \ge N$ is in $M$, since $f \in M$. It is dense: take a free $n \ge N$ and add the value $f(n) + 1$. So for each $N$ there is an $n \ge N$ with $g(n) > f(n)$.
:::

::: solution exr:fpos-regular-union
$(0, 1)$ and $(1, 2)$ are regular open. Their union is not, as the example with @fig:fpos-regular-open shows. The join is $\neg \neg \bigl( (0, 1) \cup (1, 2) \bigr) = (0, 2)$.

If $U$ is dense and open, then $\operatorname{int} \overline{U} = \operatorname{int} \mathbb{R} = \mathbb{R}$. So $\mathbb{R}$ is the only dense open set that is regular open.
:::

::: solution exr:fpos-separative-quotient
*Part 1.* Each extension of $p$ is compatible with $p$, so $p \preceq p$. Let $p \preceq q \preceq q'$ and $r \le p$. Then $r$ and $q$ have a common extension $t$. Since $t \le q$, the conditions $t$ and $q'$ have a common extension $u$. Now $u \le t \le r$, so $r$ is compatible with $q'$. If $p \le q$, then each extension of $p$ is an extension of $q$, so it is compatible with $q$.

*Part 2.* By part 1, $\approx$ is an equivalence relation. We write $[p]$ for the class of $p$. The relation $[p] \le [q] \iff p \preceq q$ does not depend on the choice of $p$ and $q$ in their classes, since $\preceq$ is transitive. It is reflexive and transitive, and $[\mathbb{1}]$ is the largest class.

We claim that $[p] \perp [q]$ if and only if $p \perp q$. If $r$ is a common extension of $p$ and $q$, then $[r]$ is a common extension of $[p]$ and $[q]$. Now let $s \preceq p$ and $s \preceq q$. As $s$ extends itself, $s$ and $p$ have a common extension $t$. As $t \le s$, the conditions $t$ and $q$ have a common extension $u$. So $u \le p$ and $u \le q$.

Let $[p] \not\le [q]$. Then some $r \le p$ is incompatible with $q$. So $[r] \le [p]$, and $[r] \perp [q]$ by the claim. This shows that the quotient is separative.

*Part 3.* The map keeps the order by part 1 and incompatibility by the claim. Each class is a value, so for each $[q]$ there is an $r$ with $[r] \le [q]$, for example $r = q$.
:::

::: solution exr:fpos-same-completion
Let $\mathbb{P}$ be one of the two posets. It is countable and atomless. By @thm:fpos-countable-atomless there is a dense embedding $j: \omega^{<\omega} \to \mathbb{P}$. Let $e: \mathbb{P} \to \operatorname{RO}(\mathbb{P})^+$ be the map of @thm:fpos-completion. We check the three properties for $f = e \circ j$.

- If $s \le t$, then $j(s) \le j(t)$ and $f(s) \le f(t)$.
- If $s \perp t$, then $j(s) \perp j(t)$ and $f(s) \wedge f(t) = 0$.
- For $b \ne 0$ there is a $p$ with $e(p) \le b$, and there is an $s$ with $j(s) \le p$. So $f(s) \le b$.

By part 3 of @thm:fpos-completion, $\operatorname{RO}(\omega^{<\omega})$ is isomorphic to $\operatorname{RO}(\mathbb{P})$. So both posets have a completion that is isomorphic to $\operatorname{RO}(\omega^{<\omega})$. The proof works for each countable atomless poset.
:::

::: solution exr:fpos-tree-branch
Two members of $G$ are compatible, so one is an initial part of the other. So $x = \bigcup G$ is one sequence.

*It is infinite.* Let $s \in T$. Of two incompatible extensions of $s$ at least one is different from $s$, so it is longer. If we repeat this, we get extensions of any length. So the set $\{s \in T : s \text{ has length at least } n\}$ is dense. It is in $M$, and $G$ meets it for each $n$. This also shows that $x \restriction n$ is an initial part of a member of $T$, so $x \restriction n \in T$.

*It is new.* Suppose that $x \in M$. Then the set $D$ of all $s \in T$ that are not an initial part of $x$ is in $M$. It is dense, since two incompatible extensions of a sequence are not both initial parts of $x$. So $G$ has a member in $D$. But each member of $G$ is an initial part of $x$.
:::

::: solution exr:fpos-almost-disjoint
A bijection from $\omega$ to $2^{<\omega}$ carries infinite sets to infinite sets, so we can work with the infinite subsets of $2^{<\omega}$. For $x \in 2^\omega$ let $A_x = \{x \restriction n : n \in \omega\}$. This is the set of the nodes on the branch $x$, and it is infinite. Let $x \ne y$, and let $m$ be the first place with $x(m) \ne y(m)$. A sequence in $A_x \cap A_y$ has length at most $m$. So $A_x \cap A_y$ is finite, and $A_x \perp A_y$. The set $\{A_x : x \in 2^\omega\}$ is an antichain with $2^{\aleph_0} = \mathfrak{c}$ elements.
:::

::: solution exr:fpos-countable-dense-subset
Let $B = \operatorname{RO}(\mathbb{P})$. For $b \in B^+$ there is an $r \in \mathbb{P}$ with $e(r) \le b$, and there is a $d \in D$ with $d \le r$. So $e(d) \le b$.

*The atoms.* Let $S$ be the set of the atoms of $B$. For an atom $b$ we get $b = e(d)$ for some $d \in D$. So $S$ is countable. Let $c = \bigvee S$. For $u \in B^+$ let $B_u = \{b \in B : b \le u\}$. This is a complete Boolean algebra with the largest element $u$ and the complement $u \wedge \neg b$. If $c \ne 0$ and $\neg c \ne 0$, then the map $b \mapsto (b \wedge c, b \wedge \neg c)$ is an isomorphism from $B$ to $B_c \times B_{\neg c}$, with the inverse $(x, y) \mapsto x \vee y$. If $\neg c = 0$, then $B = B_c$. If $c = 0$, then $B = B_{\neg c}$.

*The part below $c$.* Let $c \ne 0$. We send $b \le c$ to $\{s \in S : s \le b\}$, and $T \subseteq S$ to $\bigvee T$. Both maps keep the order. By the law for infinite joins, $b = b \wedge c = \bigvee \{b \wedge s : s \in S\}$, and $b \wedge s$ is $s$ or $0$ since $s$ is an atom. So $b = \bigvee \{s \in S : s \le b\}$. If $s \in S$ is not in $T$, then $s \wedge t = 0$ for all $t \in T$, so $s \wedge \bigvee T = 0$ and $s \not\le \bigvee T$. So the two maps are inverse to each other, and $B_c \cong \mathcal{P}(S)$.

*The part below $\neg c$.* Let $\neg c \ne 0$. Let $\mathbb{Q}$ be the set of the $d \in D$ with $e(d) \le \neg c$, with the order of $\mathbb{P}$ and with a new largest element $\mathbb{1}$. It is countable. Let $f(d) = e(d)$ and $f(\mathbb{1}) = \neg c$. This map $f: \mathbb{Q} \to B_{\neg c}^+$ has the three properties of @thm:fpos-completion:

- It keeps the order.
- Let $d$ and $d'$ have a common extension $r$ in $\mathbb{P}$, and take $d'' \in D$ with $d'' \le r$. Then $e(d'') \le e(d) \le \neg c$, so $d'' \in \mathbb{Q}$. So conditions that are incompatible in $\mathbb{Q}$ are incompatible in $\mathbb{P}$, and their values have the meet 0.
- Below each nonzero $b \le \neg c$ there is some $e(d)$ with $d \in D$, and this $d$ is in $\mathbb{Q}$.

So $B_{\neg c} \cong \operatorname{RO}(\mathbb{Q})$. We show that $\mathbb{Q}$ is atomless. Let $q \in \mathbb{Q}$. No atom is below $\neg c$, so there is an $x$ with $0 < x < f(q)$. Take $d_1, d_2 \in \mathbb{Q}$ with $e(d_1) \le x$ and $e(d_2) \le f(q) \wedge \neg x$. They are incompatible. They are below $q$, since $\mathbb{P}$ is separative and so $e(d_i) \le e(q)$ gives $d_i \le q$. By the solution of @exr:fpos-same-completion, $\operatorname{RO}(\mathbb{Q}) \cong \operatorname{RO}(\operatorname{Fn}(\omega, 2))$.

*Examples.* The poset $\{\mathbb{1}, a, b\}$ with $a \perp b$ gives $\mathcal{P}(S)$ with two atoms. The poset $\operatorname{Fn}(\omega, 2)$ gives the second case. For the third case take a largest element $\mathbb{1}$, one condition $a$, and a copy of $\operatorname{Fn}(\omega, 2)$ in which each condition is incompatible with $a$. Here $S = \{e(a)\}$.
:::

::: solution exr:fpos-two-colors
Let $\mathbb{P}$ be the set of all finite strictly increasing functions $p$ from a part of $A$ to $B$ such that $a$ and $p(a)$ have the same colour for each $a \in \operatorname{dom}(p)$. The order is $\supseteq$.

The sets $D_a = \{p : a \in \operatorname{dom}(p)\}$ are dense. Let $p = \{(a_1, b_1), \dots, (a_n, b_n)\}$ with $a_1 < \dots < a_n$, and let $a \notin \operatorname{dom}(p)$. If $a_i < a < a_{i + 1}$, then between $b_i$ and $b_{i + 1}$ there is an element $b$ with the colour of $a$. If $a < a_1$, then take $b' < b_1$, which exists since $B$ has no end points. Between $b'$ and $b_1$ there is an element $b$ with the colour of $a$. The case $a > a_n$ is similar. If $n = 0$, then take any $b \in B$ with the colour of $a$. In all cases $p \cup \{(a, b)\} \in D_a$. With $A$ and $B$ exchanged, the sets $E_b = \{p : b \in \operatorname{ran}(p)\}$ are dense.

These are countably many dense sets. So a filter $G$ meets them all, and as in the proof of @thm:fpos-back-and-forth the function $\bigcup G$ is an isomorphism from $A$ to $B$. It keeps the colours, since each of its pairs is in some $p \in G$.
:::

::: solution exr:fpos-stone
1. Let $a \ne 0$. The set $\{b : a \le b\}$ is a proper filter that contains $a$. The union of a nonempty chain of proper filters is a proper filter, since $0$ is in none of them. By Zorn's lemma there is a maximal proper filter that contains $a$, and this is an ultrafilter. In the same way each proper filter lies in an ultrafilter. So @thm:bool-stone applies: $s$ is one-to-one, $s(a \wedge b) = s(a) \cap s(b)$, $s(a \vee b) = s(a) \cup s(b)$ and $s(\neg a) = X \setminus s(a)$.
2. We have $s(1) = X$, and $s(a) \cap s(b) = s(a \wedge b)$. So the sets $s(a)$ form a basis of a topology. The set $s(a)$ is open. Its complement $s(\neg a)$ is open too, so $s(a)$ is closed.
3. A set $s(a)$ is open and closed, so $\operatorname{int} \overline{s(a)} = s(a)$, and it is regular open. For $a \ne 0$ it is not empty by part 1. If $a \le b$, then $s(a) \subseteq s(b)$. If $a$ and $b$ are incompatible in $B^+$, then $a \wedge b = 0$ and $s(a) \cap s(b) = \emptyset$. A nonempty regular open set contains a nonempty set of the basis, so it contains some $s(a)$ with $a \ne 0$.
4. Take the poset $\mathbb{P} = B^+$ with its map $e$ into $\operatorname{RO}(\mathbb{P})$. The identity map $f: B^+ \to B^+$ has the three properties of @thm:fpos-completion, and $B$ is complete. So there is an isomorphism $h: \operatorname{RO}(\mathbb{P}) \to B$ with $h(e(a)) = a$. By part 3 the map $s: B^+ \to \operatorname{RO}(X)^+$ has the properties too. So there is an isomorphism $h': \operatorname{RO}(\mathbb{P}) \to \operatorname{RO}(X)$ with $h'(e(a)) = s(a)$. Now $h' \circ h^{-1}$ is an isomorphism from $B$ to $\operatorname{RO}(X)$, and it sends each $a$ to $s(a)$. We used that $B$ is complete when we took $C = B$ in the theorem. If $B$ is not complete, there is no such isomorphism, since $\operatorname{RO}(X)$ is always complete.
5. Let $W = \bigcup \{s(a) : a \in S\}$. By part 4, $s$ is an isomorphism from $B$ to $\operatorname{RO}(X)$, so it keeps joins, and $s(\bigvee S) = \neg \neg W = \operatorname{int} \overline{W}$. So $s(\bigvee S) \subseteq \overline{W}$. The set $s(\bigvee S)$ contains $W$ and is closed, so it also contains $\overline{W}$.
:::

::: solution exr:fpos-maximal-antichains
The program of Section 4.9 lists all antichains and says which of them are maximal. Take $\mathbb{P} = \operatorname{Fn}(3, 2)$ and count the sizes.

```go file=examples/F9/posets/posets.go region=sizes
_, sizes := P.CountAntichains()
count := map[int]int{}
for _, n := range sizes {
    count[n]++
}
```

There are 154 maximal antichains:

| Size | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Number | 1 | 3 | 12 | 33 | 50 | 42 | 12 | 1 |

The largest one has 8 elements. It consists of the functions from 3 to 2 with a value at each of the three places. No antichain is larger: each condition is a part of at least one of these 8 functions, and two incompatible conditions are never parts of the same function.
:::

::: solution exr:fpos-lean
```lean
import Mathlib.Order.Ideal

open Order OrderDual

example {P : Type*} [Preorder P] (p : P) (D : ℕ → Set P)
    (dense : ∀ n q, ∃ d ∈ D n, d ≤ q) :
    ∃ G : Set P, p ∈ G ∧ (∀ q ∈ G, ∀ r, q ≤ r → r ∈ G) ∧
      (∀ q ∈ G, ∀ r ∈ G, ∃ s ∈ G, s ≤ q ∧ s ≤ r) ∧ ∀ n, ∃ d ∈ D n, d ∈ G := by
  let C (n : ℕ) : Cofinal Pᵒᵈ :=
    ⟨ofDual ⁻¹' D n, fun q => dense n (ofDual q)⟩
  let I := idealOfCofinals (toDual p) C
  refine ⟨toDual ⁻¹' I, mem_idealOfCofinals _ C, ?_, ?_, ?_⟩
  · exact fun q hq r hqr => I.lower (toDual_le_toDual.2 hqr) hq
  · exact fun q hq r hr => I.directed (toDual q) hq (toDual r) hr
  · exact fun n => cofinal_meets_idealOfCofinals _ C n
```

The type `Pᵒᵈ` is `P` with the opposite order. A dense set of `P` is a cofinal set there, and an ideal there is a filter on `P`. The set `C n` is the dense set `D n`, seen in `Pᵒᵈ`, and `I` is the ideal that Mathlib builds from `p` and these sets. The four parts of the goal are facts about this ideal: it contains `p`, it is closed in one direction, any two members have a bound in it, and it meets each `C n`. The largest element of the poset is not needed: since `G` is closed upward and contains `p`, it contains each condition above `p`.
:::
