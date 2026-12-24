---
title: Solutions
---

## Check yourself

::: answer chk:gchl-opening
1. No. Such an $L_\alpha$ is countable, and under $\mathbf{V} = \mathbf{L}$ all reals are in $\mathbf{L}$, so there are uncountably many.
2. At most $\aleph_1$, since $|L_{\omega_1}| = \aleph_1$. By @sec:gchl-gch it contains exactly $\aleph_1$ reals if $\mathbf{V} = \mathbf{L}$.
3. The parameters must be counted too. They are elements of the countable set $L_\omega$, so there are only countably many finite sequences of them. Together there are countably many pairs of a formula and a sequence.
:::

::: answer chk:gchl-order
1. The first element is $0$, the only element of $L_1$. The second is $1 = \{0\}$, the only new element of $L_2$. The third is $\{1\}$, as @exr:gchl-order-v3 shows.
2. In case 4, and in the choice of $a_x$. The parameters are elements of $L_\alpha$, and their sequences are compared with $<_\alpha$.
3. It is a subset, since all $z <_{\mathbf{L}} x$ are in $L_{\alpha + 1}$. It is not always an element. If $x$ is not the first new set of its stage, then $\{z : z <_{\mathbf{L}} x\}$ contains a set that is not in $L_\alpha$. An element of $L_{\alpha + 1}$ is a subset of $L_\alpha$.
4. No. The number of a code grows with the numbers of its parts in a complicated way. For the proofs we need only that the order of the codes is a well-order and absolute.
:::

::: answer chk:gchl-condensation
1. The ordinals of $X$ below $\omega_1 + 5$ are those below $\alpha$, and $\omega_1, \dots, \omega_1 + 4$. So $\pi(\omega_1 + 5) = \alpha + 5$. The ordinals of $X$ between $\omega_1$ and $\omega_1 \cdot 2$ are the $\omega_1 + \gamma$ with $\gamma \in X \cap \omega_1$. So $\pi(\omega_1 \cdot 2) = \alpha + \alpha = \alpha \cdot 2$.
2. No, since $\omega_1 \not\subseteq \{\omega_1\}$. Part 2 says nothing about $\omega_1$. In fact $\pi$ moves it.
3. Each element of $L_{\omega_1}$ is countable, so it is a subset of $X$ if it is in $X$. So $X$ is transitive, the collapse is the identity, and $X = L_\beta$ for a countable $\beta$.
4. No. The collapse is countable, and $V_\beta$ is uncountable for each $\beta > \omega$. The collapse contains $\omega + 1$, so it is not $V_\beta$ with $\beta \le \omega$ either.
:::

::: answer chk:gchl-gch
1. At the end: $|\beta| = \kappa$ gives $\beta < \kappa^+$ for a cardinal $\kappa$. For $\omega + \omega$ the argument works with $X$ of size $\aleph_0$, and it gives the stage $\omega_1 = |\omega + \omega|^+$.
2. Then $\pi(A)$ is not defined, and we learn nothing about $A$. The collapse is still a stage, but $A$ need not be in it.
3. A function from $\omega$ to $\omega$ is a subset of $\omega \times \omega$, and this is a countable transitive set after we add the parts of the pairs. By the argument after @ex:gchl-powers, all these functions are in $L_{\omega_1}$.
4. We only know that $\sigma$ is true in $L_\delta$. The ordinal $\delta$ comes from reflection, and it can have any size. We need a stage with $A \in L_\delta$, and before the proof we have no bound for it.
:::

::: answer chk:gchl-consistency
1. Then ZF is inconsistent, by @thm:gchl-consistency. The proof of the theorem even turns the contradiction into one in ZF.
2. It works with proofs and not with models. It uses that ZF proves the relativization of each axiom to the class $\mathbf{L}$.
3. No. A cardinal of $\mathbf{L}$ may be countable in $\mathbf{V}$. If we collapse $\kappa$ by forcing, it stays inaccessible in $\mathbf{L}$, since $\mathbf{L}$ does not change.
4. The part "limit". The cardinal $\omega$ is below $\omega_1$, and no cardinal is between them. In $\mathbf{L}$ the cardinal $\omega_1$ of $\mathbf{V}$ can be a limit cardinal, but it need not be one.
:::

