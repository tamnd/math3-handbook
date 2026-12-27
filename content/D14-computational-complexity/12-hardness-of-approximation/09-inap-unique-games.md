---
title: Unique games
---

For MAX-CUT this chapter has the ratio $0.878\dots$ from an algorithm and the limit $0.941\dots$ from Håstad's theorem. Which of the two can be improved? In 2002 Khot asked a question on label cover that would decide this [@khot2002].

## The conjecture

In a label cover instance the label of $u$ fixes the label of $v$, but not the other way round. In @prop:inap-label-gap several assignments of a clause give the same value to a variable. Now we demand that each label fixes the other one.

::: definition def:inap-unique-games (Unique game, unique games conjecture) {lean="none: a conjecture on reductions that are not in this library"}
A *unique game* with $k$ labels is a label cover instance with $|\Sigma_U| = |\Sigma_V| = k$ in which each function $\pi_e$ is a bijection.

The [[unique-games-conjecture|**unique games conjecture**]] says: for all $\varepsilon > 0$ and $\delta > 0$ with $\varepsilon + \delta < 1$ there is a number $k$ such that it is $\mathrm{NP}$-hard to distinguish unique games $\Gamma$ with $k$ labels and $\mathrm{val}(\Gamma) \geq 1 - \varepsilon$ from those with $\mathrm{val}(\Gamma) \leq \delta$.
:::

The second part of the box is a conjecture, not a theorem. This book does not prove it, and each result that needs it says so.

The second game of @ex:inap-label-cover is a unique game with two labels and the value $\frac34$. A larger family are linear equations with two variables: the edge $(u, v)$ demands $\ell(v) = \ell(u) + c$ modulo $k$ with a number $c$ for each edge.

The number $1 - \varepsilon$ cannot be replaced by $1$, if $\mathrm{P} \neq \mathrm{NP}$. If a unique game has a labelling that satisfies all edges, then we find it in polynomial time: in each connected part one label fixes all others (@exr:inap-unique-perfect). In the conjecture a few edges are wrong, and nobody says which ones.

::: theorem thm:inap-kkmo (Khot, Kindler, Mossel and O'Donnell) {lean="none: a theorem that is stated without proof, and it needs a conjecture"}
If the unique games conjecture is true, then for each $\varepsilon > 0$ it is $\mathrm{NP}$-hard to approximate MAX-CUT within the ratio $\alpha + \varepsilon$. Here $\alpha = 0.878567\dots$ is the constant of @thm:inap-goemans-williamson.
:::

We state this without proof [@khotkindlermosselodonnell2007]. The number $\alpha$ comes from a geometric problem and an algorithm. Under the conjecture it is the border: the algorithm with random bits reaches $\alpha - \varepsilon$ on average for each rational $\varepsilon \in (0, \frac12)$, and $\alpha + \varepsilon$ is $\mathrm{NP}$-hard. The proof writes a label as a word of $2^k$ bits and tests it with two bits. It uses the theorem of Mossel, O'Donnell and Oleszkiewicz that "majority is stablest": take the functions of many bits that have both values equally often and in which each bit has little influence. Among them the majority is least sensitive to noise, up to an error that tends to $0$ with the influences.

## Two labels against two labels

A weaker form of the conjecture is a theorem. In a *2-to-2 game* both alphabets have $2k$ labels. For each edge $e = (u, v)$ the labels of $u$ are divided into $k$ pairs, the labels of $v$ are divided into $k$ pairs, and a bijection between the two lists of pairs is given. A labelling satisfies $e$ if the pair of $\ell(u)$ is sent to the pair of $\ell(v)$.

::: theorem thm:inap-two-to-two (2-to-2 games) {lean="none: a theorem of Khot, Minzer and Safra that is stated without proof"}
For all $\varepsilon > 0$ and $\delta > 0$ with $\varepsilon + \delta < 1$ there is a number $k$ with this property. It is $\mathrm{NP}$-hard to distinguish 2-to-2 games with $2k$ labels and a value of at least $1 - \varepsilon$ from those with a value of at most $\delta$.
:::

Khot, Minzer and Safra completed the proof [@khotminzersafra2023]. We state the theorem without proof. It gives a gap for unique games in which about half of the edges can be satisfied.

::: corollary cor:inap-half-unique (Unique games with half of the edges) {lean="none: rests on a theorem of Khot, Minzer and Safra that is stated without proof"}
By the theorem on 2-to-2 games (@thm:inap-two-to-two) the following holds. For all $\varepsilon > 0$ and $\delta > 0$ with $\varepsilon + \delta < 1$ there is a number $k$ with this property. It is $\mathrm{NP}$-hard to distinguish unique games with $k$ labels and a value of at least $\frac{1 - \varepsilon}{2}$ from those with a value of at most $\frac{\delta}{2}$.
:::

::: proof
Replace each edge $e$ of a 2-to-2 game by two parallel edges with bijections. If $e$ sends the pair $\{a, a'\}$ to the pair $\{b, b'\}$, then the first edge has $a \mapsto b$, $a' \mapsto b'$, and the second one has $a \mapsto b'$, $a' \mapsto b$. A labelling that satisfies $e$ satisfies exactly one of the two new edges. A labelling that violates $e$ violates both. So each labelling satisfies exactly half of the old part, and the value is divided by $2$.
:::

The unique games conjecture demands the value $1 - \varepsilon$ in place of $\frac{1 - \varepsilon}{2}$. The corollary does not give this.

## What is known on the day of writing

This is the state on 27 December 2026, as far as this book has checked it. The theorems above are published and refereed. For the unique games conjecture itself we know no refereed proof. A preprint of 23 September 2026 claims a proof, by a reduction from $\mathrm{3SAT}$ [@openai2026av]. A second preprint of the same day claims a gap of $1$ against $\delta$ for games in which each label on the right comes from exactly two labels on the left [@openai2026aw]. Two more preprints of that day claim $\mathrm{NP}$-hardness without the conjecture: for MAX-CUT within each fixed ratio above $\alpha$ [@openai2026ay], and for vertex cover within each fixed ratio below $2$ [@openai2026az]. A fifth one, of 24 September 2026, is on graphs with $n$ vertices. For each $\delta$ with $0 < \delta < \frac13$ it claims that two groups are $\mathrm{NP}$-hard to distinguish: graphs with a proper $3$-colouring, and graphs without an independent set of $\delta n$ vertices [@openai2026ax]. A preprint of October 2026 by Fei, Minzer and Wang is on games in which each label on the right comes from exactly four labels on the left. For each $\varepsilon > 0$ it claims a gap of $1$ against $\varepsilon$ [@feiminzerwang2026]. We found no refereed version of these six. In this book the conjecture stays a conjecture, and no proof rests on these claims.

::: check chk:inap-unique-games
1. Which of these label cover instances are unique games: the first game of @ex:inap-label-cover, its second game, the instances of @prop:inap-label-gap?
2. Why does @thm:inap-kkmo not say that MAX-CUT cannot be approximated within $0.9$ if $\mathrm{P} \neq \mathrm{NP}$?
3. Show that each unique game with $k$ labels has a value of at least $\frac1k$.
:::
