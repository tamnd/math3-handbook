---
title: Solutions
---

## Check yourself

::: answer chk:spcx-opening
1. The numbers have $10$ digits, since $2^{10} = 1024$. So $10 \cdot 30 = 300$ bits are enough, and a few more.
2. If a way goes twice through a room, we can cut out the part between. So there is a way that enters each room at most once. It has at most $10^6 - 1$ steps.
3. When it has found the room $w$ in the middle, it calls itself for the first half and then for the second half, and it prints the rooms of each part. At the lowest level it prints a room. There is still only one open question at each level.
:::

::: answer chk:spcx-classes
1. By @lem:spcx-configurations there are at most $(n + 2) \, 2^{10c}$ configurations. The machine halts, so on each path no configuration of a deterministic machine occurs twice, and the time is $O(n)$. (The same holds for a machine with guesses, since a path with a repetition could go on forever.)
2. $M_w$ can go around in a circle on the marked cells. Then $D$ would not halt, and it would not decide a set.
3. Both classes are parts of $\mathrm{PSPACE}$. The theorem gives a set in $\mathrm{SPACE}(n^2)$ that is not in $\mathrm{SPACE}(n)$. But this set could be in $\mathrm{P}$, since we do not know if $\mathrm{P} \subseteq \mathrm{SPACE}(n)$.
:::

::: answer chk:spcx-log-space
1. Once for each step of $G$ in which its input head is not at the place $0$, so at most $10^4$ times.
2. The machine goes with two counters through all pairs $(u, v)$. For each pair it goes once through the list of edges and looks for $(u, v)$.
3. A path that goes around in a circle of the graph would not halt. The accepting paths stay the same.
:::

::: answer chk:spcx-savitch
1. The space is $O(n^2)$. The constant changes, but the class $\mathrm{SPACE}(n^2)$ does not depend on it.
2. If the second half is being asked, the answer for the first half was yes. For all words before $E$ the answers were not both yes. So nothing else has to be stored.
3. A level needs three words in the middle in place of one, so $5m$ letters and a sign. But there are only $\lceil m/2 \rceil$ levels. So the space is about $2.5 m^2$ in place of $3 m^2$. The order does not change.
:::

::: answer chk:spcx-counting
1. No path with at most $i$ edges ends at this vertex. So the path of the machine gives up in line 4.
2. The list can have $2^m$ entries, and the memory has room for a constant number of vertices. So the machine finds the members again and again.
3. The set $R_1$ is $\{4, 5\}$, then $R_2 = \{2, 4, 5\}$, and from $2$ the only edge goes to $4$. So the numbers are $1, 2, 3, 3, 3, 3$.
:::

::: answer chk:spcx-tqbf
1. The first is false: for $x = 0$ we need $y = 1$, and then $z = 0$ makes the second clause false. The second is true: take $y = \neg x$.
2. It is always true. Take for $(U, W)$ a pair that is neither $(C, E)$ nor $(E, D)$. Then the left side of the implication is false.
3. Each of the $m$ levels has $3m$ quantifiers, so $3m^2 = 30\,000$.
:::

::: answer chk:spcx-games
1. I wins. I moves from $s$ to $v$, and II cannot move.
2. If $x_i = 1$, I cannot move from $c_j$ to $t_i$. If $x_i = 0$, I moves to $t_i$, and II cannot move to $b_i$. So I would win with a false literal and not with a true one.
3. II must choose the clause, because II wins if there is one bad clause. The number of variables is odd and the quantifiers alternate, so II moves at $c$.
:::

::: answer chk:spcx-tree
1. The sum is $8 + 27 + 64 + 125 = 224 = 4$ modulo $5$, and $-P(1) = -1 = 4$. For $x^4$ the sum is $1 + 1 + 1 + 1 = 4$, but $-P(0) = 0$. The degree $4$ is not less than $p - 1$.
2. $db = 16$, so $a = 4$, $M = 4$, and the bound is $512$.
3. The block $V$ belongs to a computation on a higher level, which needs its old content. A copy would have $db$ bits at each level, and this is what the method avoids.
:::