::: answer chk:gchl-diamond
1. Yes. A stationary set stays stationary if we remove finitely many points, since it meets the club of all larger ordinals. The successor ordinals can be changed too: the limit ordinals form a club, so the limit places where $A$ is caught still form a stationary set.
2. The countable model speaks about the first *pair* $(A, C)$. The guess $A_\alpha$ must be the image of $A$, and $A$ was chosen together with a club. The $C_\alpha$ are not guesses, and at the end we forget them.
3. Yes. The proof of @prop:gchl-diamond-ch uses only one place $\alpha \ge \omega$ for each real.
4. In the definition of the sequence, the first pair is taken only at limit ordinals. A club in $\alpha$ is also defined for limit ordinals only. The ordinal $X \cap \omega_1$ is always a limit.
:::

::: answer chk:gchl-suslin
1. The height is $\omega$, since the lengths are the natural numbers. The sequences $1, 01, 001, 0001, \dots$ form an infinite antichain. The initial segments of $000\dots$ form a cofinal branch.
2. The level would be an uncountable antichain.
3. The guess at $\alpha$ helps only if $A \cap \alpha$ is a maximal antichain below $\alpha$ and $T \restriction \alpha = \alpha$. This is true for $\alpha$ in the club $C$. A stationary set of places meets $C$, and one place need not.
4. If $I_\alpha$ contained an end point of $I_\gamma$, the two intervals could overlap without one being inside the other. Then the order by inclusion would not be a tree. As the end points are avoided, the later interval is inside the earlier one or disjoint from it.
:::

::: answer chk:gchl-relative
1. The set $X \cap \omega_1 = \alpha$ is an ordinal, so $\pi(A) = A \cap \alpha$ depends only on $A$ and $\alpha$. For $A \subseteq \omega_2$ the image $\pi(A)$ depends on all of $X \cap \omega_2$, and there are too many possibilities for this set.
2. For $\alpha \ge \omega$ we have $a \cap \alpha = a$. So the reals of $\mathbf{L}[a]$ are in $\bigcup_\beta L_\beta[a] = L_\gamma[a]$ for $\gamma = \omega_1^{\mathbf{L}[a]}$.
3. No. It is the first uncountable ordinal of $\mathbf{L}[a]$. If it is less than $\omega_1$, then it is countable in $\mathbf{V}$, and not a cardinal.
4. $\mathbf{L}[b] \subseteq \mathbf{L}[a]$, so each ordinal that is countable in $\mathbf{L}[b]$ is countable in $\mathbf{L}[a]$. So $\omega_1^{\mathbf{L}[b]} \le \omega_1^{\mathbf{L}[a]}$.
:::

::: answer chk:gchl-computing
1. The first new set of $L_5$ with one element. The elements of $L_4 \setminus L_3$ begin with the code 4, so it is the set whose only element has the code 4. Its code is $2^4 = 16$.
2. It defines $\{1\}$, a set with one element. The formula $E_1$ defines it already with the parameter $1$, so the sequence gives nothing new.
3. $k - 1 \in A_k$ for each $k$. So $A = \emptyset$.
4. For each $n \ge 1$. At the place $k = 1$ there are only two subsets, $\emptyset$ and $\{0\}$. If we guess both, each set is caught there.
:::

## Exercises

::: solution exr:gchl-order-v3
$L_1 = \{0\}$ and $L_2 = \{0, 1\}$, so $0$ comes first and $1$ second. The sets $\{1\}$ and $2$ are new in $L_3$, so we need the first codes over $L_2$.

The numbers of $0$, $1$, $2$ are $0$, $1$, $3$. We have $(1, 1) = \{\{1\}\}$. The number of $\{1\}$ is $2^1 = 2$, so $\#(1, 1) = 2^2 = 4$. Then $(1, 1, 0) = \{\{(1,1)\}, \{(1,1), 0\}\}$ has the number $2^{16} + 2^{17}$, since $\#\{(1,1)\} = 2^4 = 16$ and $\#\{(1,1), 0\} = 16 + 1 = 17$. In the same way $\#(1, 1, 1) = 2^{16} + 2^{18}$.

