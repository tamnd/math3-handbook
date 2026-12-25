---
title: Solutions
---

## Check yourself

::: answer chk:npcr-opening
1. All sets in $\mathrm{P}$ except the empty set and $\{0, 1\}^*$. A set $A \in \mathrm{P}$ reduces to such a set $B$: map $x$ to a fixed word in $B$ if $x \in A$, and to a fixed word outside $B$ if not.
2. Then factoring is NP-complete. Since it is in $\mathrm{NP} \cap \mathrm{coNP}$, this gives $\mathrm{NP} = \mathrm{coNP}$ (@prop:npcr-factoring).
3. Only $a = 11$. The second clause gives $x_7 = 1$, and then the first clause gives $x_2 = 1$.
:::

::: answer chk:npcr-short
1. The steps $1, \dots, n$, in which a letter of $y$ is guessed, and the step $n + 1$, in which $d$ is guessed. For $n = 3$ there are $2^4 = 16$ paths.
2. We have $p(s) = 0$ for $s \leq n + 1$ and for $s = 2n + 2$. For $n + 2 \leq s \leq 2n + 1$ we have $p(s) = 2n + 2 - s$.
3. The condition that a cell without a head keeps its symbol. Our formula has no variables for the cells. The symbol in a snapshot is compared directly with the snapshot in which it was written.
:::

::: answer chk:npcr-tally
1. $\operatorname{bin}(13) = 1101$, so $x = 101$. The empty word has the number $1$.
2. The machine for $U$ runs $M$. If $M$ guesses, then we only get $U \in \mathrm{NP}$, which we know already.
3. Each subset of a sparse set is sparse, with the same polynomial. The complement of a sparse set is never sparse, since it has at least $2^n - p(n)$ words of length $n$.
:::

::: answer chk:npcr-ladner
1. We need $n^{H(n)} = 25$. The length $n = 5$ with $H(5) = 2$ fits. The length $n = 25$ would need $H(25) = 1$. So these are the satisfiable formulas whose code has $5$ letters.
2. From $m^{H(m)} \leq n^k + k$ with $H(m) = 1$ we only get $m \leq n^k + k$. So $\psi$ can be longer than $\varphi$. We need $H(m) > k$ to get a shorter formula.
3. The first stage never ends, so $H(n) = 1$ for all $n$. (Then $\mathrm{SAT} \in \mathrm{P}$.)
:::

::: answer chk:npcr-isomorphism
1. The last clause that is written twice in a row is $(x_5)$. Behind it are $(\neg x_6)$ and $(x_7)$, so the word is $01$.
2. The word $1$ is $g$ of the empty word, and the empty word is not a value of $f$. The chain stops on the right, so $h(1)$ is the empty word. The chain of $01$ is $01, 0$, and then the empty word on the left. It stops on the left, so $h(01) = f(01) = 010$. The word $0$ is not a value of $g$, so $h(0) = f(0) = 00$.
3. For the time, and for the end of the chains. If $f$ and $g$ are only injective, a chain can be infinite, or it can have exponentially many words.
:::

::: answer chk:npcr-sparse
1. Yes, by @lem:npcr-pruning. In each round at most one word with the label $t_0$ stays in the list.
2. The left end of $u^*$ can be to the left of $a^*$. Then its label is not in $S$, and it can be equal to the label of a word further to the left. So Step 2 can remove $u^*$, and Step 3 can do so too.
3. Now $B = 2^{\sqrt{q(N)}}$. If the reduction makes words only longer by a constant factor, then $\mathrm{SAT}$ can be decided in time $2^{O(\sqrt N)}$. If $q(N)$ grows like $N^2$ or faster, the proof gives nothing better than a test of all assignments.
:::

::: answer chk:npcr-universal-search
1. $2^{j - 8} \geq 40$ gives $j = 14$, where $A_4$ gets $64$ steps. $A_3$ would come later, in stage $16$.
2. The sum becomes $2^j \sum_{i \leq j/2} 2^i$, about $2^{3j/2}$. So the cost up to the success would grow like $t^{3/2}$ and not like $t \log t$.
3. Run $W$ on $\varphi$ for $r(|\varphi|)$ steps. If it has halted, answer yes. Otherwise $\varphi$ is not satisfiable, and we answer no.
:::