::: answer chk:spcx-williams
1. At most two. To visit both neighbors of its block, the head must go over a distance of $2b + 1$ cells, and it has $b$ steps.
2. The input does not change, so the machine can read it at any time. But it must know which letter comes next.
3. $\sqrt T + \sqrt T \log \sqrt T$, so $O(\sqrt T \log T)$. This is worse by a factor of the order of $\sqrt{\log T}$.
:::

## Exercises

::: solution exr:spcx-palindromes
The machine finds $\operatorname{bin}(n)$ with a counter. For each $i = 1, \dots, n$ it goes to the cell $i$, keeps the letter $x_i$ in its state, goes to the cell $n + 1 - i$, and compares. It rejects if two letters are different, and it accepts at the end. It needs the numbers $n$, $i$ and a counter for the way of the head, each with at most $\ell(n + 1)$ digits. For $n = 1000$ these are three numbers of $10$ digits, about $30$ cells and a few more for the ends.
:::

::: solution exr:spcx-addition
Let $x_i$ and $y_i$ be the digits at the place $2^i$. The carry $c_0$ is $0$, and $c_{i+1} = 1$ exactly if $x_i + y_i + c_i \geq 2$. For $i = n, n - 1, \dots, 0$ the machine computes $c_i$ from the start, with a loop over the places $0, \dots, i - 1$ and one bit for the present carry. Then it writes $x_i + y_i + c_i$ modulo $2$, with $x_n = y_n = 0$. Two counters and a pointer to the input are enough, so the space is $O(\log n)$. The carries are not stored, but computed again for each digit.
:::

::: solution exr:spcx-l-complement
For the complement, exchange "accept" and "reject". The machine halts on every input, so this is right. For the union and the intersection, run the machines for $A$ and $B$ one after the other and keep the first answer in the state. The space is the sum of two bounds of $O(\log n)$.

For $\mathrm{NL}$ the first proof fails. If a nondeterministic machine has an accepting path and a rejecting path on $x$, it accepts $x$, and it still accepts after the exchange. The result for $\mathrm{NL}$ is true, but it needs @thm:spcx-immerman-szelepcsenyi. The other two proofs work.
:::

::: solution exr:spcx-tqbf-values
1. True. E takes $y = x$. For $x = 0$ the first clause has $\neg y$ and the second has $\neg x$. For $x = 1$ the first has $x$ and the second has $y$.
2. False. A takes $x = 0$. If E takes $y = 0$, A takes $z = 0$ and the first clause is false. If E takes $y = 1$, A takes $z = 1$ and the second clause is false.
3. False. If $y = 0$, A takes $x = 1$. If $y = 1$, A takes $x = z = 0$.
:::

::: solution exr:spcx-two-sat
*It is in $\mathrm{NL}$.* Take a formula with clauses of at most two literals and its implication graph. The formula is not satisfiable exactly if for some variable $x$ this graph has a path from $x$ to $\neg x$ and a path from $\neg x$ to $x$ (@prop:ckl-two-sat). A machine with logarithmic space finds the arcs of this graph: there is an arc from $a$ to $b$ if one of the clauses is $(\neg a \vee b)$, in any order. A clause $(a)$ counts as $(a \vee a)$. A nondeterministic machine guesses $x$ and then the two paths, step by step, as in the proof of @thm:spcx-path-nl-complete. So the formulas that are not satisfiable are in $\mathrm{NL}$, and with @thm:spcx-immerman-szelepcsenyi so are the satisfiable ones.

*It is NL-hard.* Let $A \in \mathrm{NL}$. The complement of $A$ is in $\mathrm{NL}$ too, so a log-space reduction maps $x$ to $\langle G, s, t \rangle$, such that $x \in A$ exactly if there is *no* path from $s$ to $t$. We take a variable $x_v$ for each vertex $v$, the clause $(\neg x_u \vee x_v)$ for each edge from $u$ to $v$, and the clauses $(x_s)$ and $(\neg x_t)$. If there is a path from $s$ to $t$, then $x_s = 1$ forces $x_v = 1$ along the path, against $(\neg x_t)$. If there is none, put $x_v = 1$ exactly for the vertices that $s$ reaches. This satisfies all clauses. The formula is written in logarithmic space, and @prop:spcx-log-composition joins the two reductions.
:::