*Smaller codes.* A code is a pair $(u, v)$ with the number $2^{2^{\#u}} + 2^{2^{\#u} + 2^{\#v}}$ for $u \ne v$. For the codes $(0, 0, j)$ we have $u = (0, 0) = \{\{0\}\}$ and $\#u = 2$. The other pairs $(k, i)$ with $k \le 1$ have the numbers $\#(0, 1) = 10$, $\#(1, 0) = 12$, $\#(1, 1) = 4$, and larger ones for $i \ge 2$. The codes $(2, \varphi)$, $(3, \varphi, \psi)$ and $(4, i, \varphi)$ contain $\varphi$ in a tuple. As $\#\varphi \ge 48$ for each code, their numbers are at least $2^{2^{48}}$. So the codes with a number less than $\#(1, 1, 0)$ are some of the codes $(0, 0, j)$. They say $x_0 \in x_j$. For $j = 0$ they define $\emptyset$. For $j \ge 1$ they define a subset of $L_2$ that is itself the value of $x_j$. None of these sets is new.

*The two sets.* The code $(1, 1, 0)$ says $x_1 = x_0$. With $a_1 = 1$ it defines $\{1\}$. It defines only sets with one element, so it does not define $2$. The code of $\{1\}$ is $(1, 1, 0)$, and the first code of $2$ is larger. (It is $(1, 1, 1)$, which says $x_1 = x_1$.) So the order is $0, 1, \{1\}, 2$.
:::

::: solution exr:gchl-contains-omega-one
Let $y \in X$ be nonempty. In $L_{\omega_2} = H(\omega_2)$ there is a function from $\omega_1$ onto $y$, since $|y| \le \aleph_1$. So such a function $f$ is in $X$, as $\omega_1$ can be defined. For each $\gamma < \omega_1$ we have $\gamma \in X$, so $f(\gamma) \in X$. So $y \subseteq X$, and $X$ is transitive.

The collapse of a transitive set is the identity. By @thm:gchl-condensation, $X = L_\beta$. Here $\beta$ is a limit ordinal with $\omega_1 < \beta < \omega_2$, since $|X| = \aleph_1$. The collapse moves neither $\omega_1$ nor a subset $A \in X$ of $\omega_1$.
:::

::: solution exr:gchl-subsets-omega-one
In $\mathbf{L}$ we have GCH (@thm:gchl-gch). So $2^{\aleph_1} = \aleph_2$, and there is a bijection in $\mathbf{L}$ from $\omega_2$ onto the set of the subsets of $\omega_1$. The number of functions is $\aleph_1^{\aleph_1} = 2^{\aleph_1} = \aleph_2$: each function is a subset of $\omega_1 \times \omega_1$, and each subset of $\omega_1$ has a characteristic function.
:::

::: solution exr:gchl-konig
Call a node *good* if it has nodes above it on infinitely many levels. $T_0$ is finite, and each node is equal to or above a node of $T_0$. So one node $x_0 \in T_0$ is good. If $x_n \in T_n$ is good, then it has finitely many successors on the level $n + 1$, and each node above $x_n$ is equal to or above one of them. So one of them is good. Let $x_{n + 1}$ be this node. The set $\{x_0, x_1, \dots\}$ is a chain that meets each level.

For height $\omega_1$ the step from $x_n$ to $x_{n+1}$ still works: one of countably many nodes has uncountably many nodes above it. But at the level $\omega$ we have a chain $x_0 <_T x_1 <_T \dots$, and there need not be a node above all of them. The proof fails at the limit steps.
:::

::: solution exr:gchl-l-omega-one
$\omega_1$ is regular and uncountable, so all axioms of ZF without the power set axiom and $\mathbf{V} = \mathbf{L}$ are true in $L_{\omega_1}$ (@prop:cstr-l-kappa). Choice: for a set $F \in L_{\omega_1}$ of nonempty sets, the function that takes the first element for $<_{\mathbf{L}}$ can be defined in $L_{\omega_1}$, since $\vartheta$ defines the order there. By replacement in $L_{\omega_1}$ it is an element of $L_{\omega_1}$.

The power set axiom is false. By @lem:gchl-subsets all subsets of $\omega$ are in $L_{\omega_1}$. A set $p \in L_{\omega_1}$ with all of them as elements would be uncountable. But $p$ is a subset of a countable stage.

Each $x \in L_{\omega_1}$ is countable. A function from $\omega$ onto $x \ne \emptyset$ is in $H(\omega_1) = L_{\omega_1}$. So "each set is countable" is true in $L_{\omega_1}$.
:::

::: solution exr:gchl-reals-order-type
Let $x$ be a real. It is in $L_\alpha$ for a countable $\alpha$ (@lem:gchl-subsets). All $z <_{\mathbf{L}} x$ are in $L_\alpha$, so they are countably many. So each proper initial segment of $(\mathcal{P}(\omega), <_{\mathbf{L}})$ is countable, and its type is at most $\omega_1$. As $\mathcal{P}(\omega)$ is uncountable, the type is $\omega_1$. The same argument gives the type $\omega_1$ for $L_{\omega_1}$. For $\mathcal{P}(\omega_1) \subseteq L_{\omega_2}$ each proper initial segment has at most $\aleph_1$ elements, and the whole set has $\aleph_2$. So the type is $\omega_2$.
:::

::: solution exr:gchl-diamond-functions
Let $h$ be a bijection from $\omega_1 \times \omega_1$ onto $\omega_1$, and let $(A_\alpha)$ be a diamond sequence. Let $E$ be the set of the limit ordinals $\alpha < \omega_1$ with $h[\alpha \times \alpha] = \alpha$. It is a club: it is closed, and above each $\gamma_0$ we find an element as the supremum of a sequence $\gamma_0 < \gamma_1 < \dots$ with $h[\gamma_n \times \gamma_n] \subseteq \gamma_{n+1}$ and $h^{-1}[\gamma_n] \subseteq \gamma_{n+1} \times \gamma_{n+1}$.

If $h^{-1}[A_\alpha]$ is a function from $\alpha$ to $\alpha$, let $f_\alpha$ be this function. If not, let $f_\alpha$ be the constant function $0$ (the empty function for $\alpha = 0$).

Let $f : \omega_1 \to \omega_1$, and let $A = h[f]$, where $f$ is a set of pairs. The set $E'$ of all $\alpha \in E$ with $f[\alpha] \subseteq \alpha$ is a club, by the same method. For $\alpha \in E'$ we have $f \cap (\alpha \times \alpha) = f \restriction \alpha$ and $A \cap \alpha = h[f \restriction \alpha]$. The set of the $\alpha \in E'$ with $A \cap \alpha = A_\alpha$ is stationary, as the intersection of a stationary set with a club. For these $\alpha$ we have $h^{-1}[A_\alpha] = f \restriction \alpha$, so $f_\alpha = f \restriction \alpha$.
:::

::: solution exr:gchl-diamond-injection
Let $i(x)$ be the least $\alpha \ge \omega$ with $A_\alpha = x$. It exists by the proof of @prop:gchl-diamond-ch. If $i(x) = i(y) = \alpha$, then $x = A_\alpha = y$. So $i$ is an injection.

Let $x \subseteq \omega$. The set $\{\alpha : x \cap \alpha = A_\alpha\}$ is stationary, and so is its intersection with the club $\{\alpha : \alpha \ge \omega\}$. For $\alpha \ge \omega$ we have $x \cap \alpha = x$. So $S_x = \{\alpha \ge \omega : A_\alpha = x\}$ is stationary. For $x \ne y$ the sets $S_x$ and $S_y$ are disjoint. There are $2^{\aleph_0} = \aleph_1$ of them.
:::

::: solution exr:gchl-suslin-is-aronszajn
A level is an antichain: if $x <_T y$, then the nodes below $x$ are a proper initial segment of the nodes below $y$, so the heights are different. In a Suslin tree each antichain is countable, so the levels are countable. The other conditions of an Aronszajn tree are a part of the definition of a Suslin tree.

Let $T$ have height $\omega_1$ and countable levels. A cofinal branch has one node on each of the $\aleph_1$ levels, so it is uncountable. Conversely let $B$ be an uncountable chain. Add all nodes below nodes of $B$. The result $B'$ is a chain: let $u \le_T x$ and $v \le_T y$ with $x, y \in B$ and $x \le_T y$. Then $u$ and $v$ are both at or below $y$, so they are comparable. Each level contains at most one node of $B$, so the heights of the nodes of $B$ are unbounded in $\omega_1$. So $B'$ meets each level. A chain that contains $B'$ has no further nodes, since a level has only one node of a chain. So $B'$ is a cofinal branch.
:::

::: solution exr:gchl-dense-orders
1. This is the theorem of Cantor (@thm:dfn-cantor, or @exr:wo-embed-in-q).
2. Let $D$ be a countable dense subset. We first show that $D$ with its order is dense and has no end points. If $d < d'$ are in $D$, then $(d, d')$ is a nonempty open interval of $K$, so it contains a point of $D$. If $d \in D$, there are $x < d$ in $K$ and $w < x$ in $K$, and $(w, d)$ contains a point of $D$. The same holds above $d$. So there is an isomorphism $f : D \to \mathbb{Q}$ by part 1. For $x \in K$ let $F(x) = \sup \{f(d) : d \in D, \ d < x\}$. This is a real number, since $D$ contains points below $x$ and above $x$. If $x < y$, then there are $d < d'$ in $D \cap (x, y)$, and $F(x) \le f(d) < f(d') \le F(y)$. So $F$ is increasing. Let $r \in \mathbb{R}$. The set $\{d \in D : f(d) < r\}$ is nonempty and bounded in $K$. As $K$ is complete, it has a least upper bound $x$, and $F(x) = r$. So $F$ is an isomorphism.
3. $\mathbb{R} \setminus \{0\}$ is dense and has no end points, and the rational numbers different from $0$ are a countable dense subset. It is not countable, so it is not isomorphic to $\mathbb{Q}$. The negative numbers have an upper bound and no least one, so it is not isomorphic to $\mathbb{R}$.
:::