::: answer chk:npcr-tfnp
1. $3^3 = 27 \equiv 1 \pmod{13}$, so $3^{12/2} \equiv 1$, and $g = 3$ fails for $q = 2$. For $g = 2$ we have $2^6 \equiv 12$, $2^4 \equiv 3$ and $2^{12} \equiv 1$. With the certificate of $3$ this proves that $13$ is prime.
2. The machine $M$ is right for each solver, and a solver is a function. If the same question gets two different answers, no solver gives this list, and $M$ may say anything.
3. No. For a vertex $y$ we can test in polynomial time that it has odd degree, but we know no fast test that $y$ lies on the path that starts at the known vertex. So we do not know if this relation can be decided in polynomial time.
:::

::: answer chk:npcr-link-isomorphism
1. Each path has $2$ automorphisms. So there are $2 \cdot 2 = 4$ that keep the parts and $4$ that exchange them, together $8$.
2. Each element of the group is a product of generators. A product of permutations that keep the parts also keeps them. So if some element exchanges the parts, some generator does.
:::

## Exercises

::: solution exr:npcr-tally-sparse
The words of length at most $n$ in a tally set are among $1^0, 1^1, \dots, 1^n$. So there are at most $n + 1$, and the set of all $1^m$ has exactly $n + 1$. So $p(n) = n + 1$ is the smallest bound. The set $\{ 0^m : m \geq 0 \}$ is sparse, has one word of each length, and is not a tally set.
:::

::: solution exr:npcr-three-sat-padding
$$ \mathrm{pad}(\varphi, 10) = (x_1 \vee \neg x_2 \vee x_3) \wedge (x_4 \vee x_5 \vee x_6) \wedge (x_4 \vee x_5 \vee x_6) \wedge (x_7 \vee x_8 \vee x_9) \wedge (\neg x_{10} \vee \neg x_{11} \vee \neg x_{12}) . $$

1. The new clauses share no variable with $\varphi$ and with each other, except for the two equal ones. Each can be satisfied. So the new formula is satisfiable exactly if $\varphi$ is.
2. The code contains the code of $\varphi$ and at least one more letter for each letter of $y$ and for the marker.
3. The marker is the last clause that is written twice in a row, because the clauses behind it have different variables. The signs behind it give $y$.

If $x$ is not a code, then $\varphi$ is replaced by the eight clauses on three variables, repeated $|x| + 1$ times. No assignment satisfies all eight, so the answer is no, as it should be for $x$. The formula is longer than $x$. Two consecutive clauses in it are always different, but this is not even needed, since the marker comes later.
:::

::: solution exr:npcr-primes
*Not a prime.* The certificate for $M \geq 2$ is a divisor $d$ with $1 < d < M$. The numbers $0$ and $1$ need none. So $\mathrm{PRIMES} \in \mathrm{coNP}$.

*Prime.* The certificate is the tree of Pratt certificates of @sec:npcr-tfnp. By @prop:npcr-pratt it exists only for primes, and by @lem:npcr-generator each prime has one. It has $O(\log^2 p)$ digits and is checked in time polynomial in $\log p$. So $\mathrm{PRIMES} \in \mathrm{NP}$.

*The prime $29$.* We have $28 = 2^2 \cdot 7$ and take $g = 2$. Then $2^{14} \equiv 28$, $2^4 \equiv 16$ and $2^{28} \equiv 1 \pmod{29}$. For $7$ we have $6 = 2 \cdot 3$ and take $g = 3$: $3^3 \equiv 6$, $3^2 \equiv 2$, $3^6 \equiv 1 \pmod 7$. For $3$ take $g = 2$: $2^1 \equiv 2$ and $2^2 \equiv 1 \pmod 3$.
:::

::: solution exr:npcr-factor
Let $N \geq 2$. The least $d$ with $\langle N, d \rangle \in \mathrm{FACTOR}$ is the least divisor $p > 1$ of $N$, which is a prime. Ask the question for $d = 2, 4, 8, \dots$ until the answer is yes, for $d = 2^i$. Here $i = \lceil \log p \rceil$. Then halve the interval from $2^{i-1}$ to $2^i$ again and again, with $i - 1$ more questions, to find $p$. These are $2 \lceil \log p \rceil - 1 < 2 \log p + 1$ questions. Then go on with $N / p$. The logarithms of the prime factors have the sum $\log N$, and there are at most $\log N$ factors. So fewer than $3 \log N$ questions are sufficient. Each takes time polynomial in $\log N$.