::: solution exr:spcx-strongly-connected
*It is in $\mathrm{NL}$.* A machine goes with two counters through all pairs $(u, v)$ and guesses a path for each pair, as for $\mathrm{PATH}$. It rejects if a guess fails.

*It is NL-hard.* We reduce $\mathrm{PATH}$. From $\langle G, s, t \rangle$ we get $G'$ by adding the edges $v \to s$ and $t \to v$ for all vertices $v$. If $G$ has a path from $s$ to $t$, then in $G'$ there is a way $u \to s \to \dots \to t \to v$ for all $u$ and $v$. Conversely let $G'$ be strongly connected. Then it has a path from $s$ to $t$ that repeats no vertex. It uses no new edge into $s$ and no new edge out of $t$. So it is a path in $G$.
:::

::: solution exr:spcx-loglog
*Little space.* The machine checks that the first numeral is $1$. Then for $i = 1, 2, \dots$ it checks that the next numeral is $\operatorname{bin}(i + 1)$. For this it goes through the places $r = 1, 2, \dots$ from the lowest digit on. For each place it finds the $r$-th digit from the end of both numerals, with a counter, and it keeps the carry in its state. It stops at the first fault. If it works on the numeral after $\operatorname{bin}(i)$, then the input begins with $w_i$, so $n \geq i$. The counters go up to $\ell(i) + 2$ at most, and they need $O(\log \ell(i)) = O(\log \log n)$ cells.

*Not regular.* Let $n_m$ be the length of $w_m$ in bits. Then $n_{m+1} - n_m = 2 (\ell(m + 1) + 1)$, and this grows without a bound. Suppose that a finite automaton with $q$ states decides the set. On a word $w_m$ with $n_m \geq q$ it repeats a state, so there is a part of length $k$ with $1 \leq k \leq q$ that can be repeated as often as we like. So the set has words of the lengths $n_m, n_m + k, n_m + 2k, \dots$, and neighboring lengths differ by at most $q$. This is a contradiction.
:::

::: solution exr:spcx-complete-sets
1. A universal machine (@cor:tihi-universal) simulates $t$ steps of $M_\alpha$ on $x$ in time polynomial in $|\alpha| + |x| + t$, so $K_{\mathrm{P}} \in \mathrm{P}$. Let $M_\alpha$ decide $A$ in at most $n^k + k$ steps. The function $x \mapsto \langle \langle \alpha, x \rangle, 1^{n^k + k} \rangle$ is a reduction. The word $\alpha$ is fixed, and a counter with $O(\log n)$ digits controls the ones.

2. If $\mathrm{L} = \mathrm{P}$, then $K_{\mathrm{P}} \in \mathrm{L}$. If $K_{\mathrm{P}} \in \mathrm{L}$, then each $A \in \mathrm{P}$ is in $\mathrm{L}$ by @prop:spcx-log-composition.

3. Let $K_{\mathrm{NL}}$ be the set of all $\langle \langle \alpha, x \rangle, 1^s \rangle$ for which $N_\alpha$ accepts $x$ on a path whose configurations, written as words over $\{0, 1\}$ in a fixed code, have a length of at most $\ell(s)$. A nondeterministic machine keeps one such word, guesses the choices of $N_\alpha$, and finds the steps in the table of $\alpha$ on the input tape. There are fewer than $4s$ such words, so it stops after $4s$ steps. All this takes $O(\log n)$ cells. Now let $N_\alpha$ decide $A$ in space $O(\log n)$. Its configurations are words of length at most $k \, \ell(n) + k$ for a constant $k$. So we take $s = (2n + 2)^{2k}$, whose length is at least this number for $n \geq 1$.