::: solution exr:gchl-special
Let $s \subset t$ be nodes, $s \in T_\alpha$, and $\alpha > 0$. Then $t$ has the value $t(\alpha)$. We show $\sup s < \sup t$. The functions $s$ and $s^\frown t(\alpha) = t \restriction (\alpha + 1)$ are in $T$ by condition (b). By the definition of the successor step, $t(\alpha) > \sup s$. So $\sup s < t(\alpha) \le \sup t$.

For each rational $q$ let $A_q = \{s \in T : s \ne \emptyset, \ \sup s = q\}$. Two different comparable nodes have different suprema, so $A_q$ is an antichain. By condition (a) each node $s \ne \emptyset$ is in some $A_q$. So $T$ is the union of the sets $A_q$ and the antichain $\{\emptyset\}$.
:::

::: solution exr:gchl-union-antichains
Let $T = \bigcup_n A_n$ with antichains $A_n$. A chain has at most one node in each $A_n$, so it is countable. The tree $T$ is uncountable, since each of the $\aleph_1$ levels below $\omega_1$ is nonempty. So one of the countably many sets $A_n$ is uncountable. This is an uncountable antichain, and $T$ is not a Suslin tree.
:::

::: solution exr:gchl-first-sixteen
The codes are $0, 1, 2, 3, 4, 8, 5, 9, 6, 10, 12, 7, 11, 13, 14, 15$. By hand: $L_2$ has the order $0, 1$. Over $L_2$ the formula $E_1$ gives $\{0\} = 1$ (old) and $\{1\}$ with code 2, and $E_2$ gives $\{0, 1\}$ with code 3. Over $L_3 = \{0, 1, \{1\}, 2\}$ the formula $E_1$ gives the new sets with the codes $2^2 = 4$ and $2^3 = 8$. Then $E_2$ with the parameters $(0, 1)$ gives an old set, with $(0, \{1\})$ the code $1 + 4 = 5$, and with $(0, 2)$ the code $1 + 8 = 9$.

