---
title: Solutions
---

## Check yourself

::: answer chk:barr-opening
1. The proof would show $\mathrm{P}^A \neq \mathrm{PSPACE}^A$ for each $A$. But $\mathrm{P}^{\mathrm{TQBF}} = \mathrm{PSPACE}^{\mathrm{TQBF}}$, since both classes are equal to $\mathrm{PSPACE}$ (@exr:barr-np-pspace).
2. A formula in $2$-CNF gives a graph of implications between literals, and a machine in polynomial time decides satisfiability from this graph. The algorithm reads the formula. The argument speaks only of assignments and their values, so it overlooks this.
3. No. The proof of the time hierarchy theorem relativizes, so $\mathrm{P}^A \neq \mathrm{EXP}^A$ for each $A$. The barrier speaks only of statements that fail with some oracle.
:::

::: answer chk:barr-relativizing
1. It cannot be empty: the empty set is in $\mathrm{P}$, and a reduction that maps each word to one unsatisfiable formula shows $\emptyset \leq_p \mathrm{SAT}$. It can be decidable: each decidable set outside of $\mathrm{PSPACE}$ works, since $\mathrm{SAT}$ and $\mathrm{TQBF}$ are in $\mathrm{PSPACE}$. Such sets exist by the space hierarchy theorem.
2. The proof of Savitch's theorem goes through the configurations, and the query tape is a part of a configuration. If its cells did not count, a machine with $O(\log n)$ work cells could write a question of length $n^5$, or longer. Then there would be far more than $2^{O(\log n)}$ configurations, and a midpoint would not fit into the space of the simulation.
3. Yes. A deterministic machine goes through all choice words of length $p(n)$, one after the other, and asks the questions of each path itself. This takes time $2^{O(p(n))}$ with any oracle.
:::

::: answer chk:barr-random-oracle
1. For $n = 1$ we have $N = 2$, so $\Pr[Z_1] = (\frac12)^2 = \frac14$. For $n = 2$ we have $N = 4$, so $\Pr[Z_2] = (\frac34)^4 = \frac{81}{256}$.
2. The count of pairs uses that $x$ is the only witness in $B = A \cup W_x$, so that $B$ determines $x$. If $A$ already has five witnesses, then $B$ has six, and up to six pairs can give the same $B$. Then $B$ can arise with a larger probability than $\Pr[A = B]$, and the lemma fails.
3. One length gives an error with probability at least $\frac18$ only, and a machine can be right with probability $\frac78$. The many lengths give the bound $(\frac78)^r$ for each $r$, and only this tends to $0$.
:::

::: answer chk:barr-natural
1. It is constructive: compute the parity table and compare, in time $O(2^n)$. It is not large: $\mathcal{P}_n$ has one function, and $1 < 2^{-cn} \cdot 2^{2^n}$ for each $c$ and large $n$.
2. Here $d = 1$. A function is in $\mathcal{D}_2$ if it has at least one $1$ and no two neighbouring words with the value $1$. These are the four functions with exactly one $1$, and $x_1 \oplus x_2$ and its negation. So $\mathcal{D}_2$ has $6$ functions.
3. It is large: there are $\binom{N}{N/2} \geq 2^N/(N + 1)$ such functions, with $N = 2^n$, and $N + 1 \leq 2^{2n}$. It is not useful: the function $x_1$ has the value $1$ on half of all words, and its size is $0$.
:::

::: answer chk:barr-razborov-rudich
1. The test must decide if $g \in \mathcal{P}_m$ from the whole table of $g$. With $m = k$ this needs a circuit of size $2^{O(k)}$, but a test may have at most $2^{k^\varepsilon}$ gates. So the step "$C$ is an allowed test" fails.
2. The functions of the family have size $k^b \leq m^{2b/\varepsilon}$ after the cut. The exponent $2b/\varepsilon$ depends on the family, which can be any family in $\mathrm{P/poly}$. So the proof needs Condition 3 for an exponent that it does not know in advance.
3. $m = \lceil (10^8)^{1/4} \rceil = 100$. So $2^m = 2^{100}$, and $2^{k^\varepsilon} = 2^{10^4}$, which is far larger.
:::

