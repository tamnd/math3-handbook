---
title: The complete Boolean algebra of a poset
---

The conditions of a poset are some of the things that you can say about the generic object. This section adds all other things that the conditions can say together. The result is a complete Boolean algebra, and it depends only on the poset.

## What the nine conditions can say

Let $g: 2 \to 2$ be the function that $\operatorname{Fn}(2, 2)$ describes. There are four possible functions: $00$, $01$, $10$ and $11$. Each condition allows some of them:
$$ \mathbb{1} \mapsto \{00, 01, 10, 11\}, \quad 0{\cdot} \mapsto \{00, 01\}, \quad {\cdot}1 \mapsto \{01, 11\}, \quad 01 \mapsto \{01\}, \quad \dots $$
The nine conditions give nine of the 15 nonempty subsets of $\{00, 01, 10, 11\}$: the full set, four sets with two elements and four sets with one element. Six sets are missing. For example, $\{00, 11\}$ is the statement "the two values are equal". No condition says this. But it is what the conditions $00$ and $11$ say when they are joined by "or".

If we add the six missing sets and the empty set, we get the algebra of all 16 subsets of a set with four elements. In it each statement has a negation, and each family of statements has a disjunction. The nine conditions are *dense* in it: each nonempty set contains the set of some condition.

## Complete Boolean algebras

We use Boolean algebras as in F2 (@def:bool-algebra), with the order $a \le b \iff a \wedge b = a$. We write $\neg a$ for the complement of $a$.

::: definition def:fpos-complete-algebra (Complete Boolean algebra)
A **complete Boolean algebra** is a Boolean algebra $B$ in which each set $S \subseteq B$ has a least upper bound $\bigvee S$ and a greatest lower bound $\bigwedge S$. We write $B^+$ for the set of the nonzero elements of $B$, with the order of $B$.
:::

The set $B^+$ is a forcing poset with the largest element 1. Two elements $a, b \in B^+$ are compatible if and only if $a \wedge b \ne 0$. We need one law for infinite joins:
$$ a \wedge \bigvee S = \bigvee \{a \wedge s : s \in S\} . $$
The left side is an upper bound of all $a \wedge s$. Let $u$ be any upper bound of them. For $s \in S$ we have $s = (a \wedge s) \vee (\neg a \wedge s) \le u \vee \neg a$. So $\bigvee S \le u \vee \neg a$, and $a \wedge \bigvee S \le a \wedge u \le u$. In particular, if $a \wedge s = 0$ for all $s \in S$, then $a \wedge \bigvee S = 0$.

In $B^+$ the order can be read from compatibility. If $a \not\le b$, then $a \wedge \neg b$ is a nonzero element below $a$ that is incompatible with $b$. Many posets have the same property.

::: definition def:fpos-separative (Separative poset)
A forcing poset $\mathbb{P}$ is a **separative poset** if for all $p, q \in \mathbb{P}$ with $p \not\le q$ there is an $r \le p$ with $r \perp q$.
:::