Now let $x_1 \in x_0$ be the first formula. Over $L_2$ the parameter $0$ gives $\{b \in L_2 : 0 \in b\} = \{1\}$. So $\{1\}$ is the first new set of $L_3$, and the order of $L_3$ does not change. Over $L_3$ the parameter $0$ gives $\{b \in L_3 : 0 \in b\} = \{1, 2\}$ with the code $2 + 8 = 10$. So the set with code 10 is the first new set of $L_4$.
:::

::: solution exr:gchl-guesses-lean
```lean
import Mathlib

open Cardinal

example (I : Type) (hI : #I = ℵ₁) (A : I → Set ℕ) (h : ∀ x : Set ℕ, ∃ i, A i = x) :
    (𝔠 : Cardinal.{0}) = ℵ₁ := by
  apply le_antisymm
  · have h1 : #(Set ℕ) ≤ #I := mk_le_of_surjective h
    rwa [mk_set, mk_nat, two_power_aleph0, hI] at h1
  · rw [← succ_aleph0]
    exact Order.succ_le_of_lt aleph0_lt_continuum
```
The first half uses that a surjective function from `I` gives $2^{\aleph_0} \le |I|$. The second half is the theorem of Cantor: $\aleph_0 < \mathfrak{c}$, so the successor of $\aleph_0$ is at most $\mathfrak{c}$.
:::