A bound for the cells of $N_\alpha$ is not enough, because the alphabet of $N_\alpha$ can be large. One cell of $N_\alpha$ can need about $\log |\alpha|$ cells of the simulating machine. The product $\log |\alpha| \cdot \log s$ can be of the order of $\log^2 n$, which is not $O(\log n)$.
:::

::: solution exr:spcx-nspace-hierarchy
Let $U$ be the following nondeterministic machine. On an input $w$ of length $n$ it marks $g(n)$ cells. On these it simulates the nondeterministic machine $N_w$ on $w$, with the coding of the proof of @thm:spcx-hierarchy, and it guesses the choices. It rejects if it needs more cells or if a counter reaches $(n + 2) \, 2^{g(n)}$. Let $B'$ be the set that $U$ decides. Then $B' \in \mathrm{NSPACE}(g)$. By @thm:spcx-immerman-szelepcsenyi its complement $B$ is in $\mathrm{NSPACE}(g)$ too.

Suppose that $N$ decides $B$ in space $c_0 f(n)$, and let $u$ be its code. Take $w = u10^j$. As in the proof of @thm:spcx-hierarchy, for large $j$ the paths of $N$ on $w$ fit into the $g(n)$ cells. If $N$ accepts $w$, then by @lem:spcx-configurations an accepting path with fewer than $(n + 2) \, 2^{g(n)}$ steps exists. So $U$ accepts $w$ exactly if $N$ does. This says $w \in B'$ exactly if $w \in B$, a contradiction. The inclusion holds because $f(n) = O(g(n))$.
:::