A number with $600$ digits is less than $10^{600} < 2^{1994}$. So fewer than $5982$ questions are sufficient.
:::

::: solution exr:npcr-count-sets
A tally set is given by a set of natural numbers. So there are $2^{\aleph_0}$ tally sets, uncountably many. Each tally set is sparse, and there are only $2^{\aleph_0}$ sets of words at all. So there are $2^{\aleph_0}$ sparse sets too.

Up to length $n$ there are $2^{n+1}$ possible parts of tally sets, since each of the $n + 1$ words can be in the set or not. There are $2^{n+1} - 1$ words of length at most $n$. A part with at most $p(n)$ words is given by a list of $p(n)$ entries, where an entry is a word or a mark for "none". So there are at most $(2^{n+1})^{p(n)} = 2^{(n+1) p(n)}$ parts of sparse sets. All sets of words of length at most $n$ are $2^{2^{n+1} - 1}$. For large $n$ this is far more, because $(n + 1) p(n)$ is polynomial.
:::

::: solution exr:npcr-exp-nexp
Let $A \in \mathrm{NEXP}$ be decided in time $c \, 2^{n^k}$ by a nondeterministic machine, with $k \geq 1$. Let $A' = \{ x \, 0 \, 1^{|x|^k} : x \in A \}$. A padded word has the length $m = n + 1 + n^k$. A nondeterministic machine checks the form and runs the machine for $A$ on $x$, which takes at most $c \, 2^{n^k} \leq c \, 2^m$ steps. So $A' \in \mathrm{NE} = \mathrm{E}$. To decide $A$, write $x \, 0 \, 1^{n^k}$ and run the machine for $A'$, in time $2^{O(n + 1 + n^k)}$. So $A \in \mathrm{EXP}$.

In the other direction, let $\mathrm{EXP} = \mathrm{NEXP}$ and $A \in \mathrm{NE}$. Then $A \in \mathrm{EXP}$, for example in time $2^{n^5}$. To get to $2^{O(n)}$, one would have to make the words shorter, and padding makes them only longer.
:::

::: solution exr:npcr-tally-converse
Let $U_A \in \mathrm{NP}$. On $x$ write $1^{m(x)}$ in $2^{O(|x|)}$ steps, and run the nondeterministic machine for $U_A$. It takes time polynomial in $m(x) < 2^{|x| + 1}$, which is $2^{O(|x|)}$. So $A \in \mathrm{NE}$.

Let $A \in \mathrm{E}$. On a word that contains a $0$, or on the empty word, answer no. On $1^m$ with $m \geq 1$ count to find $\operatorname{bin}(m) = 1x$, and decide if $x \in A$. This takes $2^{O(|x|)}$ steps, and since $2^{|x|} \leq m$, it is polynomial in $m$. So $U_A \in \mathrm{P}$.
:::

::: solution exr:npcr-graph-padding
In both parts we code $y$ as the word $y'$ with each letter of $y$ doubled, followed by $01$. We put the last letter of $y'$ first, so that a decoder that starts at the last vertex reads $y'$ from its beginning. It reads pairs of letters as long as both are equal, and the pair $01$ says where to stop. If the vertices run out, it stops too.

(a) Let $x$ be the code of $(G, k)$. Add three vertices that are joined to each other and to all vertices of $G$. Then for each letter of $y'$ add a pair of vertices, with an edge between them for $1$ and no edge for $0$. The new number is $k + 3$. If $G$ has a clique with $k$ vertices, then together with the three vertices it gives one with $k + 3$. Conversely let $K$ be a clique with $k + 3 \geq 3$ vertices. A vertex of a pair has at most one neighbor, so $K$ contains none. If we remove the three new vertices, at least $k$ vertices of $G$ are left. The decoder looks at the last two vertices, the two before them, and so on. A word that is not a code is replaced by the graph with $|x| + 2$ vertices and no edge, with $k = 2$. The matrix of the new graph has more entries than $|x| + |y|$, since $4|y| + 7$ vertices are added.