::: answer chk:barr-mcsp
1. The table $0110$ belongs to $x_1 \oplus x_2$. This function is not constant and not a variable, so its size is not $0$, and one gate for $\oplus$ computes it. So $\langle 0110, 0 \rangle \notin \mathrm{MCSP}$ and $\langle 0110, 1 \rangle \in \mathrm{MCSP}$.
2. A table of length $8$ belongs to a function of three variables. The largest size of such a function is $4$ (@sec:ckts-opening). So the answer is $s \geq 4$.
3. The property "size larger than $n^2$" is large, but it is not useful against $\mathrm{P/poly}$: it contains functions of size $n^3$. Condition 3 asks for a size larger than $n^k$ for each $k$, and the bound $\lfloor 2^n/(2n) \rfloor$ is larger than each $n^k$ for large $n$. So the proof would not work with $n^2$.
:::

::: answer chk:barr-algebrization
1. The polynomial is $x_1 + x_2 - x_1 x_2$, and its value at $(3, 3)$ is $-3 = 2$. Second way: the sum of $\delta_{01}$, $\delta_{10}$ and $\delta_{11}$ at $(3, 3)$ is $(-2) \cdot 3 + 3 \cdot (-2) + 9 = -3 = 2$.
2. There is one set $A$, and $w$ goes into $A$. The polynomials over all fields must extend this one set, so the same word must be hidden from the questions over all fields.
3. The polynomial $\delta_w$ need not be $0$ at the points that $P_i$ asked. For example $\delta_{01}(3, 3) = (1 - 3) \cdot 3 = 4$ over $\mathbb{F}_5$. Then the new extension would change the answer to an earlier question, and the run of $P_i$ would change.
:::

::: answer chk:barr-ways-around
1. No. With the oracle $B$ the result $\mathrm{P} \neq \mathrm{NP}$ stays true, so no line has to fail, and the test finds nothing.
2. The property is not large, since $2^{-2^{n/2}}$ is far less than $2^{-cn}$. So the proof avoids the barrier of natural proofs.
3. The test needs an oracle with which $\mathrm{P} \neq \mathrm{NP}$ becomes false. With a random oracle $\mathrm{P}^A \neq \mathrm{NP}^A$ stays true (@thm:barr-random-oracle).
:::

::: answer chk:barr-link-prf
1. @def:barr-family speaks of functions with the values $0$ and $1$. With all $k$ bits the values would be words, and the test would compare $f_y$ with a random function with words as values. A test for one bit is a test for $k$ bits that ignores the other bits, so the first bit is the easier form to prove.
2. The advantage is the mean over the random words. So some fixed choice of the words gives at least the mean. A circuit is not uniform, and it can have these words as constants, at no cost in gates.
:::

## Solutions

::: solution exr:barr-nl-conl
Let $L \in \mathrm{NL}^A$, decided by a machine $N$ with the oracle $A$ in space $O(\log n)$. A configuration of $N$ consists of the state, the positions of the heads, the work tape and the query tape. All visited cells count as space, so a configuration has $O(\log n)$ bits, and there are polynomially many.

The proof of @thm:spcx-immerman-szelepcsenyi counts the configurations that can be reached in $i$ steps. It uses $N$ only in one line: "test if $c'$ follows from $c$ in one step". If $c$ is in the query state, the next state depends on the answer for the word on the query tape of $c$. The counting machine writes this word on its own query tape and asks $A$. This takes $O(\log n)$ cells. All other lines handle counters and configurations, and they do not change. So $\overline{L} \in \mathrm{NL}^A$, and $\mathrm{NL}^A = \mathrm{coNL}^A$.

The query tape must count as space, because the counters and the stored configurations have $O(\log n)$ bits only if a configuration has $O(\log n)$ bits. With a long query tape there would be too many configurations to count with such counters.
:::

