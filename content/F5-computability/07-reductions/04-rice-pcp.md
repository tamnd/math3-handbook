---
title: The Post correspondence problem
---

The problems so far were about programs. Post found in 1946 an undecidable problem that mentions no machine at all, a puzzle with dominoes. It became the usual starting point for proofs that problems about words and grammars are undecidable.

::: definition def:rice-pcp (Post correspondence problem)
Let $\Sigma$ be a finite alphabet.

1. An *instance* is a finite list of dominoes $\frac{t_1}{b_1}, \dots, \frac{t_k}{b_k}$, each a pair of words over $\Sigma$, a top word $t_i$ and a bottom word $b_i$.
2. A *match* is a nonempty sequence $i_1, \dots, i_n$ of numbers in $\{ 1, \dots, k \}$, with repetitions allowed, such that $t_{i_1} t_{i_2} \cdots t_{i_n} = b_{i_1} b_{i_2} \cdots b_{i_n}$.
3. The **Post correspondence problem** asks, for an instance, whether it has a match. The *modified problem* asks whether it has a match with $i_1 = 1$.
:::

::: lean def:rice-pcp
:::

@fig:rice-pcp shows an instance with four dominoes and its match $1, 2, 3, 1, 4$. Without the fourth domino there is no match. Let a match use domino $i$ $n_i$ times. Counting the letters $b$ on top and below gives $n_2 = n_1$, counting $c$ gives $n_3 = n_2$, and counting $a$ gives $n_1 + n_3 = n_1 + n_2 + n_3$. So $n_2 = 0$, then $n_1 = n_3 = 0$, and the match is empty, which a match is not.

::: figure fig:rice-pcp {fig=f5-rice-pcp width=1.0}
Top, an instance with four dominoes. Bottom, its match $1, 2, 3, 1, 4$: the top words and the bottom words both spell $abcaaabc$. The dotted lines join the letters at the same place in the two words.
:::

A search for a match keeps one state: the part of the longer word that the shorter one has not yet reached. A domino can be added when its words agree with that part.

::: algorithm alg:rice-pcp-search (Search for a match)
1. input: dominoes $\frac{t_1}{b_1}, \dots, \frac{t_k}{b_k}$ and bounds $N$ on the number of dominoes and $L$ on the length of a state
2. a state is a word $r$ and a side, top or bottom, that is ahead by $r$; start from the empty state
3. for $n = 1, \dots, N$: for each state of the last round and each domino $i$, add $t_i$ and $b_i$, compare the two words, and drop the result if they differ where both have letters
4. if the result is the empty state, return the match that leads to it; otherwise keep it if its length is at most $L$ and it is new
5. return "no match found within the bounds"
:::

The Go function `Search` carries out @alg:rice-pcp-search. Without the bounds, it returns a match exactly when there is one, and it may run for ever otherwise. So the set of instances with a match is listable, in the sense of Chapter 8, and the theorem below shows that no bound computed from the instance can replace the search. In one special case the problem is easy.

::: proposition prop:rice-pcp-unary (One letter)
Let every domino have words over $\{ a \}$, $\frac{a^{p_i}}{a^{q_i}}$. The instance has a match exactly when $p_i = q_i$ for some $i$, or $p_i > q_i$ and $p_j < q_j$ for some $i$ and $j$. So the problem over one letter is decidable.
:::

::: proof
A domino with $p_i = q_i$ is a match by itself. If $p_i > q_i$ and $p_j < q_j$, take domino $i$ $q_j - p_j$ times and domino $j$ $p_i - q_i$ times, in any order. The top is longer than the bottom by $(q_j - p_j)(p_i - q_i) + (p_i - q_i)(p_j - q_j) = 0$ letters, and two words over one letter of the same length are equal. If neither holds, then $p_i > q_i$ for all $i$ or $p_i < q_i$ for all $i$, so the top of every sequence is longer than its bottom, or shorter.
:::

::: lean prop:rice-pcp-unary
:::

## The instance of a machine