(b) Use a triple $a, b, c$ of vertices for each letter of $y'$, with the edges $ab$ and $bc$, and with the edge $ac$ only for the letter $1$. Join $v$ to the vertex $a$ of the first triple, and the vertex $c$ of each triple to the vertex $a$ of the next one. If $G$ has a Hamiltonian path, continue from its last vertex to $u$, to $v$, and along the chain. Conversely let the new graph have a Hamiltonian path. Without the edge $uv$ the graph falls into two parts, one with $G$ and $u$, and one with $v$ and the chain. So the path uses the edge $uv$ exactly once. The part before it, or behind it, is a path through all vertices of $G$ and $u$ that has $u$ at its end. Remove $u$ to get a Hamiltonian path of $G$. A word that is not a code is replaced by a graph with $|x| + 2$ vertices without edges. Since the problem is NP-complete (@exr:ckl-ham-path), it is isomorphic to $\mathrm{SAT}$ in polynomial time.
:::

::: solution exr:npcr-finite
Let $F$ be finite and NP-hard. Then $\mathrm{SAT} \le_p F$. A machine with a table for $F$ decides $F$ in polynomial time, so $\mathrm{SAT} \in \mathrm{P}$ and $\mathrm{P} = \mathrm{NP}$, a contradiction. A set with a finite complement is also in $\mathrm{P}$, with a table for the complement. So it is not NP-hard either.
:::

::: solution exr:npcr-tfnp-hard
If $\mathrm{NP} = \mathrm{coNP}$, then the complement of $\mathrm{SAT}$ is in $\mathrm{NP}$. So it has a verifier $V$ with certificates of polynomial length. Let $R$ contain the pairs $(x, 1a)$ for which $x$ is the code of a formula and $a$ satisfies it, and the pairs $(x, 0z)$ for which $V$ accepts $z$ as a certificate for $x \notin \mathrm{SAT}$. This relation can be decided in polynomial time. For each $x$ one of the two kinds of $y$ exists, because $x$ is in $\mathrm{SAT}$ or not. So $R$ is in $\mathrm{TFNP}$.

A machine decides $\mathrm{SAT}$ with one question: it asks for $s(x)$ and says yes exactly if the first letter is $1$. So $R$ is NP-hard.
:::

::: solution exr:npcr-sparse-conp
The complement of $\mathrm{Left}$ is in $\mathrm{coNP}$, so it reduces to $S$ by some $f$. As before, let $B$ be the bound for the number of labels in $S$ of the possible lengths, and let $u$ have the label of its right end. Let $\varphi$ be satisfiable. Then $a < a^*$ exactly if the label of $a$ is in $S$.

In each round, split all words. Then among words with equal labels keep the leftmost, and if more than $B + 1$ words are left, keep only the $B + 1$ leftmost. We show that $u^*$ stays. Its right end is at least $a^*$, so its label is not in $S$. A word $u' < u^*$ has a right end less than $a^*$, so its label is in $S$. So $u'$ and $u^*$ have different labels, and $u^*$ is not removed as equal. After this the words $u' < u^*$ in the list have different labels in $S$, so there are at most $B$ of them. So $u^*$ is one of the $B + 1$ leftmost words.

The lists have at most $2(B + 1)$ words after a split, and at the end at most $B + 1$ assignments are tested. If $\varphi$ is not satisfiable, no test succeeds. So $\mathrm{SAT} \in \mathrm{P}$.
:::

::: solution exr:npcr-slow-growth
(a) We have $n^{h(n)} = 2^{h(n) \log n} \geq 2^n$. Given a word $w$, find $\varphi$ with $n = |\varphi|$ and the number $e$ of ones, compute $h(n)$, and check that $e = n^{h(n)}$, where the multiplication stops when the result exceeds $e$. If this is true, then $|w| > 2^n$, and there are at most $2^n$ assignments. So we can test all of them in time polynomial in $|w|$. For $n = 1$ use a table.

(b) Case 1 uses it. If $S \in \mathrm{P}$, then $H$ is constant from some point on, and so the map from $\varphi$ to the padded word takes polynomial time. With $h(n) = \lceil \log \log n \rceil$ the padded word has about $n^{\log \log n}$ letters. If $S_h \in \mathrm{P}$, we only get that $\mathrm{SAT}$ can be decided in time $n^{O(\log \log n)}$. This does not contradict $\mathrm{P} \neq \mathrm{NP}$, so we cannot show $S_h \notin \mathrm{P}$. Case 2 works for $h$ too, since $h$ goes to infinity.