::: solution exr:barr-p-poly
Let $P$ decide $L$ with the oracle $A$ in time $t(n)$, a polynomial. The circuit of @thm:ckts-from-machines has one row of nodes for each step, and it computes row $i + 1$ from row $i$. The query tape adds $t(n)$ cells to each row, with the symbols $0$, $1$ and blank, and the word on the tape is the part before the first blank.

At each step $i$ put $t(n)$ gates for $A$, one for each length $m \leq t(n)$. The gate for $m$ reads the first $m$ cells of the query tape. A small circuit tests if cell $m$ is not blank and cell $m + 1$ is blank, and selects the answer of the gate for this $m$. This answer is used if the state is the query state. The gates for $A$ count at most $t(n) \cdot t(n) \cdot (t(n) + 1)$ gates, and the rest is as in @thm:ckts-from-machines. So the size is polynomial, and $L \in \mathrm{P/poly}^A$.
:::

::: solution exr:barr-count-tables
(a) A table has $2^n$ places with $2$ values each, so there are $2^{2^n}$ tables.

(b) There are $16$ functions of two variables. The functions that depend on at most one variable are the two constants, $x_1$, $\neg x_1$, $x_2$ and $\neg x_2$. So $16 - 6 = 10$ functions depend on both variables.

(c) At least $2^{-cn} \cdot 2^{2^n} = 2^{-10} \cdot 2^{1024} = 2^{1014}$ functions.
:::

::: solution exr:barr-and
(a) By @eq:barr-multilinear the extension is $\delta_{11} = x_1 x_2$. At $(3, 3)$ the value is $9 = 4$ in $\mathbb{F}_5$.

(b) The polynomial $x_1 (1 - x_1)$ is $0$ at $x_1 = 0$ and at $x_1 = 1$. So $x_1 x_2 + x_1 (1 - x_1)$ also extends $f$, and its degree in $x_1$ is $2$. Its value at $(3, 3)$ is $4 + 3 \cdot (-2) = -2 = 3$. It is not $4$, so the extension of degree $2$ is not unique.
:::

::: solution exr:barr-bpp
(a) As in @sec:barr-random-oracle, there is a list $M_1, M_2, \dots$ of probabilistic oracle machines with clocks that covers $\mathrm{BPP}^A$ for each $A$. A countable union of events with probability $0$ has probability $0$. So it is enough to fix one $M = M_i$ and to show: with probability $1$, if $M$ with the oracle $A$ has error at most $\frac13$ on all inputs, then its set is in $\mathrm{P}^A$.

By @thm:bppr-amplification there is a machine $M'$ with time bound $q(n)$, a polynomial, that takes the majority of $O(n)$ runs of $M$. If $M$ has error at most $\frac13$ on $x$, then $M'$ has error at most $4^{-n}$ on $x$. Let $D$ be the deterministic machine that does the following on $x$ with $|x| = n$. For $j < q(n)$ it asks the word $u_{x, j} = x \, b_j \, 1^{q(n) + 1 - n - l}$, where $b_j$ is $j$ in binary with $l = \lceil \log_2 q(n) \rceil + 1$ letters. These words have length $q(n) + 1$ and are all different. Then $D$ runs $M'$ with the answers as coins.

Fix $x$, and fix the answers of $A$ to all words of length at most $q(n)$. Then the run of $M'$ asks only fixed words, and the coins are independent and uniform. So if $M$ has error at most $\frac13$ on $x$, then $D$ is wrong on $x$ with probability at most $4^{-n}$. Let $F_x$ be the event that $M$ has error at most $\frac13$ on $x$ and $D$ is wrong on $x$. Then $\Pr[F_x] \leq 4^{-n}$, and
$$ \sum_x \Pr[F_x] \leq \sum_{n \geq 0} 2^n 4^{-n} < \infty . $$
By @thm:borel-cantelli-first, with probability $1$ only finitely many events $F_x$ occur. If now $M$ has bounded error on all inputs, then $D$ is wrong on finitely many inputs only. A machine that keeps these inputs and their answers in a finite table, and runs $D$ on all others, decides the set of $M$. So it is in $\mathrm{P}^A$.

