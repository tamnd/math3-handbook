---
title: The word problem
---

A presentation describes a group with finitely many symbols. Can you then compute in the group? The first question is whether a given word equals $e$. Dehn posed this question in 1911, with two related ones, for the groups that arise in topology [@dehn1911].

::: definition def:pres-word-problem
Let $G = \langle S \mid R \rangle$ with $S$ and $R$ finite. The *word problem* for the presentation asks for an algorithm that takes a word $w$ in $S$ and decides whether $w = e$ in $G$, that is, whether $w \in \langle\langle R \rangle\rangle$.
:::

Two words $u$ and $v$ are equal in $G$ exactly when $u v^{-1} = e$. So an algorithm for the word problem also decides equality.

## Groups where it is solvable

*Free groups.* In $F(S)$ a word equals $e$ exactly when its reduced form is the empty word, by @thm:pres-reduced-unique. The stack algorithm of @alg:pres-reduce decides this in time proportional to the length of $w$.

*Free abelian groups.* The group $\langle a, b \mid a b a^{-1} b^{-1} \rangle$ is isomorphic to $\mathbb{Z}^2$ by @prop:pres-z2, with $a \mapsto (1, 0)$ and $b \mapsto (0, 1)$. A word equals $e$ exactly when the exponents of $a$ in it add up to 0 and the exponents of $b$ add up to 0. For example, $a b^2 a^{-1} b^{-2} = e$, but $a b a b^{-1} \neq e$.

*Finite groups.* Suppose that you know that $G$ is finite. Run the Todd-Coxeter method over the subgroup $\{e\}$. It stops by the remark after @alg:pres-todd-coxeter, and its table has one row for each element of $G$. Row 1 is the identity, and a word $w$ equals $e$ exactly when the walk of $w$ from row 1 returns to row 1. The function `Trace` in the package `toddcoxeter` follows such a walk. For $\langle a, b \mid a^2, b^3, (ab)^3 \rangle \cong A_4$, the word $(ab^{-1})^3$ returns to row 1 and $(ab)^2$ does not.

The finite case has a gap: the method gives no answer until it stops, and you cannot always tell in advance whether it will stop.

## Groups where it is not solvable

::: theorem thm:pres-novikov-boone (Novikov-Boone theorem)
There is a finite presentation $\langle S \mid R \rangle$ with an unsolvable word problem: no algorithm decides, for every word $w$ in $S$, whether $w = e$.
:::

Novikov proved this in 1955, and Boone proved it independently [@boone1959]. Both constructions encode the halting problem for Turing machines into the relations, and we do not give them here. Adian in 1955 and Rabin in 1958 proved a related result: no algorithm decides whether a finite presentation gives the trivial group.

This result limits the Todd-Coxeter method. For each finite presentation of the trivial group, the enumeration over $\{e\}$ stops. Suppose that some computable function of the length of a presentation bounds the number of rows that it defines. Then you could decide triviality: run the method up to that bound, and check whether one row remains. So no such bound exists, and the trivial group of @sec:pres-presentations with its 12 rows is a mild example.

## Braids

A braid on three strands joins three points at the top to three points at the bottom by three strings that go down without turning back. @fig:pres-braids draws two braids. You can move the strings without cutting them and without passing one through another, and two braids are the same when one moves into the other. Two braids compose by stacking the first above the second.

Let $\sigma_1$ be the braid in which the strand in place 1 crosses over the strand in place 2, and $\sigma_2$ the same for places 2 and 3. @fig:pres-braids shows that $\sigma_1 \sigma_2 \sigma_1$ and $\sigma_2 \sigma_1 \sigma_2$ are the same braid: in both, the same pairs of strands cross with the same strand on top. Artin showed in 1925 that this is the only relation that you need [@artin1925]. The braid group on three strands is
$$ B_3 = \langle \sigma_1, \sigma_2 \mid \sigma_1 \sigma_2 \sigma_1 = \sigma_2 \sigma_1 \sigma_2 \rangle . $$ {#eq:pres-braid-group}

::: figure fig:pres-braids {fig=a3-pres-braids width=0.9}
The braid relation. (a) The braid $\sigma_1 \sigma_2 \sigma_1$, read from top to bottom. (b) The braid $\sigma_2 \sigma_1 \sigma_2$. In both, strand 1 crosses over strands 2 and 3, and strand 2 crosses over strand 3. Each strand keeps one colour.
:::

Two homomorphisms from von Dyck's theorem show what $B_3$ contains.

1. *Onto $S_3$.* The map $\sigma_1 \mapsto (1\ 2)$, $\sigma_2 \mapsto (2\ 3)$ respects the relation, since both sides go to $(1\ 3)$. It records where each strand ends. If you add the relations $\sigma_1^2 = \sigma_2^2 = e$, you get $\langle a, b \mid a^2, b^2, (ab)^3 \rangle \cong S_3$ (@exr:pres-two-reflections).
2. *Onto $\mathbb{Z}$.* The map $\sigma_1, \sigma_2 \mapsto 1$ respects the relation, since both sides have three letters. It counts crossings with sign. So $\sigma_1^m \mapsto m$, and $\sigma_1$ has infinite order in $B_3$.

The word problem for braid groups is solvable, and fast algorithms for it are known. So $B_3$ is an infinite group in which you can compute, while the Todd-Coxeter method never stops for it.

::: check chk:pres-word-problem
1. Decide whether $a b a^{-1} b^{-1} a b^{-1} a^{-1} b = e$ in $F_2$, and in $\mathbb{Z}^2$.
2. Show that $\sigma_1 \sigma_2 \neq \sigma_2 \sigma_1$ in $B_3$.
3. Show that $(\sigma_1 \sigma_2)^3$ and $(\sigma_1 \sigma_2 \sigma_1)^2$ have the same image in $S_3$ and in $\mathbb{Z}$.
:::