(c) First, there are $2^{n+1} - 1$ words with at most $n$ letters, and for many of them one must decide if a formula of length almost $n$ is satisfiable. So we see no way to compute this $H$ in time polynomial in $n$, and we do not know that $S \in \mathrm{NP}$. Second, the machines $P_1, P_2, \dots$ have different polynomial time bounds, and no polynomial bounds all of them. So even one run of each $P_i$ with $i \leq H(n)$ on a word of length $n$ may take too long. The process $\Pi$ avoids both problems, because it is stopped after $n$ steps, wherever it is.
:::

::: solution exr:npcr-incomparable
Let $f_1, f_2, \dots$ be a list of all functions that can be computed in polynomial time, given by machines with clocks as in @prop:tihi-clocked-list, but with an output. We construct a process $R$ with stages $k = 1, 2, \dots$, and let $\sigma(n)$ be its stage after $n$ steps. Let
$$ A = \{ x \in \mathrm{SAT} : \sigma(|x|) \text{ odd} \}, \qquad B = \{ x \in \mathrm{SAT} : \sigma(|x|) \text{ even} \} . $$

*The process.* Let stage $k = 2i - 1$ begin after $r$ steps. $R$ goes through the words $x$ with $|x| \geq r$ in order. For each it computes $f_i(x)$ and tests if exactly one of $x \in A$ and $f_i(x) \in B$ is true. If so, the stage ends. In stage $k = 2i$ it does the same with $A$ and $B$ exchanged. To decide such a question for a word $w$, the process needs $\sigma(|w|)$. It has written $w$ before, which takes $|w|$ steps, so $\sigma(|w|)$ is given by its own past. So $\sigma$ is well defined, and $\sigma(n)$ is computed from $1^n$ in polynomial time, as in @lem:npcr-ladner-h. So $A, B \in \mathrm{NP}$.

*Each stage ends.* Suppose that stage $k = 2i - 1$ begins after $r$ steps and never ends. Then $\sigma(n) = k$ for all $n \geq r$. So $B$ contains only words with fewer than $r$ letters, and it is finite. For $|x| \geq r$ we have $x \in A$ exactly if $x \in \mathrm{SAT}$. Since no difference is found, $x \in \mathrm{SAT}$ exactly if $f_i(x) \in B$, for all $x$ with $|x| \geq r$. This gives a decision of $\mathrm{SAT}$ in polynomial time, a contradiction. For even $k$ exchange $A$ and $B$.

So for each $i$ the function $f_i$ is not a reduction from $A$ to $B$, and not one from $B$ to $A$.

*Intermediate.* The set $B$ is not empty, since the empty set reduces to $A$, which is not the set of all words. And $B$ is not the set of all words. So if $A \in \mathrm{P}$, then $A \le_p B$, a contradiction. If $A$ is NP-complete, then $B \le_p A$, a contradiction. The same holds with $A$ and $B$ exchanged.
:::

::: solution exr:npcr-density
Let $f_1, f_2, \dots$ be as in the solution of @exr:npcr-incomparable. We again have a process $R$, and $\sigma(n)$ is its stage after $n$ steps. Let
$$ C = \{ 0x : x \in A \} \cup \{ 1x : x \in B, \ \sigma(|x|) \text{ even} \} . $$
Let stage $k$ begin after $r$ steps.

- If $k = 2i$, then $R$ looks for a word $x$ with $|x| \geq r$ such that exactly one of $x \in B$ and $f_i(1x) \in A$ is true.
- If $k = 2i - 1$, then $R$ looks for a word $x$ such that exactly one of $x \in B$ and $f_i(x) \in C$ is true.

To decide $A$ and $B$, the process uses fixed machines for these sets, and all their steps count. As before, $\sigma$ is well defined and is computed from $1^n$ in polynomial time.

*Each stage ends.* Suppose that stage $k = 2i$ never ends. Then $x \in B$ exactly if $f_i(1x) \in A$, for all $x$ with $|x| \geq r$. For the finitely many other $x$ use a fixed word in $A$ or a fixed word outside. This is a reduction from $B$ to $A$, a contradiction. Suppose that stage $k = 2i - 1$ never ends. Then $f_i$ reduces $B$ to $C$. But $\sigma(n)$ is odd for all $n \geq r$, so $C$ and $\{ 0x : x \in A \}$ differ on finitely many words only. So $C \le_p A$, and $B \le_p A$, a contradiction.