::: solution exr:spcx-padding
Let $N$ decide $A \in \mathrm{NSPACE}(n)$. Let $A'$ be the set of the words $x' = \langle x, 1^{2^{|x|}} \rangle$ with $x \in A$. Its members have a length $n' > 2^{|x|}$, so $|x| < \log n'$. A nondeterministic machine checks the form of its input with counters of $O(\log n')$ digits. It first checks that $|x| \leq \log n'$, and then it runs $N$ on $x$ in $O(|x|)$ cells. So $A' \in \mathrm{NL}$.

By the hypothesis a deterministic machine $V$ decides $A'$ in space $O(\log n')$. To decide $A$ from $x$ with $n = |x|$, simulate $V$ on $x'$ without writing $x'$. The position $i$ of the input head of $V$ is a number with $O(n)$ digits, and the letter at the place $i$ follows from $i$, $n$ and $x$. The work tapes of $V$ need $O(\log n') = O(n)$ cells. So $A \in \mathrm{SPACE}(n)$.
:::

::: solution exr:spcx-mod-three-game
For the order $\forall \exists$: E has a winning plan exactly if $3$ divides $m$. Let $W_j$ be the set of the sums modulo $3$ from which E can win if $j$ pairs are still to come. Then $W_0 = \{0\}$. If A chooses $0$, then E can add $0$ or $1$. If A chooses $1$, then E can add $1$ or $2$. So $r \in W_{j+1}$ exactly if one of $r, r + 1$ is in $W_j$ and one of $r + 1, r + 2$ is. If $W_j$ has one element $w$, then this holds only for $r + 1 = w$. By induction $W_j = \{-j\}$. The game starts with $r = 0$, so E wins exactly if $m$ is divisible by $3$. The plan is to answer with $x_{2i} = 1 - x_{2i-1}$, so that each pair adds $1$.

For the order $\exists \forall$: now $r \in W_{j+1}$ exactly if both $r, r + 1$ are in $W_j$ or both $r + 1, r + 2$ are. Since $W_0$ has one element, $W_1$ is empty, and so are all later sets. So A has a winning plan for each $m \geq 1$.
:::

::: solution exr:spcx-power-sums
If $i = 0$, the sum is $p \cdot 1 = 0$. Let $i \geq 1$. Then the term for $\lambda = 0$ is $0$. If $p - 1$ divides $i$, each other term is $1$ by Fermat's theorem, so the sum is $p - 1 = -1$. Otherwise write $i = k(p - 1) + r$ with $1 \leq r \leq p - 2$. Then $\lambda^i = \lambda^r$ for $\lambda \neq 0$, and the sum is $S_r = 0$ by the proof of @lem:spcx-dirty-sum. So the sum is $-1$ if $i \geq 1$ and $p - 1$ divides $i$, and $0$ otherwise.

For $P(x) = x^{p-1}$ we write $P(\lambda \tau + v) = \sum_i c_i \lambda^i$ with $c_0 = v^{p-1}$ and $c_{p-1} = \tau^{p-1}$. The sum over $\lambda \neq 0$ is $-c_0 - c_{p-1} = -P(v) - P(\tau)$. So for the degree $p - 1$ the lemma is wrong by the term $-P(\tau)$.
:::

::: solution exr:spcx-squaring
1. Replace each square $E^2$ by $EE$. An expression of length $n$ becomes one of length at most $2^n$. It gives a nondeterministic automaton with $2^{O(n)}$ states. A nondeterministic machine shows that two expressions $E$ and $F$ are different: it guesses a word letter by letter, and for both automata it keeps the set of the states that can be reached. It accepts if at some moment exactly one of the two sets has an accepting state. A counter stops it after as many steps as there are pairs of sets. The space is $2^{O(n)}$. By @thm:spcx-savitch and since squares are still $2^{O(n)}$, $\mathrm{EQ}_\Delta \in \mathrm{SPACE}(2^{O(n)})$.

2. Let $S = 2^N$, which is at least $n + 2$ for large $c$. A configuration is a word with $S$ symbols, in which the cell of the head has a symbol for the pair (state, letter). Let $\Delta$ consist of all these symbols and of $\#$. The run of $M$ on $x$ gives the word $\#C_0\#C_1\#\dots$, and after a halt the configuration repeats. A symbol $S + 1$ places after another one depends on this one, $b$, and on its two neighbors $a$ and $c$: it is $\varphi(a, b, c)$ for a fixed function $\varphi$, with $\varphi(a, \#, c) = \#$. So $x \notin A$ exactly if some word begins with $\#C_0\#$, follows the rule $\varphi$, and has a symbol with the rejecting state. The expression $E_x$ is the union of expressions for the words that break one of these conditions. We write $E^K$ with the help of squares in length $O(|E| \log K)$, by the binary digits of $K$.

- *Too short:* $(\Delta \cup \varepsilon)^{S+1}$.
- *A wrong start:* $\Delta^i (\Delta \setminus \{c_i\}) \Delta^*$ for the first $n + 1$ symbols $c_0 = \#, c_1, \dots, c_n$ of $\#C_0$. Then $\Delta^{n+1} (\Delta \cup \varepsilon)^{S - n - 1} (\Delta \setminus \{\text{blank}\}) \Delta^*$ and $\Delta^{S+1} (\Delta \setminus \{\#\}) \Delta^*$.
- *A wrong step:* $\Delta^* \, a b c \, \Delta^{S-1} \, d \, \Delta^*$ for all $a, b, c, d$ with $d \neq \varphi(a, b, c)$.
- *No rejection:* $(\Delta \setminus R)^*$, where $R$ is the set of the symbols with the rejecting state.

The second item has $n + 1$ expressions of length $O(n)$, and the others have length $O(N)$. So the length is $O(n^2)$, and the expression can be written in polynomial time. It describes $\Delta^*$ exactly if no word fulfills all conditions, so exactly if $x \in A$.

3. By @thm:spcx-hierarchy there is a set $A \in \mathrm{SPACE}(2^n)$ that is not in $\mathrm{SPACE}(2^{n/2})$, with rounded bounds. A machine with one tape decides it with $2^{n+c}$ cells: the input and the work tapes are tracks of the tape, and symbols for several cells save the constant factor. We fix $A$, this machine, and its alphabet $\Delta$ from part 2. If $\mathrm{EQ}_\Delta \in \mathrm{SPACE}(2^{n^{1/3}})$, then we decide $A$ by writing $E_x$ and comparing it with $\Delta^*$. The length of $E_x$ is at most $c' n^2$, so this takes space $O(2^{c'' n^{2/3}})$ and a polynomial. This is $o(2^{n/2})$, a contradiction. Each polynomial is at most $2^{n^{1/3}}$ for large $n$, so $\mathrm{EQ}_\Delta \notin \mathrm{PSPACE}$ for this $\Delta$. The result is from [@meyerstockmeyer1972].
:::

::: solution exr:spcx-three-registers
We use induction on the depth. If $f$ is a variable or $1$, one instruction $R_i \leftarrow R_i + R_j \cdot f$ is enough. For $g \oplus h$ we run the programs for $g$ and for $h$, with at most $2 \cdot 4^{d-1}$ instructions. For $\neg g = g \oplus 1$ we run the program for $g$ and add $R_i \leftarrow R_i + R_j$.

For $g \wedge h$ let $k$ be the third number. We run four programs one after the other, which exist by the induction hypothesis:
$$ R_k \mathrel{+}= R_j g , \qquad R_i \mathrel{+}= R_k h , \qquad R_k \mathrel{+}= R_j g , \qquad R_i \mathrel{+}= R_k h . $$
Let $r_i, r_j, r_k$ be the contents at the start. After the first two programs $R_k = r_k + r_j g$ and $R_i = r_i + r_k h + r_j g h$. The third one gives back $R_k = r_k$, because $2 r_j g = 0$. The last one gives $R_i = r_i + r_j g h$. These are at most $4 \cdot 4^{d-1} = 4^d$ instructions. The registers $R_j$ and $R_k$ hold their old values.

To evaluate $f$, start with $R_1 = 0$ and $R_2 = 1$ and run the program for $i = 1$, $j = 2$. At the end $R_1 = f(x)$. The memory has three bits and the number of the present instruction, which has at most $2d + 1$ digits. From this number and the formula one finds the instruction. So with depth $O(\log n)$ the space is $O(\log n)$. The construction is from [@benorcleve1992], and it is an early relative of the method of @sec:spcx-tree.
:::

::: solution exr:spcx-one-tape-tree
1. The blocks of the tape are not blank at the start, but the machine reads their first content on its own input tape. Let $q(i)$ be the block at the start of the interval $i$. The interval $i$ needs the state and the position from $i - 1$, and the blocks $q(i) - 1$, $q(i)$, $q(i) + 1$. The record of $i - 1$ has the blocks $q(i-1) - 1$, $q(i-1)$, $q(i-1) + 1$, and $|q(i) - q(i-1)| \leq 1$. So at most one of the three blocks is missing in it. This one comes from the last earlier interval that has it, or from the input. So there are at most two children. In the same way a machine with $k$ work tapes needs at most $k + 1$ children.

2. Let $b_0 = \sqrt{T \log T}$, so $b_0 \geq 8$. If $b \geq b_0$, the first term is large enough. Let $2 \leq b < b_0$. The function $\frac{\log b}b$ grows up to $b = e$ and then falls, so on this range its least value is at an end. It is $\frac12$ at $2$ and also at $4$, and less at $b_0 \geq 8$. So
$$ \frac Tb \log b \geq T \, \frac{\log b_0}{b_0} \geq \frac{T \cdot \frac12 \log T}{\sqrt{T \log T}} = \tfrac12 \sqrt{T \log T} . $$
:::

::: solution exr:spcx-one-tape-root
Let $t = c \, T(n)$ be a bound for the steps of $M$, and let $b = \lceil \sqrt t \, \rceil$.

*Few crossings.* For $0 \leq r < b$ look at the borders between the cells $r + qb - 1$ and $r + qb$, for all integers $q$. In each step the head crosses at most one border of the tape. So the numbers of crossings for the $b$ values of $r$ have a sum of at most $t$, and for some $r$ there are at most $t / b \leq \sqrt t$ crossings. For this $r$ the *list* $\Lambda$ contains for each border, from left to right, the states of $M$ at the crossings in the order of time. Only borders with a crossing are listed, with a mark for the piece where the head starts. The list has $O(\sqrt t)$ symbols of a fixed alphabet.

*Checking one piece.* A piece is the part of the tape between two neighboring borders, with $b$ cells. Given a list, the machine simulates $M$ on one piece only, with $b$ cells and the first content from the input. In the piece of the start it begins with the first step of $M$. In a piece on the right of it, the head comes in for the first time over the left border, in the first state of the list of this border. The other side is symmetric. When the head leaves the piece over a border, the machine compares the state with the next state in the list of this border. The head must come back over the same border, in the state that follows in the list. So the order of the crossings at the two borders is always determined. The check fails if a state is wrong or missing, if entries are left over at the end, or if the simulation takes more than $t$ steps. A piece *halts* if $M$ halts in it. Then no entries may be left over either.

*All lists.* The machine goes through all $r$ and all lists with at most $\sqrt t$ states. It takes the first one for which all pieces pass the check and exactly one piece halts, and it gives the answer of $M$ in this piece. The true list for the good $r$ passes, so such a list exists.

*The answer is right.* Let $\Lambda$ be a list that passes, perhaps not the true one. We follow the true run of $M$. By induction, while the true head is in a piece, the simulation of this piece does the same steps. At the start this holds. When the head leaves a piece in a state $q$, the check of this piece has found $q$ as the next entry for this border. The neighbor piece waits for its head at the same border, and the same entry lets it go on in the state $q$, with the content that the true run left there. So the true run follows the list until $M$ halts, and then the piece in which it halts is a piece that halts in the check. There is only one, so the answer is the true one.

*The space.* The list and one piece take $O(\sqrt t)$ cells, and the counters take $O(\log t)$. So $A \in \mathrm{SPACE}(\sqrt T)$. No tree and no field are needed. A preprint of 25 September 2026 claims space $T^{2/5}$ for one tape, up to powers of $\log T$ [@openai2026onetape]. On 24 December 2026 this claim was not refereed.
:::

::: solution exr:spcx-count-calls
The numbers are $1, 17, 273, 4369, 69\,905$. A call at an inner vertex makes $2 \cdot 2 \cdot (p - 1) = 16$ calls for its two children. So the number $N_h$ fulfills $N_0 = 1$ and $N_{h+1} = 1 + 16 N_h$, and this gives $N_h = \frac{16^{h+1} - 1}{15}$. The test `TestRegisters` checks this for random trees and random contents of the registers. A tree of height $h$ has $2^{h+1} - 1$ vertices, so the time is about the fourth power of the size of the tree.

For $p = 3$ take the function $f(x, y) = xy$, two leaves with the bits $0$ and $0$, and $X = Y = 1$, $Z = 0$. For $\lambda = 1$ and $\lambda = 2$ the product $XY$ is $1$ and $4 = 1$. So $Z$ becomes $-2 = 1$, but the value of the vertex is $0$. The degree $2$ is not less than $p - 1 = 2$.
:::

::: solution exr:spcx-lean-sum
The sum over all $x$, with $x = 0$ included, is $0$: exchange the two sums and use the sums of the powers. Then move the term for $x = 0$ to the other side.

```lean
import Mathlib.Algebra.Polynomial.Eval.Degree
import Mathlib.FieldTheory.Finite.Basic

open Polynomial

theorem sum_eval (p : ℕ) [Fact p.Prime] (P : (ZMod p)[X]) (h : P.natDegree < p - 1) :
    ∑ x ∈ Finset.univ.erase 0, P.eval x = -P.eval 0 := by
  have all : ∑ x : ZMod p, P.eval x = 0 := by
    simp_rw [eval_eq_sum_range]
    rw [Finset.sum_comm]
    refine Finset.sum_eq_zero fun i hi => ?_
    have hi' := Finset.mem_range.mp hi
    rw [← Finset.mul_sum, FiniteField.sum_pow_lt_card_sub_one, mul_zero]
    rw [ZMod.card]
    omega
  rw [← Finset.sum_erase_add _ _ (Finset.mem_univ 0)] at all
  exact eq_neg_of_add_eq_zero_left all
```
:::