::: solution exr:gchl-omega-one-inaccessible
We work with the model $\mathbf{L}[a]$. As $\omega_1$ is regular and uncountable in $\mathbf{V}$, it is a regular uncountable cardinal in $\mathbf{L}[a]$, by the proof of @prop:gchl-inaccessible.

*It is a successor cardinal there.* Suppose that $\omega_1$ is a limit cardinal in $\mathbf{L}[a]$. The set $a$ is a subset of $\omega_1$, so GCH is true in $\mathbf{L}[a]$ (@thm:gchl-l-of-a). Then for each infinite cardinal $\mu < \omega_1$ of $\mathbf{L}[a]$ the model says $2^\mu = \mu^+ < \omega_1$. So $\omega_1$ is a strong limit and inaccessible in $\mathbf{L}[a]$. This contradicts the hypothesis. So $\omega_1 = (\mu^+)^{\mathbf{L}[a]}$ for some infinite cardinal $\mu$ of $\mathbf{L}[a]$.

*The real $b$.* The ordinal $\mu$ is less than $\omega_1$, so it is countable in $\mathbf{V}$. As in @ex:gchl-omega-one-la there is a real $c$ such that $\mu$ is countable in each inner model that contains $c$. Let $b = \{2n : n \in a\} \cup \{2n + 1 : n \in c\}$. Then $a, c \in \mathbf{L}[b]$, and $\mathbf{L}[a] \subseteq \mathbf{L}[b]$ by @thm:cstr-l-of-a.

*The end.* Let $\gamma < \omega_1$ be an infinite ordinal. In $\mathbf{L}[a]$ there is a function from $\mu$ onto $\gamma$, since $\omega_1$ is the next cardinal after $\mu$ there. This function is in $\mathbf{L}[b]$ too. And $\mathbf{L}[b]$ has a function from $\omega$ onto $\mu$. The composition shows that $\gamma$ is countable in $\mathbf{L}[b]$. So $\omega_1^{\mathbf{L}[b]} \ge \omega_1$. The other inequality is always true.
:::

::: solution exr:gchl-diamond-stationary
Define $s(\alpha) = (A_\alpha, C_\alpha)$ by the recursion of @thm:gchl-diamond, with one change in the property $P$: the set $A$ escapes on $C$ if $A \cap \gamma \ne A_\gamma$ for each $\gamma \in C \cap S$. We use the recursion for all $\alpha < \omega_1$ and keep the guesses for $\alpha \in S$. Property $P$ and the recursion now have the parameter $S$. At a countable $\alpha$ only $S \cap \alpha$ is used.

Suppose that some $A \subseteq \omega_1$ is caught only on a set of $\alpha \in S$ that is not stationary. Then there is a pair $(A, C)$ with a club $C$ such that $A \cap \gamma \ne A_\gamma$ for each $\gamma \in C \cap S$. Take the first one. As before, $s$, $A$ and $C$ can be defined in $L_{\omega_2}$ from $S$.

*A submodel at a place in $S$.* As $\mathbf{V} = \mathbf{L}$, we have $L_{\omega_2} = H(\omega_2)$. By part 3 of @prop:absm-submodels the ordinals $X \cap \omega_1$ for countable $X \preccurlyeq L_{\omega_2}$ with $S \in X$ contain a club. The set $S$ is stationary, so there is such an $X$ with $\alpha = X \cap \omega_1 \in S$.