(b) With probability $1$ we have $\mathrm{P}^A \neq \mathrm{NP}^A$ (@thm:barr-random-oracle), and with probability $1$ we have $\mathrm{BPP}^A \subseteq \mathrm{P}^A$ by (a). Both events together have probability $1$, so some $A$ is in both. For this $A$ we have $\mathrm{P}^A = \mathrm{BPP}^A \neq \mathrm{NP}^A$.
:::

::: solution exr:barr-np-pspace
(a) We show $\mathrm{PSPACE}^A \subseteq \mathrm{PSPACE} \subseteq \mathrm{P}^A \subseteq \mathrm{NP}^A \subseteq \mathrm{PSPACE}^A$.

- $\mathrm{PSPACE}^A \subseteq \mathrm{PSPACE}$. Let $M$ use space $s(n)$, a polynomial. Each question has length at most $s(n)$, since the query tape counts as space. A machine without oracle runs $M$, and for each question $u$ it decides if $u \in \mathrm{TQBF}$ in space $r(|u|)$ for a polynomial $r$ (@thm:spcx-tqbf), with the same cells each time. The space is $O(s(n) + r(s(n)))$.
- $\mathrm{PSPACE} \subseteq \mathrm{P}^A$. For $L \in \mathrm{PSPACE}$ there is a reduction $f$ with $x \in L$ exactly if $f(x) \in \mathrm{TQBF}$ (@thm:spcx-tqbf). A machine computes $f(x)$ in polynomial time, writes it on the query tape and asks.
- $\mathrm{P}^A \subseteq \mathrm{NP}^A$ holds since a deterministic machine is a nondeterministic one.
- $\mathrm{NP}^A \subseteq \mathrm{PSPACE}^A$. A machine goes through all choice words and runs the machine of $\mathrm{NP}^A$ with each, with the same cells. Its questions have polynomial length.

(b) By (a), $\mathrm{NP}^A = \mathrm{P}^A$. The class $\mathrm{P}^A$ is closed under complements: exchange the accepting and the rejecting states. So $\mathrm{coNP}^A = \mathrm{P}^A = \mathrm{NP}^A$. For $\Sigma_k^{p, A}$: a set in it has the form $x \in L$ exactly if $\exists y_1 \forall y_2 \dots Q y_k \; R(x, y_1, \dots, y_k)$, with words $y_j$ of polynomial length and $R \in \mathrm{P}^A$. A machine in polynomial space goes through all values of $y_1, \dots, y_k$ in a recursion of depth $k$, and decides $R$ in polynomial space as in (a). So $\Sigma_k^{p, A} \subseteq \mathrm{PSPACE} = \mathrm{P}^A$, and $\mathrm{P}^A \subseteq \Sigma_k^{p, A}$ is clear.

(c) In the first step, $\mathrm{PSPACE}^A \subseteq \mathrm{PSPACE}$. Without this rule a machine in polynomial space could write a question of length $2^{p(n)}$ and get the value of a formula of this length in one step. Then the bound $r(|u|)$ would not be polynomial in $n$.
:::

::: solution exr:barr-zero-one
For each word $w$ let $X_w$ be the answer of $A$ to $w$. These are independent fair bits. Let $E$ be the event $\mathrm{P}^A = \mathrm{NP}^A$.

Let $A$ and $A'$ differ only at finitely many words. A machine with the oracle $A$ can simulate a machine with the oracle $A'$: it keeps the finitely many changed words in its states, and it asks $A$ about all other words. This costs no time. So $\mathrm{P}^A = \mathrm{P}^{A'}$ and $\mathrm{NP}^A = \mathrm{NP}^{A'}$, and $A \in E$ exactly if $A' \in E$.