::: example ex:fpos-separative (Separative or not)
$\operatorname{Fn}(I, J, \kappa)$ is separative if $J$ has at least two elements. Let $p \not\supseteq q$, and take $(i, j) \in q \setminus p$. If $i \in \operatorname{dom}(p)$, then $p \perp q$. If not, then $r = p \cup \{(i, j')\}$ with $j' \ne j$ is incompatible with $q$.

The poset $\{\mathbb{1}, a\}$ with $a < \mathbb{1}$ is not separative: $\mathbb{1} \not\le a$, but each condition is compatible with $a$. The poset of the infinite subsets of $\omega$ with $\subseteq$ is not separative either. Take $p = \omega$ and $q = \omega \setminus \{0\}$. Each infinite set is compatible with $q$. The condition $q$ looks stronger than $p$, but for the generic object it says nothing new.
:::

## Regular open sets

Where do we find a complete Boolean algebra for a given poset? The answer comes from topology. Look at the open set $U = (0, 1) \cup (1, 2)$ in $\mathbb{R}$. The point 1 is missing, but this is a gap without room. The interior of the closure of $U$ fills it: $\operatorname{int} \overline{U} = \operatorname{int} [0, 2] = (0, 2)$.

::: figure fig:fpos-regular-open {fig=f9-fpos-regular-open width=0.85}
Top: the open set $U = (0, 1) \cup (1, 2)$. Middle: its closure $[0, 2]$. Bottom: the interior $(0, 2)$ of the closure. The set $U$ is not regular open, and $(0, 2)$ is the regular open set that $U$ gives.
:::

::: definition def:fpos-regular-open (Regular open set)
Let $X$ be a topological space. An open set $U \subseteq X$ is a **regular open set** if $U = \operatorname{int} \overline{U}$. We write $\operatorname{RO}(X)$ for the set of all regular open sets of $X$, ordered by inclusion.
:::

@fig:fpos-regular-open shows the example. For an open set $U$ let $\neg U = \operatorname{int}(X \setminus U)$. This is the largest open set that has no common point with $U$. So for open sets $U$ and $V$:
$$ U \cap V = \emptyset \iff V \subseteq \neg U . $$

::: lemma lem:fpos-regular-open (Rules for open sets)
Let $U$ and $V$ be open sets in $X$.

1. If $U \subseteq V$, then $\neg V \subseteq \neg U$. Moreover $U \subseteq \neg \neg U$ and $\neg \neg \neg U = \neg U$.
2. $\operatorname{int} \overline{U} = \neg \neg U$. So $U$ is regular open if and only if $U = \neg \neg U$, and each set $\neg U$ is regular open.
3. $\neg \neg (U \cap V) = \neg \neg U \cap \neg \neg V$.
:::

::: proof
*Part 1.* If $U \subseteq V$, then $\neg V$ has no common point with $U$, so $\neg V \subseteq \neg U$. The sets $\neg U$ and $U$ have no common point, so $U \subseteq \neg \neg U$. We apply this to $\neg U$ and get $\neg U \subseteq \neg \neg \neg U$. The other inclusion comes from $U \subseteq \neg \neg U$ by the first statement.

*Part 2.* The complement of $\operatorname{int}(X \setminus U)$ is $\overline{U}$. So $\neg \neg U = \operatorname{int}(X \setminus \neg U) = \operatorname{int} \overline{U}$. The set $\neg U$ is regular open by part 1.

*Part 3.* The inclusion $\subseteq$ follows from part 1. For the other one, let $N = \neg (U \cap V)$. We show that $N$ has no common point with $\neg \neg U \cap \neg \neg V$. We have $N \cap U \cap V = \emptyset$, so $N \cap U \subseteq \neg V$. Hence $N \cap U \cap \neg \neg V = \emptyset$, so $N \cap \neg \neg V \subseteq \neg U$. Hence $N \cap \neg \neg V \cap \neg \neg U = \emptyset$.
:::

::: proposition prop:fpos-regular-open-algebra (The algebra of the regular open sets)
Let $X$ be a nonempty topological space. Then $\operatorname{RO}(X)$ is a complete Boolean algebra. Its operations are
$$ U \wedge V = U \cap V, \qquad U \vee V = \neg \neg (U \cup V), \qquad \bigvee S = \neg \neg \bigcup S, \qquad \bigwedge S = \operatorname{int} \bigcap S , $$
the complement of $U$ is $\neg U$, and $0 = \emptyset$, $1 = X$.
:::

::: proof
*Joins.* Let $S \subseteq \operatorname{RO}(X)$. The set $\neg \neg \bigcup S$ is regular open and contains each $U \in S$. If a regular open set $W$ contains each $U \in S$, then $\bigcup S \subseteq W$, and so $\neg \neg \bigcup S \subseteq \neg \neg W = W$. So it is the least upper bound.

*Meets.* Let $W = \operatorname{int} \bigcap S$. For $U \in S$ we have $\neg \neg W \subseteq \neg \neg U = U$. So $\neg \neg W$ is an open subset of $\bigcap S$, and $\neg \neg W \subseteq W$. So $W$ is regular open. It contains each open set that is contained in all $U \in S$. For two sets, $U \cap V$ is open already.

*Complements.* $U \cap \neg U = \emptyset$. The set $\neg (U \cup \neg U)$ has no common point with $U$ and none with $\neg U$. So it is a subset of $\neg U \cap \neg \neg U = \emptyset$, and $U \vee \neg U = \neg \emptyset = X$.

*The distributive laws.* By part 3 of the lemma,
$$ U \wedge (V \vee W) = \neg \neg U \cap \neg \neg (V \cup W) = \neg \neg \bigl( (U \cap V) \cup (U \cap W) \bigr) = (U \wedge V) \vee (U \wedge W) . $$
The other law follows from this one: $(U \vee V) \wedge (U \vee W) = \bigl( (U \vee V) \wedge U \bigr) \vee \bigl( (U \vee V) \wedge W \bigr) = U \vee (U \wedge W) \vee (V \wedge W) = U \vee (V \wedge W)$.
:::

## The theorem

Now let $\mathbb{P}$ be a forcing poset. The sets that are closed downward, which we called open in @def:fpos-dense, are the open sets of a topology on $\mathbb{P}$: unions and intersections of such sets are again closed downward. In the rest of the chapter $\mathbb{P}$ carries this topology, and $\operatorname{RO}(\mathbb{P})$ is the algebra of its regular open sets. For open $U$ the sets $\neg U$ and $\neg \neg U$ are easy to read:
$$ \neg U = \{q : q \perp u \text{ for all } u \in U\}, \qquad \neg \neg U = \{q : U \text{ is dense below } q\} . $$
Indeed, $q \in \neg U$ if and only if the smallest open set $\mathord{\downarrow} q = \{r : r \le q\}$ that contains $q$ has no common element with $U$. We define
$$ e(p) = \operatorname{int} \overline{\mathord{\downarrow} p} = \neg \neg \mathord{\downarrow} p = \{q : \text{each } r \le q \text{ is compatible with } p\} . $$

::: theorem thm:fpos-completion (Completion of a poset)
Let $\mathbb{P}$ be a forcing poset, and let $B = \operatorname{RO}(\mathbb{P})$.

1. $B$ is a complete Boolean algebra, and the map $e: \mathbb{P} \to B^+$ has these properties for all $p, q \in \mathbb{P}$:
   - if $p \le q$, then $e(p) \le e(q)$;
   - if $p \perp q$, then $e(p) \wedge e(q) = 0$;
   - for each $b \in B^+$ there is an $r \in \mathbb{P}$ with $e(r) \le b$.
2. $e(p) \le e(q)$ if and only if each extension of $p$ is compatible with $q$. If $\mathbb{P}$ is separative, then $e(p) \le e(q)$ if and only if $p \le q$.
3. Let $C$ be a complete Boolean algebra, and let $f: \mathbb{P} \to C^+$ have the three properties of part 1. Then there is exactly one isomorphism $h: B \to C$ with $h(e(p)) = f(p)$ for all $p \in \mathbb{P}$.
:::

The pair $(B, e)$ is the **Boolean completion** of $\mathbb{P}$. Part 3 says that it is unique up to a unique isomorphism. The proofs of parts 1 and 2 are short. Part 3 is longer. On a first reading you can go on after part 2.

::: proof
*Part 1.* $B$ is a complete Boolean algebra by @prop:fpos-regular-open-algebra. Since $p \in e(p)$, the set $e(p)$ is not empty. The first property is clear from the definition of $e$ and part 1 of @lem:fpos-regular-open. If $p \perp q$, then $\mathord{\downarrow} p \cap \mathord{\downarrow} q = \emptyset$, so $e(p) \cap e(q) = \neg \neg \emptyset = \emptyset$ by part 3 of the lemma. For the third property take any $r \in b$. Then $\mathord{\downarrow} r \subseteq b$, and $e(r) \subseteq \neg \neg b = b$.

*Part 2.* If $e(p) \subseteq e(q)$, then $p \in e(q)$. If $p \in e(q)$, then $\mathord{\downarrow} p \subseteq e(q)$ and $e(p) \subseteq \neg \neg e(q) = e(q)$. So $e(p) \le e(q)$ is the same as $p \in e(q)$, and this is the statement on the extensions of $p$. If $\mathbb{P}$ is separative and $p \not\le q$, then some $r \le p$ is incompatible with $q$, so $e(p) \not\le e(q)$.

*Part 3.* We use only the three properties, so all facts below hold for $(B, e)$ and for $(C, f)$. We state them for $f$.

(a) *$p \perp q$ if and only if $f(p) \wedge f(q) = 0$.* One direction is the second property. If $r \le p$ and $r \le q$, then $0 \ne f(r) \le f(p) \wedge f(q)$.

(b) *$f(p) \le f(q)$ if and only if each extension of $p$ is compatible with $q$.* If $r \le p$ and $r \perp q$, then $f(r) \le f(p)$ and $f(r) \wedge f(q) = 0$, so $f(p) \not\le f(q)$. If $f(p) \not\le f(q)$, then $f(r) \le f(p) \wedge \neg f(q)$ for some $r$. By (a), $r$ and $p$ have a common extension $s$, and $s \perp q$, since $f(s) \wedge f(q) = 0$.

(c) *Each $c \in C$ is the join of all $f(p)$ with $f(p) \le c$.* Let $d$ be this join. Then $d \le c$. If $d \ne c$, then $c \wedge \neg d \ne 0$, so $f(p) \le c \wedge \neg d$ for some $p$. Then $f(p) \le d$ by the definition of $d$, and $f(p) \le \neg d$. So $f(p) = 0$, a contradiction.

Now define
$$ h(b) = \bigvee \{f(p) : e(p) \le b\} \text{ for } b \in B, \qquad k(c) = \bigvee \{e(p) : f(p) \le c\} \text{ for } c \in C . $$

(d) *$f(q) \le h(b)$ if and only if $e(q) \le b$.* If $e(q) \le b$, then $f(q)$ is one of the elements of the join. Now let $e(q) \not\le b$. Then $e(r) \le e(q) \wedge \neg b$ for some $r$, and by (a) there is a common extension $s$ of $r$ and $q$. So $e(s) \le \neg b$. If $e(p) \le b$, then $e(s) \wedge e(p) = 0$, so $s \perp p$ and $f(s) \wedge f(p) = 0$. By the law for infinite joins, $f(s) \wedge h(b) = 0$. Since $0 \ne f(s) \le f(q)$, we get $f(q) \not\le h(b)$.

By (d) and (c), $k(h(b)) = \bigvee \{e(q) : e(q) \le b\} = b$. The roles of $e$ and $f$ can be exchanged, so $h(k(c)) = c$. Both maps keep the order $\le$. So $h$ is an isomorphism of orders, and hence of Boolean algebras, since the order fixes the operations.

*The condition $h(e(p)) = f(p)$.* By (d), $f(q) \le h(e(p))$ if and only if $e(q) \le e(p)$. By (b) this holds if and only if $f(q) \le f(p)$, since both say the same about $q$ and $p$. So the elements $h(e(p))$ and $f(p)$ have the same $f(q)$ below them, and by (c) they are equal.

*Uniqueness.* An isomorphism $h'$ with $h' \circ e = f$ keeps all joins. So $h'(b) = h' \bigl( \bigvee \{e(p) : e(p) \le b\} \bigr) = \bigvee \{f(p) : e(p) \le b\} = h(b)$ by (c).
:::

::: example ex:fpos-completions (Three completions)
*The nine conditions.* The map from $\operatorname{Fn}(2, 2)$ to the subsets of $\{00, 01, 10, 11\}$ at the start of this section has the three properties. So the completion of $\operatorname{Fn}(2, 2)$ is the algebra with 4 atoms and 16 elements. Section 4.9 finds the same numbers by a program.

*The chain.* In $\{\mathbb{1}, a\}$ with $a < \mathbb{1}$ we get $e(\mathbb{1}) = e(a) = \{\mathbb{1}, a\}$. The completion has the two elements 0 and 1. The map $e$ is not one-to-one: it forgets a difference that has no meaning for generic filters.

*Finite binary conditions.* For $\operatorname{Fn}(\omega, 2)$ take $C = \operatorname{RO}(2^\omega)$ and $f(p) = \{x \in 2^\omega : p \subseteq x\}$. These sets are open and closed, so they are regular open, and they form a basis of the topology. The three properties hold, so $\operatorname{RO}(\operatorname{Fn}(\omega, 2)) \cong \operatorname{RO}(2^\omega)$.
:::

::: pitfall
If $\mathbb{P} \in M$, then $M$ can build its own completion $B = \operatorname{RO}(\mathbb{P})^M$. In $M$ each subset of $B$ has a join. Seen from $V$, the algebra $B$ is countable, and a set $S \subseteq B$ that is not in $M$ need not have a join. "Dense" is absolute, but "complete" is not.
:::

The elements of $\operatorname{RO}(\mathbb{P})$ can serve as truth values. The condition $p$ decides that the statement $b$ is true if $e(p) \le b$. Scott and Solovay built forcing on this idea, and Chapter 5 comes back to it.

::: check chk:fpos-completion
1. Which of the sets $(0, 1) \cup (2, 3)$, $\mathbb{R} \setminus \{0\}$ and $(0, 1) \cup (1, 2) \cup (3, 4)$ are regular open in $\mathbb{R}$? For the others, give $\neg \neg U$.
2. Give the completion of the poset $\{\mathbb{1}, a, b\}$ with $a \perp b$. How many elements does it have?
3. Show that $D \subseteq \mathbb{P}$ is predense if and only if $\bigvee \{e(d) : d \in D\} = 1$ in $\operatorname{RO}(\mathbb{P})$.
4. In the poset of the infinite subsets of $\omega$ with $\subseteq$, show that $e(a) \le e(b)$ if and only if $a \setminus b$ is finite.
:::