*The end.* Let $\pi : X \to L_\beta$ be the collapse. Then $\pi(S) = S \cap \alpha$, $\pi(A) = A \cap \alpha$, $\pi(C) = C \cap \alpha$ and $\pi(s) = s \restriction \alpha$. As in the proof of @thm:gchl-diamond, $(A \cap \alpha, C \cap \alpha)$ is the first pair that escapes below $\alpha$, for the property $P$ with $S \cap \alpha$. So $A_\alpha = A \cap \alpha$. And $\alpha \in C$, since $C$ is closed and unbounded in $\alpha$. So $\alpha \in C \cap S$, and $A \cap \alpha \ne A_\alpha$. This is a contradiction.
:::

::: solution exr:gchl-rigid-suslin
Let $(A_\alpha)$ be a diamond sequence, and let $(f_\alpha)$ be the sequence of functions of @exr:gchl-diamond-functions. We repeat the construction of @thm:gchl-suslin-tree, with a change at a limit $\alpha$ with $\omega \cdot \alpha = \alpha$ for which $f_\alpha$ is an automorphism of $T \restriction \alpha$ and not the identity. For the other $\alpha$ nothing changes.

*The changed limit step.* Let $x$ be a node with $f_\alpha(x) \ne x$. Choose a cofinal branch $b$ of $T \restriction \alpha$ through $x$ as in the old proof. In the sealing case it contains an element of $A_\alpha$. The set $b' = f_\alpha[b]$ is a cofinal branch too. An automorphism keeps heights, so $x$ and $f_\alpha(x)$ are different nodes of the same height. So $b' \ne b$.

For each node $y$ we now choose a cofinal branch $b_y$ through $y$, with an element of $A_\alpha$ in the sealing case, and with $b_y \ne b'$. This is possible. In the old proof we start from a node $y_0$ at or above $y$. This node has two different immediate successors, and at most one of them is in $b'$. We continue from the other one. Let the nodes of $T_\alpha$ lie on the branches $b_y$ and on $b$. Then a node is above $b$, and no node is above $b'$. Condition (E) and the sealing work as before. So $T$ is a Suslin tree.

*$T$ is rigid.* Let $F$ be an automorphism of $T$ with $F(x) \ne x$ for some $x$. The nodes are countable ordinals, so $F$ is a function from $\omega_1$ to $\omega_1$. The set of the $\alpha > x$ with $\omega \cdot \alpha = \alpha$ is a club. So there is such an $\alpha$ with $f_\alpha = F \restriction \alpha$. As $T \restriction \alpha = \alpha$ and $F$ keeps heights, $f_\alpha$ is an automorphism of $T \restriction \alpha$, and it is not the identity. At this step a node $z \in T_\alpha$ was put above the branch $b$. The nodes below $F(z)$ are the elements of $F[b] = b'$, and $F(z)$ has the height $\alpha$. But no node of height $\alpha$ is above $b'$. This is a contradiction.
:::