Fix $m$, and let $\phi(A)$ be the set that has no word of length less than $m$ and is equal to $A$ at all other words. Then $A$ and $\phi(A)$ differ at finitely many words, so $A \in E$ exactly if $\phi(A) \in E$. The map $\phi$ depends only on the bits $X_w$ with $|w| \geq m$. So $E$ is in the σ-algebra of these bits, for each $m$. In other words $E$ is a tail event of the sequence of independent bits, and by @thm:indep-kolmogorov-01 it has probability $0$ or $1$.

The same argument works for $\mathrm{NP}^A = \mathrm{coNP}^A$, and for each statement about classes that do not change under finite changes of the oracle.
:::

::: solution exr:barr-mcsp-np
(a) Code a circuit with $g$ gates as a list of the gates. For each gate give one of the $16$ functions of two bits, with $4$ bits, and its two inputs, which are numbers among the $n$ inputs and the earlier gates, with $\lceil \log_2 (n + g) \rceil$ bits each. Let $g_0 = \min(s, \lfloor 13 \cdot 2^n / n \rfloor)$. Each function has size at most $13 \cdot 2^n / n$ (@prop:ckts-upper), so the pair is in $\mathrm{MCSP}$ exactly if a circuit with at most $g_0$ gates computes the table. The certificate has $O(g_0 \log (n + g_0)) = O(2^n)$ bits, so its length is linear in $N = 2^n$. The check evaluates the circuit at each of the $2^n$ words, with $O(g_0)$ steps on a machine with the usual polynomial cost for the access to the gates, and compares the result with the table. This takes time polynomial in $N$, and the input has length at least $N$.

(b) Let $C$ have $c$ gates. If $s \geq c$, the answer is yes. Otherwise $\langle C, s \rangle$ is in the set exactly if
$$ \exists D \ \forall x \in \{0, 1\}^n : \; D \text{ has at most } s \text{ gates and } D(x) = C(x) . $$
The code of $D$ has fewer than $c$ gates, so its length is polynomial in the length of the input. The word $x$ has $n$ letters. The inner condition is checked in polynomial time. So the set is in $\Sigma_2^p$.
:::

::: solution exr:barr-not-useful
(a) A machine reads the first letter of the table, so the property is constructive. Exactly half of all functions have $f(0^n) = 0$, so it is large with $c = 1$. The constant $0$ has it, with size $0$. So it is not useful.

(b) A machine counts the letters $1$ in the table in time $O(2^n \cdot n)$. Change the value at $0^n$: this is a bijection between the functions with an odd and with an even number of ones. So exactly half of all functions have the property, and it is large with $c = 1$. The function $x_1 \wedge \dots \wedge x_n$ has the value $1$ on exactly one word, and it has a circuit with $n - 1$ gates. So it is not useful against $\mathrm{P/poly}$.

Against disjunctions of conjunctions it is not useful either: $x_1 \wedge \dots \wedge x_n$ is a disjunction of one conjunction, with size $1$.
:::

::: solution exr:barr-not-large
(a) A machine computes the table of the parity and of its negation and compares, in time $O(2^n \cdot n)$. So $\mathcal{P}$ is constructive. It has $2$ functions, and $2 < 2^{-cn} \cdot 2^{2^n}$ for each $c$ and large $n$, so it is not large. By @thm:ckts-parity each circuit of depth $d$ for the parity has more than $2^{\varepsilon n^{1/(d-1)}}$ gates, for some $\varepsilon > 0$ and large $n$. This is larger than each $n^k$ for large $n$. A circuit for the negation gives one for the parity with one more gate on top, so the same bound holds for the negation, up to one gate. So $\mathcal{P}$ is useful against circuits of depth $d$.

(b) Let $\pi$ be the parity, and pair each function $f$ with $f \oplus \pi$. This is a bijection of order $2$ without fixed points, since $\pi \neq 0$. So the functions fall into pairs $\{f, g\}$ with $f \oplus g = \pi$. Suppose that both $f$ and $g$ have circuits of depth $d$ with at most $S$ gates. Then
$$ \pi = (f \wedge \neg g) \vee (\neg f \wedge g) $$
has a circuit of depth $d + 3$ with at most $2S + 5$ gates: two NOT gates, two AND gates and one OR gate. This is not possible. So in each pair at most one function has such a circuit, and at least half of all functions have none.

