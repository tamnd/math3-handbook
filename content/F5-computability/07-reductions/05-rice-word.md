---
title: Words, groups and tiles
---

In 1914 Axel Thue asked for a method that decides when two words can be turned into each other by a given list of replacements. The question is older than the halting problem, and it comes from algebra. Post and Markov answered it in 1947, both with Turing machines.

::: definition def:rice-thue-system (Thue system, word problem)
Let $\Sigma$ be a finite alphabet.

1. A *semi-Thue system* is a finite set of rules $u \to v$, with $u$ and $v$ words over $\Sigma$. A word $x u y$ *rewrites* in one step to $x v y$, and $x \Rightarrow^* y$ means that $y$ comes from $x$ by finitely many steps.
2. A **Thue system** uses its rules in both directions. Two words are *equivalent*, $x \sim y$, if a chain of steps, each by a rule or by a rule turned round, leads from $x$ to $y$.
3. The **word problem for semigroups** asks, for a Thue system and two words $x$ and $y$, whether $x \sim y$.
:::

The relation $\sim$ is an equivalence relation, and $x \sim y$ implies $z x z' \sim z y z'$. So the classes of nonempty words form a semigroup under concatenation, the semigroup with generators $\Sigma$ and relations $u = v$. Every finitely presented semigroup arises this way, and $x \sim y$ says that $x$ and $y$ are the same element. For example, the rules $ba \to ab$ give the free commutative semigroup on $a$ and $b$: every word is equivalent to exactly one word $a^m b^n$, so this word problem is decidable.

## The system of a machine

Let $M$ be a Turing machine with a state $h$ that has no rows, whose states and tape symbols are letters other than $[$ and $]$. Write the configuration $u\,q\,v$ as the word $[u q v]$. The system $T_M$ has these rules:

1. $q] \to q \sqcup]$ for each state $q \neq h$, which gives the head a blank to read at the right end;
2. $q a \to b p$ for each row $q, a \mapsto b, \mathrm{R}, p$;
3. $c q a \to p c b$ for each row $q, a \mapsto b, \mathrm{L}, p$ and each tape symbol $c$, and $[q a \to [p \sqcup b$;
4. $h a \to h$ and $a h] \to h]$ for each tape symbol $a$, which erase the tape once $h$ is entered.

Each rule has exactly one state on each side, so every word that a chain reaches from $[q_0 w]$ has one state. On such a word at most one rule applies, at one place. Rules 1 to 3 look at the state $q \ne h$ and the letters beside it, and $M$ has at most one row for $q$ and the letter it reads. In the state $h$, rule $h a \to h$ needs a letter after $h$, and $a h] \to h]$ needs $h$ at the end. So the semi-Thue system $T_M$ is *deterministic* on these words: from $[q_0 w]$ it follows the run of $M$, with blanks added at the right end. If the run enters $h$, it then erases the tape down to $[h]$. The Go function `ThueFromTM` builds $T_M$, and `Derive` applies its rules. For the busy beaver $\mathrm{BB}_2$, $T_M$ has $14$ rules, and @fig:rice-thue shows the derivation.

::: figure fig:rice-thue {fig=f5-rice-thue width=1.0}
The derivation of $[H]$ from $[A]$ in the system of the busy beaver with two states. Each arrow is one rule, named on its left: the rule $B] \to B \sqcup]$ adds a blank, the rows of the machine make the steps, and the rules of $H$ erase the tape. The steps that the machine takes are $6$ of the $12$.
:::

::: theorem thm:rice-word-semigroups (Post, Markov)
There is a Thue system $T$ such that $K \le_m \{ \pi(x, y) : x \sim y \text{ in } T \}$, with words coded by numbers. So the word problem for semigroups is not decidable, even for one fixed finitely presented semigroup.
:::

::: proof
Let $M_K$ be the machine of the proof of @thm:rice-pcp, which enters its state $h$ with no rows on the input $1^e$ exactly when $e \in K$. Let $T = T_{M_K}$. The map $e \mapsto ([q_0 1^e], [h])$ is computable, and we show that $[q_0 1^e] \sim [h]$ exactly when $M_K$ on $1^e$ enters $h$.