::: solution exr:gchl-kurepa
1. As in the solution of @exr:gchl-l-omega-one all elements of $L_{\omega_1}$ are countable. Take a countable $X \preccurlyeq L_{\omega_1}$ with $\alpha + 1 \subseteq X$. By question 3 of the check for Section 3.3, $X = L_\gamma$ for a countable $\gamma$, and $\gamma > \alpha$. So there is such a $\gamma$, and there is a least one. We note that $f(\alpha) \le f(\alpha')$ for $\alpha \le \alpha'$.

2. Let $(\alpha, y) \in T$ with $y = B \cap \alpha$. The elements at or below $(\alpha, y)$ are the pairs $(\xi, B \cap \xi)$ with $\xi \le \alpha$. They are well-ordered as the ordinals $\xi$ are. So $T$ is a tree, and $(\alpha, y)$ has the height $\alpha$. As $\emptyset \in \mathcal{F}$, no level below $\omega_1$ is empty. The level of $\alpha$ is contained in $\{\alpha\} \times L_{f(\alpha)}$, so it is countable. For $B \in \mathcal{F}$ the set $\{(\alpha, B \cap \alpha) : \alpha < \omega_1\}$ is a chain that meets each level. If $B \ne B'$, then $B \cap \alpha \ne B' \cap \alpha$ for some $\alpha$, so the branches are different.

3. $L_{\omega_1}$ is an element of $L_{\omega_2}$ that can be defined there, and so is the function $f$. All subsets of $\omega_1$ are in $L_{\omega_2}$. So $\mathcal{F}$ is definable in $L_{\omega_2}$. A list $(B_\xi : \xi < \omega_1)$ of subsets of $\omega_1$ is a set whose transitive closure has at most $\aleph_1$ elements. So it is in $H(\omega_2) = L_{\omega_2}$. The first list of all elements of $\mathcal{F}$ is definable in $L_{\omega_2}$ without parameters, since the order is definable there. So it is in each $X \preccurlyeq L_{\omega_2}$.

4. The smallest elementary submodel that contains a set $Y$ as a subset is the set of all elements that can be defined in $L_{\omega_2}$ with parameters in $Y$. By the test of Tarski and Vaught it is an elementary submodel: a true statement $\exists y\, \varphi$ has a first witness, and this witness is definable. If $Y$ is countable, it is countable. So the $X_\nu$ exist and are countable, and the sequence $(\alpha_\nu)$ is strictly increasing and continuous. We have $\alpha_\nu \in B$ if and only if $\alpha_\nu \notin B_\nu$. So $B \ne B_\nu$ for each $\nu < \omega_1$.

5. Let $\alpha = \alpha_\nu$ and $\gamma = f(\alpha)$. Let $\pi : X_\nu \to L_\beta$ be the collapse. By @ex:gchl-collapse-omega-two, $\pi(\omega_1) = \alpha$, and $L_\beta$ satisfies "$\alpha$ is uncountable". In $L_{\omega_1}$ each set is countable, and $L_\gamma \preccurlyeq L_{\omega_1}$ with $\alpha \in L_\gamma$. So $L_\gamma$ contains a function from $\omega$ onto $\alpha$. If $\gamma \le \beta$, this function would be in $L_\beta$. So $\beta < \gamma$, and $L_\beta \in L_\gamma$.

   For $\eta < \nu$ we have $X_\eta \preccurlyeq X_\nu$. So $X_\eta$ can be described inside $X_\nu$: $X_0$ is the smallest elementary submodel of $X_\nu$, $X_{\eta + 1}$ is the smallest one that contains $X_\eta \cup \{\alpha_\eta\}$, and at limits there are unions. As $\pi$ is an isomorphism, the sets $\pi[X_\eta]$ are described in the same way in $L_\beta$. For ordinals below $\alpha$ the map $\pi$ is the identity, so $\pi[X_\eta] \cap \alpha = \alpha_\eta$. So the sequence $(\alpha_\eta : \eta < \nu)$ is given by a recursion from the set $L_\beta$ and the ordinal $\nu$, which uses satisfaction in $L_\beta$. This recursion can be done in $L_{\omega_1}$, where the axioms of ZF without the power set axiom are true. So the sequence is definable in $L_{\omega_1}$ from $L_\beta$ and $\nu$. As $L_\beta, \nu \in L_\gamma$ and $L_\gamma \preccurlyeq L_{\omega_1}$, the sequence is in $L_\gamma$. (Here $\nu \le \alpha_\nu = \alpha$.)

   By part 3 the list is in $X_\nu$. As in @eq:gchl-restrict, its image is $(B_\xi \cap \alpha : \xi < \alpha)$, and it is in $L_\beta \subseteq L_\gamma$. For $\eta < \nu$ we have $\eta \le \alpha_\eta < \alpha$. So $B \cap \alpha = \{\alpha_\eta : \eta < \nu, \ \alpha_\eta \notin B_\eta \cap \alpha\}$ is definable in $L_\gamma$ from two of its elements. As separation is true in $L_\gamma$, we get $B \cap \alpha \in L_\gamma$.

6. Let $\alpha < \omega_1$. If $\alpha \le \alpha_0$, then $B \cap \alpha = \emptyset$. If $\alpha = \alpha_\nu$ for some $\nu$, we use part 5. In all other cases there is $\nu$ with $\alpha_\nu < \alpha < \alpha_{\nu + 1}$, since the sequence is continuous and unbounded. Then $B \cap \alpha$ is $B \cap \alpha_\nu$ or $(B \cap \alpha_\nu) \cup \{\alpha_\nu\}$. By part 5 both sets are in $L_{f(\alpha_\nu)} \subseteq L_{f(\alpha)}$. So $B \in \mathcal{F}$. But by part 4, $B$ is not in the list of all elements of $\mathcal{F}$. This is a contradiction. So $\mathcal{F}$ has at least $\aleph_2$ elements, and $T$ is a Kurepa tree.
:::