The property "no circuit of depth $d$ with at most $S$ gates" is large and useful. But the argument gives no fast test for it. A test that goes through all small circuits takes time $2^{\Theta(S \log S)}$, and for $S = n^k$ with $k \geq 2$ this is not $2^{O(n)}$. So the property is not known to be constructive, and the proof is not natural.
:::

::: solution exr:barr-unique
(a) For $n = 0$ the polynomial is a constant, and it is $0$ at the empty word. Let $n \geq 1$, and write $q = q_0 + x_n q_1$, where $q_0$ and $q_1$ are multilinear in $x_1, \dots, x_{n-1}$. Put $x_n = 0$: then $q_0$ is $0$ at all words of length $n - 1$, so $q_0 = 0$ by induction. Put $x_n = 1$: then $q_0 + q_1 = q_1$ is $0$ at all these words, so $q_1 = 0$. So $q = 0$.

(b) Let $V$ be the space of these polynomials. Its basis is the monomials $x_1^{e_1} \cdots x_n^{e_n}$ with all $e_i \leq 2$, so $\dim V = 3^n$. The map $V \to \mathbb{F}_p^{2^n}$ that takes the values at the words is linear, and it is onto, since the multilinear polynomials of @eq:barr-multilinear give all values. So its kernel has the dimension $3^n - 2^n$. The polynomials that extend a given function form a coset of the kernel. There are $p^{3^n - 2^n}$ of them.
:::

::: solution exr:barr-up
(a) Each stage of the proof of @thm:phie-baker-gill-solovay adds at most one word, and it has the length $n_i$. So $B$ has at most one word of each length. The machine for $L_B$ guesses a word of length $n$, asks it and accepts after $q_{\mathrm{yes}}$. Its accepting paths belong to the words of length $n$ in $B$, so there is at most one. Thus $L_B \in \mathrm{UP}^B$, and $L_B \notin \mathrm{P}^B$.

(b) The accepting paths on $1^{10}$ belong to the witnesses of length $10$. Let $N = 1024$ and $q = \frac1N$. The witnesses are independent, each with probability $q$. No witness has probability $(1 - q)^N \approx 0.36770$. Exactly one has probability $N q (1 - q)^{N - 1} = (1 - q)^{1023} \approx 0.36806$. The sum is about $0.7358$.

(c) Let $U_n$ be the event that there is at most one witness of length $n$, and let $N = 2^n$. As in (b),
$$ \Pr[U_n] = \left(1 - \tfrac1N\right)^N + \left(1 - \tfrac1N\right)^{N - 1} \leq e^{-1} \left(1 + \tfrac{N}{N - 1}\right) \leq \tfrac{7}{3e} < 0.86 $$
for $N \geq 4$, by $1 - t \leq e^{-t}$. The events $U_n$ depend on the words of length $2n$, so they are independent. Hence $\Pr[U_2 \cap \dots \cap U_r] \leq 0.86^{r - 1}$, which tends to $0$. So the machine has at most one accepting path on all inputs with probability $0$.
:::

::: solution exr:barr-fix-polynomial
(a) The map from $V$ to the values at $\{0, 1, c\}^n$ is linear. We show that its kernel is $0$, by induction on $n$. For $n = 0$ this is clear. Write $q = q_0 + x_n q_1 + x_n^2 q_2$ with $q_j$ in $n - 1$ variables of degree at most $2$ in each. Let $q$ be $0$ on $\{0, 1, c\}^n$, and fix $a \in \{0, 1, c\}^{n-1}$. The polynomial $t \mapsto q(a, t)$ has degree at most $2$ and the three different zeros $0, 1, c$, so it is $0$, and $q_0(a) = q_1(a) = q_2(a) = 0$. By induction $q_0 = q_1 = q_2 = 0$, so $q = 0$. Two polynomials with the same values at these points therefore agree.