*The result.* In stage $k = 2i$ the process finds an $x$. When it finds it, it has made more than $|x|$ steps and is still in stage $k$, so $\sigma(|x|) = k$ is even. So $1x \in C$ exactly if $x \in B$, and $f_i$ does not reduce $C$ to $A$. The stages $2i - 1$ give that no $f_i$ reduces $B$ to $C$.

*The reductions.* $A \le_p C$ by $x \mapsto 0x$. For $C \le_p B$, map $0x$ to $f(x)$, where $f$ reduces $A$ to $B$. Map $1x$ to $x$ if $\sigma(|x|)$ is even. All other words go to a fixed word outside $B$. Such a word exists: the set of all words reduces to $A$, since $A$ is not empty, but $B$ does not.
:::

::: solution exr:npcr-clause-count
A condition on $m$ variables gives $3 \cdot 2^m - 3$ clauses. There are $2n + 2$ snapshots of $9$ bits.

| Condition | Variables | Clauses for each | How many |
| --- | --- | --- | --- |
| start | $4$ | $45$ | $1$ |
| state | $9 + 4 = 13$ | $24\,573$ | $2n + 1$ |
| work symbol, new cell | $2$ | $9$ | $n + 2$ |
| work symbol, old cell | $9 + 2 = 11$ | $6141$ | $n$ |
| input symbol, a letter | $1 + 2 = 3$ | $21$ | $2n$ |
| input symbol, a blank | $2$ | $9$ | $2$ |
| choice | $9$ | $1533$ | $2n + 2$ |
| end | $9$ | $1533$ | $1$ |
| letters of $x$ | | $1$ | $n$ |

The heads are on a new cell in the steps $1, \dots, n + 1$ and $2n + 2$. The constant terms are $45 + 24\,573 + 18 + 18 + 3066 + 1533 = 29\,253$. The factor of $n$ is $49\,146 + 9 + 6141 + 42 + 3066 + 1 = 58\,405$. For $n = 3$ there are $175\,215 + 29\,253 = 204\,468$ clauses. The test of the program checks the formula for $n \leq 4$.
:::

::: solution exr:npcr-uniform-diagonal
(a) If one of the classes is empty, its stages below are left out. Let $C_1, C_2, \dots$ and $C'_1, C'_2, \dots$ be the lists for $\mathcal{C}_1$ and $\mathcal{C}_2$. We use a process $R$ and its stage $\sigma(n)$ after $n$ steps, and
$$ A = \{ x \in A_1 : \sigma(|x|) \text{ odd} \} \cup \{ x \in A_2 : \sigma(|x|) \text{ even} \} . $$
Let stage $k$ begin after $r$ steps. If $k = 2i - 1$, then $R$ looks for a word $x$ with $|x| \geq r$ on which $A_1$ and $C_i$ differ. If $k = 2i$, it looks for one on which $A_2$ and $C'_i$ differ. $R$ uses algorithms for $A_1$, $A_2$ and the two lists. Such an $x$ exists: otherwise $A_1$ differs from $C_i$ on finitely many words only, so $A_1 \in \mathcal{C}_1$, a contradiction, and the same holds for $A_2$. When $x$ is found, $R$ has made more than $|x|$ steps in all, so $\sigma(|x|) = k$. So $A$ agrees with $A_1$ on $x$ if $k$ is odd, and $A \neq C_i$. In the same way $A \neq C'_i$ for all $i$.

Let $A_1 \in \mathrm{P}$, and let $b_1 \in A_2$ and $b_0 \notin A_2$. Map $x$ to $x$ if $\sigma(|x|)$ is even. If $\sigma(|x|)$ is odd, map $x$ to $b_1$ if $x \in A_1$ and to $b_0$ if not. This takes polynomial time, since $\sigma(n)$ is computed from $1^n$ in polynomial time. So $A \le_p A_2$.

(b) For $\mathrm{P}$ take the sets that the machines $P_1, P_2, \dots$ of @prop:tihi-clocked-list decide. For the NP-complete sets, let $L_1, L_2, \dots$ be the sets of nondeterministic machines with polynomial clocks, which are all sets in $\mathrm{NP}$, and let $f_1, f_2, \dots$ be the functions that are computed in polynomial time. For each pair $(i, k)$ define a set $C_{i,k}$ as follows. On $x$, test for all words $z$ with $|z| < |x|$ if $z \in \mathrm{SAT}$ holds exactly if $f_k(z) \in L_i$. If all tests succeed, then $x \in C_{i,k}$ exactly if $x \in L_i$. If a test fails, then $x \in C_{i,k}$ exactly if $x \in \mathrm{SAT}$.