If the run enters $h$, the rules derive $[h]$ from $[q_0 1^e]$, as described above. Conversely, let $x_0 = [q_0 1^e], x_1, \dots, x_n = [h]$ be a shortest chain. Suppose some step goes backwards, from $x_i$ to $x_{i + 1}$ by a rule turned round, so that $x_{i + 1} \to x_i$; take the last such $i$. No rule applies to $[h]$, so $i + 1 < n$, and $x_{i + 1} \to x_{i + 2}$ is a forward step. Since $x_{i + 1}$ has one state, at most one rule applies to it, so $x_i = x_{i + 2}$. Then $x_{i + 1}$ and $x_{i + 2}$ can be left out of the chain, which contradicts its choice. So every step goes forward, and the chain is the deterministic derivation from $[q_0 1^e]$. It follows the run of $M_K$ until $h$ appears, and $h$ does appear, in $[h]$.
:::

The proof of Post shows why determinism matters. A chain may go back and forth, and only determinism lets each backward step be cancelled. Testing $[A] \sim [H]$ by a search over words of up to $9$ letters, with the Go function `Equal`, finds the chain of @fig:rice-thue again.

For groups, the relations hold in both directions by definition, and each generator has an inverse. The machine must then be simulated inside a group, which is much harder.

::: theorem thm:rice-word-groups (Novikov, Boone; stated)
There is a group with finitely many generators and finitely many relations whose word problem is not decidable.
:::

Novikov published a proof in 1955, and Boone a different one in 1959. The theorem reaches topology: every finitely presented group is the fundamental group of a closed manifold of dimension $4$, and Markov used this in 1958 to prove that no algorithm decides whether two such manifolds are homeomorphic.

## Tiles

A **Wang tile** is a unit square with a colour on each edge. Given a finite set of tiles, a *tiling* of a region places a copy of a tile on each unit square, without turning it, so that two tiles that share an edge give it the same colour. Hao Wang asked in 1961 whether a method decides if a set of tiles tiles the whole plane.

The tiles of @fig:rice-wang add a binary carry. The tile with south colour $b$ and east colour $c$ has north colour $b \oplus c$, the sum modulo $2$, and west colour $b \wedge c$, the carry. If the bottom row shows $0000$ and every right edge brings a carry of $1$, the north edges of row $r$ spell $r + 1$ in binary, so the tiling counts. The Go function `Tiling` searches by backtracking and checks that this tiling of $8$ rows is the only one with this border.

::: figure fig:rice-wang {fig=f5-rice-wang width=1.0}
Left, the four counter tiles, with the colours $0$ and $1$ on their edges. Right, the only tiling of $8$ rows of $4$ tiles with the bottom edge $0000$ and the carry $1$ on the right. Each row adds $1$ to the number below it, and the rows read $1$ to $8$ from the bottom up.
:::

::: algorithm alg:rice-wang (Tile a rectangle)
1. input: a set of tiles, a rectangle of $m$ rows and $n$ columns, and the colours on its bottom and right edges, if they are fixed
2. fill the cells one at a time, row by row from the bottom, from right to left
3. for each cell, try each tile whose south edge agrees with the cell below, or with the border, and whose east edge agrees with the cell to the right, or with the border; fill the next cell, then undo and try the next tile
4. return the tilings found
:::

A tiling of the plane gives a tiling of every square. Conversely, if every square of side $2n + 1$ can be tiled, the plane can be: the tilings of the squares around the origin form an infinite tree with finitely many branches at each node, and König's lemma gives an infinite path. So a set of tiles that does not tile the plane fails on some square, and a search over squares finds it. The sets that do not tile the plane are listable.

::: theorem thm:rice-tiling (Berger; stated)
No algorithm decides, for each finite set of Wang tiles, whether it tiles the plane.
:::

Wang had shown that the problem would be decidable if every set that tiles the plane also tiled it periodically. Berger proved the theorem in 1966 by a reduction from the halting problem, and with it found a set of tiles that tiles the plane, but not periodically.

::: check chk:rice-word
1. In the Thue system with the rules $ab \to \varepsilon$ and $ba \to \varepsilon$, where $\varepsilon$ is the empty word, is $abba \sim aabb$? Which group do the classes form?
2. Which rule of $T_M$ for the busy beaver takes $[1 B 1 1 1]$ to $[1 1 H 1 1]$?
3. Can the counter tiles tile a rectangle of $8$ rows with the bottom edge $0000$ and the carry $0$ on every right edge? How many such tilings are there?
:::