(b) The space $V$ has the dimension $3^n$. A linear map from $V$ to $K^m$ with $m < 3^n$ has a kernel other than $0$. So two different polynomials of $V$ have the same values at these $m$ points.

(c) The polynomials that extend the known function form a coset of the space $W$ of polynomials in $V$ that are $0$ at all words. By @exr:barr-unique (its proof works over each field), $\dim W = 3^n - 2^n$. The $3^n - 2^n$ points of $\{0, 1, c\}^n$ that are not words suffice: together with the known values at the words they give all values on $\{0, 1, c\}^n$, and (a) applies. Fewer points do not suffice: a linear map from $W$ to $K^m$ with $m < 3^n - 2^n$ has a kernel other than $0$, so two extensions agree at these points and at all words.
:::

::: solution exr:barr-parity-natural
We have $2^{r(n)} \geq 2 n^2$.

*Constructive.* A subcube of dimension $r$ is given by the $n - r$ fixed letters and their values. There are at most $3^n$ subcubes, since each letter is fixed to $0$, fixed to $1$, or free. For each subcube the machine reads the $2^r$ values of $f$ on it and tests if they are equal. The time is $3^n \cdot \mathrm{poly}(2^n) = 2^{O(n)}$. If $r(n) > n$ there is no subcube of this dimension, and all functions are in $\mathcal{R}_n$.

*Large.* A random function is constant on a fixed subcube of dimension $r$ with probability $2 \cdot 2^{-2^r} \leq 2^{1 - 2n^2}$. By the union bound it is constant on some such subcube with probability at most $3^n \cdot 2^{1 - 2n^2}$. This is less than $\frac12$ for all $n \geq 1$. So at least half of all functions are in $\mathcal{R}_n$, and $\mathcal{R}$ is large with $c = 1$.

*Useful.* Fix $d$ and $k$, and take $\delta$ and $n_0$ from the given fact. Let $n \geq n_0$ be so large that $n^\delta \geq r(n)$. Let $f$ have a circuit of depth $d$ with at most $n^k$ gates. Fix some inputs so that the circuit becomes constant and at least $n^\delta$ inputs stay free. Then $f$ is constant on a subcube of dimension at least $n^\delta$. Fix further inputs until $r(n)$ stay free: $f$ is constant on a subcube of dimension $r(n)$, so $f \notin \mathcal{R}_n$.

*Parity.* On each subcube of dimension at least $1$ the parity takes both values, since the change of one free letter changes it. So the parity is in $\mathcal{R}_n$ for all $n$.
:::

::: solution exr:barr-factoring
(a) Let $\mathrm{MCSP} \in \mathrm{BPP}$. By @thm:ckts-adleman, $\mathrm{MCSP}$ has circuits of polynomial size. So the property $\mathcal{H}$ of the proof of @cor:barr-mcsp is decided from the table by circuits of size $2^{O(n)}$. The proof of @thm:barr-razborov-rudich uses Condition 1 only in one place: it needs a circuit of size $2^{O(m)}$ that decides if $g' \in \mathcal{P}_m$. These circuits serve this purpose. So the proof goes through, and no family in $\mathrm{P/poly}$ is pseudorandom against circuits of size $2^{k^\varepsilon}$, for each $\varepsilon > 0$.

(b) Let $\mathrm{MCSP} \in \mathrm{BPP}$, and let $\delta > 0$. If for all large $n$ no circuit of size $2^{n^\delta}$ factors a part $2^{-n^\delta}$ of the products, then the given fact gives a pseudorandom family, which contradicts (a). So the assumption is false: for infinitely many $n$ such a circuit exists.
:::