If $f_k$ reduces $\mathrm{SAT}$ to $L_i$, then $C_{i,k} = L_i$ is NP-complete, and each NP-complete set occurs in this way. If not, then some test fails for all long $x$, and $C_{i,k}$ differs from $\mathrm{SAT}$ on finitely many words only. Such a set is NP-complete too: it is in $\mathrm{NP}$, and we get a reduction from $\mathrm{SAT}$ if we change the identity on these finitely many words.

(c) Let $\mathrm{P} \neq \mathrm{NP}$. Let $A_1$ be the empty set and $\mathcal{C}_1$ the class of the NP-complete sets. No set except the empty one reduces to $A_1$, so $A_1 \notin \mathcal{C}_1$. Let $A_2 = \mathrm{SAT}$ and $\mathcal{C}_2 = \mathrm{P}$. The class $\mathrm{P}$ is closed under finite changes. So is $\mathcal{C}_1$: let $C$ be NP-complete and let $C'$ differ from $C$ on finitely many words. By @exr:npcr-finite both $C$ and its complement are infinite, so $C'$ contains a word $b_1$ and does not contain some $b_0$. In a reduction from $\mathrm{SAT}$ to $C$, replace each value on which $C$ and $C'$ differ by $b_1$ or $b_0$. Now (a) gives a set $A \le_p \mathrm{SAT}$ that is neither NP-complete nor in $\mathrm{P}$. Since $A \le_p \mathrm{SAT}$, it is in $\mathrm{NP}$.
:::

::: solution exr:npcr-compute-pruning
The test `TestCompute` of the package gives these numbers for $50$ formulas in each row.

| $m$ | $B$ | Mean | Maximum | $2Bm$ | Nodes of the tree |
| --- | --- | --- | --- | --- | --- |
| $8$ | $4$ | $50.9$ | $54$ | $64$ | $510$ |
| $8$ | $8$ | $84.9$ | $94$ | $128$ | $510$ |
| $12$ | $4$ | $83.1$ | $86$ | $96$ | $8190$ |
| $12$ | $8$ | $149.2$ | $158$ | $192$ | $8190$ |
| $16$ | $4$ | $115.4$ | $118$ | $128$ | $131\,070$ |
| $16$ | $8$ | $210.7$ | $220$ | $256$ | $131\,070$ |

The numbers grow like $m$ and not like $2^m$. They stay a little below $2Bm$. In the first rounds there are fewer than $2B$ words in the tree, and later some words have equal labels, so the list is often shorter than $B$.
:::

::: solution exr:npcr-lean
The theorem `schroeder_bernstein_of_rel` gives a bijection $h$ for which $x$ and $h(x)$ are in a relation that holds for all pairs $(x, f(x))$ and $(g(y), y)$. We take the relation that says both things that we want.

```lean
import Mathlib.SetTheory.Cardinal.SchroederBernstein

open Function in
theorem same_set {A B : Set (List Bool)} {f g : List Bool → List Bool}
    (hf : Injective f) (hg : Injective g)
    (hA : ∀ x, x ∈ A ↔ f x ∈ B) (hB : ∀ y, y ∈ B ↔ g y ∈ A)
    (hlen : ∀ y, y.length < (g y).length) :
    ∃ h : List Bool → List Bool, Bijective h ∧ (∀ x, x ∈ A ↔ h x ∈ B) ∧
      ∀ x, (h x).length ≤ max (f x).length x.length := by
  obtain ⟨h, hb, hR⟩ := Embedding.schroeder_bernstein_of_rel hf hg
    (fun x y => (x ∈ A ↔ y ∈ B) ∧ y.length ≤ max (f x).length x.length)
    (fun x => ⟨hA x, le_max_left _ _⟩)
    (fun y => ⟨(hB y).symm, (hlen y).le.trans (le_max_right _ _)⟩)
  exact ⟨h, hb, fun x => (hR x).1, fun x => (hR x).2⟩
```

It does not say that $h$ and $h^{-1}$ can be computed in polynomial time. For this one needs that the inverses of $f$ and $g$ can be computed in polynomial time, and that the chains are short.
:::