Let $M$ be a Turing machine, with a state $h$ that has no rows, and let $w$ be an input. The states of $M$, its tape symbols and the letter $\#$ must be distinct letters. A configuration $u\,q\,v$ is a word, and the run of $M$ on $w$ is the word $\# C_0 \# C_1 \# C_2 \# \cdots$ of its configurations. The instance $D_{M, w}$ makes the two words of a match spell this run, with the top one configuration behind the bottom. Its dominoes are:

1. the first domino $\frac{\#}{\# q_0 w \#}$, with $w = \sqcup$ if $w$ is empty;
2. $\frac{a}{a}$ for every tape symbol $a$, and $\frac{\#}{\#}$ and $\frac{\#}{\sqcup \#}$, which copy a configuration and may add a blank at its right end;
3. for every row $q, a \mapsto b, \mathrm{R}, p$, the domino $\frac{q a}{b p}$;
4. for every row $q, a \mapsto b, \mathrm{L}, p$, the dominoes $\frac{c q a}{p c b}$ for every tape symbol $c$, and $\frac{\# q a}{\# p \sqcup b}$;
5. $\frac{a h}{h}$ and $\frac{h a}{h}$ for every tape symbol $a$, and the last domino $\frac{h \# \#}{\#}$.

The dominoes of rows 3 and 4 carry out a step at the head, and those of row 2 copy the rest. When the bottom reaches $h$, the dominoes of row 5 let the top catch up: they eat the tape one letter at a time, and the last domino closes the match. The Go function `FromTM` builds the instance; its part for rows 3 to 5 follows.

```go file=examples/F5/reduce/pcp.go region=fromtm
for _, k := range keys {
    q, a, act := letter(k.State), k.Sym, m.Delta[k]
    p, b := letter(act.Next), act.Write
    if act.Move == tm.R {
        inst = append(inst, Domino{s(q, a), s(b, p)})
        continue
    }
    for _, c := range g {
        inst = append(inst, Domino{s(c, q, a), s(p, c, b)})
    }
    inst = append(inst, Domino{s('#', q, a), s('#', p, tm.Blank, b)})
}
for _, a := range g {
    inst = append(inst, Domino{s(a, h), s(h)}, Domino{s(h, a), s(h)})
}
inst = append(inst, Domino{s(h, '#', '#'), "#"})
```

::: lemma lem:rice-pcp-run (Matches spell runs) {lean="none: the proof needs the coding of machine runs by dominoes, and it is long"}
$D_{M, w}$ has a match that starts with its first domino exactly when the run of $M$ on $w$ enters $h$.
:::

::: proof
Let the run enter $h$ after $t$ steps, through the configurations $C_0, \dots, C_t$. Start with the first domino. For each $k < t$, add dominoes whose tops copy $C_k$ and the $\#$ after it. These are $\frac{a}{a}$ for each letter away from the head and the domino of the row used at the head. At the end comes $\frac{\#}{\#}$, or $\frac{\#}{\sqcup \#}$ when the head moves past the end of the word. A domino $\frac{\# q a}{\# p \sqcup b}$ also takes the $\#$ before $C_k$, in place of the copy $\frac{\#}{\#}$ of the round before. The bottoms spell $C_{k + 1} \#$. Now the bottom is $C_t \#$ ahead of the top. Copy $C_t \#$ again, with one domino of row 5 in place of a copy. This takes one letter beside $h$ away, and the bottom is ahead by the shortened $C_t \#$. Repeat until the bottom is ahead by $h \#$, and add $\frac{h \# \#}{\#}$.

Conversely, take a match that starts with the first domino, and let $x$ be the word that its top and its bottom both spell. Every domino of rows 1 to 4 has a bottom at least as long as its top, and the first domino's bottom is longer. So the match uses a domino of row 5, which has $h$ on top, and $x$ contains $h$. Cut $x$ at the letters $\#$ into blocks; the top runs one block behind the bottom. Let a block have no $h$ and one state $q$. No domino copies $q$. So the dominoes whose tops spell the block are copies, one domino of row 3 or 4 at $q$, fixed by the letters beside $q$, and at the end $\frac{\#}{\#}$, $\frac{\#}{\sqcup \#}$ or the first domino. Their bottoms spell the configuration after the block, perhaps with a blank added at the right end, and then the block $q_0 w$ if the first domino was used. By induction, every block of $x$ up to the first one with $h$ is a configuration of the run of $M$ on $w$. So the run enters $h$.
:::

@fig:rice-pcp-from-tm draws the instance for the busy beaver $\mathrm{BB}_2$, with the rows $A, \sqcup \mapsto 1, \mathrm{R}, B$, $A, 1 \mapsto 1, \mathrm{L}, B$, $B, \sqcup \mapsto 1, \mathrm{L}, A$ and $B, 1 \mapsto 1, \mathrm{R}, H$. It has $18$ dominoes. `Search` finds its shortest match, with $35$ dominoes and a word of $50$ letters.

::: figure fig:rice-pcp-from-tm {fig=f5-rice-pcp-from-tm width=1.0}
The instance $D_{M, w}$ for the busy beaver with two states, $A$ and $B$, and the halting state $H$, on the blank tape. Top, its $18$ dominoes. Bottom, the word of its match, cut into blocks at the letters $\#$: the configurations of the run, $A \sqcup$, $1 B \sqcup$, $A 1 1$ and so on, then the tape $11H11$ eaten one letter at a time.
:::

## Undecidability

To leave the modified problem, add a letter $\star$ between the letters. For a word $x = x_1 \cdots x_n$ write ${\star}x = \star x_1 \star x_2 \cdots \star x_n$ and $x{\star} = x_1 \star x_2 \star \cdots x_n \star$.

::: algorithm alg:rice-tm-to-pcp (From the modified problem to the problem)
1. input: an instance $\frac{t_1}{b_1}, \dots, \frac{t_k}{b_k}$ of the modified problem with nonempty words, over an alphabet without $\star$ and $\$$
2. output the dominoes $\frac{{\star}t_1}{\star b_1{\star}}$, then $\frac{{\star}t_i}{b_i{\star}}$ for $i = 1, \dots, k$, then $\frac{\star \$}{\$}$
:::

Since no word is empty, the first new domino is the only one whose two words start with the same letter, so every match starts with it. The last is the only one whose two words end with the same letter. A match of the old instance from domino $1$ gives a match of the new one, which starts with the first new domino and ends with the last. Conversely, cut a match of the new instance after its first $\$$ and delete the letters $\star$ and $\$$. What is left is a match of the old instance that starts with domino $1$. The Go function `ToPCP` builds the new instance. The words of $D_{M, w}$ are nonempty. For $\mathrm{BB}_2$ the new instance has $20$ dominoes, and `Search` finds a match of $36$ dominoes and $102$ letters after $14\,133$ states.

::: theorem thm:rice-pcp (Post) {lean="none: the proof needs the coding of machine runs by dominoes, which this library has not stated yet"}
$K \le_m \mathrm{PCP}$, where $\mathrm{PCP}$ is the set of codes of instances that have a match. So the Post correspondence problem is not decidable, and neither is the modified problem.
:::

::: proof
The function $\psi(e) \simeq \Phi(e, e)$ is partial computable, with domain $K$. By @thm:turm-simulates-regm, some Turing machine $M_K$ computes it, so $M_K$ halts on $1^e$ exactly when $e \in K$. Change $M_K$ so that it halts only in a state $h$ with no rows, a simpler form of the change in the proof of @thm:halt-busy-beaver: each missing row $q, a$ becomes $q, a \mapsto a, \mathrm{R}, h$. The map $e \mapsto D_{M_K, 1^e}$ is computable, since it writes down a fixed list of dominoes and the word $1^e$. By @lem:rice-pcp-run, it reduces $K$ to the modified problem. Composed with @alg:rice-tm-to-pcp it reduces $K$ to $\mathrm{PCP}$.
:::

::: check chk:rice-pcp
1. Find a match of $\frac{ab}{a}, \frac{b}{bb}$, or show there is none. Do the same for $\frac{a}{ab}, \frac{bb}{b}$.
2. Which dominoes of the busy beaver instance does the match use for the step $A 1 1 \to B \sqcup 1 1$?
3. Why does the domino $\frac{\#}{\sqcup \#}$ not change the run that a match spells?
:::