::: solution exr:barr-np-conp-oracle
*The set is in both classes.* Let $A$ have exactly one word of each length $n \geq 1$, and let $L_A = \{ 1^n : n \geq 1, \text{ the word of length } n \text{ in } A \text{ begins with } 1 \}$. A machine guesses a word $w$ of length $n$, asks it, and accepts if $w \in A$ and $w$ begins with $1$. It has an accepting path exactly if $1^n \in L_A$, so $L_A \in \mathrm{NP}^A$. A second machine rejects at once if the input is not of the form $1^n$ with $n \geq 1$. Otherwise it guesses $w$, asks it, and accepts if $w \in A$ and $w$ begins with $0$. It decides the complement of $L_A$, so $L_A \in \mathrm{coNP}^A$.

*The construction.* Use the list $P_1, P_2, \dots$ of @sec:phie-two-oracles. Choose $n_1 < n_2 < \dots$ with $n_{i+1} > p_i(n_i)$ and $p_i(n_i) < 2^{n_i - 1}$. For each length $m < n_1$ put $0^m$ into $A$. In stage $i$ all lengths below $n_i$ are already decided. Run $P_i$ on $1^{n_i}$ with the oracle that answers as $A$ for words shorter than $n_i$ and "no" for all longer words. It asks at most $p_i(n_i)$ words.

- For $m = n_i$: there are $2^{n_i - 1} > p_i(n_i)$ words of length $n_i$ that begin with $1$, and as many that begin with $0$. If $P_i$ accepted, put into $A$ an unasked word that begins with $0$. If it rejected, put an unasked word that begins with $1$.
- For $n_i < m < n_{i+1}$: there are $2^m > p_i(n_i)$ words of length $m$. Put one that $P_i$ did not ask into $A$.

Then each length gets exactly one word. All words of length at least $n_i$ that $P_i$ asked are not in $A$, so $P_i$ with the oracle $A$ gives the same answer on $1^{n_i}$ as in stage $i$. If it accepts, the word of length $n_i$ begins with $0$ and $1^{n_i} \notin L_A$. If it rejects, $1^{n_i} \in L_A$. So no $P_i$ decides $L_A$, and $L_A \notin \mathrm{P}^A$.
:::

::: solution exr:barr-size-random
(a) The test `TestCounts` in `examples/D14/barriers/barriers_test.go` computes `Size(3, Table(f))` for all $256$ tables and counts the sizes $0, 1, 2, 3, 4$. The counts are $5, 33, 114, 80, 24$, as in @sec:ckts-opening.

(b) The mean is
$$ \frac{0 \cdot 5 + 1 \cdot 33 + 2 \cdot 114 + 3 \cdot 80 + 4 \cdot 24}{256} = \frac{597}{256} \approx 2.33 . $$

(c) The function $x_1 \oplus x_2 \oplus x_3$ has size $2$: two gates for $\oplus$ compute it, and it is not a constant, not a variable and not a function of one gate. So the probability is $\frac{114 + 80 + 24}{256} = \frac{218}{256} = \frac{109}{128} \approx 0.85$.
:::

::: solution exr:barr-lean
All summands except the one for $w = v$ are $0$, since for $w \neq v$ some letter $i$ with $w_i \neq v_i$ gives a factor $0$. The summand for $v$ is $f(v)$, since each factor is $1$.

```lean
import Mathlib

open Finset

theorem extension_agrees {R : Type*} [CommRing R] {n : ℕ} (f : (Fin n → Bool) → R)
    (v : Fin n → Bool) :
    (∑ w, f w * ∏ i, (if w i then (if v i then (1 : R) else 0)
      else 1 - (if v i then (1 : R) else 0))) = f v := by
  rw [Finset.sum_eq_single v]
  · simp
  · intro w _ hw
    obtain ⟨i, hi⟩ : ∃ i, w i ≠ v i := by
      by_contra h
      push_neg at h
      exact hw (funext h)
    rw [Finset.prod_eq_zero (Finset.mem_univ i)]
    · simp
    · cases hw' : w i <;> cases hv : v i <;> simp_all
  · intro h
    exact absurd (Finset.mem_univ v) h
```
:::
