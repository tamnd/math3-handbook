---
title: Solutions
---

## Check yourself

::: answer chk:ckts-opening
1. The parity $a \oplus b \oplus c$ is $1$ if one or three of the bits are $1$. So the function is $(a \oplus b \oplus c) \wedge \neg (a \wedge b)$. Its gates are the two gates $\oplus$, the gate $a \wedge b$ and one gate $u \wedge \neg v$.
2. The functions $0, 1, a, b$ need no gate. Each of the other $12$ functions is the type of one gate.
3. No variable: $2$ functions. Exactly one variable: $3 \cdot 2 = 6$. Exactly two: $3 \cdot 10 = 30$. So $256 - 38 = 218$ functions depend on all three.
:::

::: answer chk:ckts-classes
1. One circuit, or one advice word, must serve for all $x$ of a length. If the advice could depend on $x$, then one letter "$x \in A$" would be enough, and every set would be in the class.
2. For $n = 0$ the constant $1$, for $n = 1$ the constant $0$, and for $n = 2$ the gate $x_1 \oplus x_2$.
3. The letter $x_{j+1}$ is in the cell $j$. In $t$ steps the head sees only cells $j \leq t$, so the letters after $x_{t+1}$ have no effect, and the circuit does not use these inputs.
:::

::: answer chk:ckts-machines
1. $K_1$ is the snapshot before step $1$. It contains the start state, a blank and $x_1$, so it depends on $x_1$. The snapshot $K_2$ depends on $x_2$, and $K_3$ on $x_1$, $x_2$ and $x_3$.
2. With error $\frac13$ we get only $\frac23 - \frac16 = \frac12$, and this is not more than half. If the error of $M$ is first made less than $\delta$ (@thm:bppr-amplification), each constant that is at most $\frac12 - \delta$ works. So every constant below $\frac12$ is enough.
3. $2^{3 \cdot 10} = 1024^3 \approx 1.07 \cdot 10^9$ runs.
:::

::: answer chk:ckts-counting
1. The number $N(n, S)$ counts lists of gates without a choice of the output. If the output could be any node, there would be a further factor $n + 2 + S$.
2. $5 < 2^k \leq 10$ gives $k = 3$. Then $2^{2^k} = 256$, and $2^{n-k} = 2^{17} = 131\,072$. So nearly all gates belong to the selection.
3. There is a function with a size above $3$ and at most $6$. The table shows that there are $24$ functions of size $4$.
:::

::: answer chk:ckts-karp-lipton
1. The union bound would give $2^n \cdot \frac13$, which is at least $1$ for $n \geq 2$. So it says nothing.
2. First $u = 1$: yes, since $z = 10$ and $z = 11$ are good. Then $u = 11$: yes. So $z = 11$.
3. The circuit that always says yes would then pass for each $x$, and the formula would be true for all $x$.
:::

::: answer chk:ckts-kannan
1. The formula has the quantifier "for all $j$". For one $j$ the test compares one entry, and this entry is computed from $j$ and at most one letter of $x$.
2. $C'$ is in the second block, with $\forall$, and $D'$ is in the third block, with $\exists$. So $D'$ is chosen when $C'$ is known.
3. The second one: $\mathrm{NP} = \mathrm{P} \subseteq \mathrm{P/poly}$.
:::

::: answer chk:ckts-depth
1. At most $2d$ bits: for each level the direction, and the value of the first node.
2. The entries for paths with at most two steps that use $4 \to 5$: $M_1[4, 5]$, $M_1[3, 5]$ and $M_1[4, 6]$. They become $0$.
3. One processor must compute all gates one after the other. Its time is at least the size, and the size may be a polynomial of high degree.
:::

::: answer chk:ckts-barrington
1. $x \vee y = \neg (\neg x \wedge \neg y)$. Since $\beta \alpha \beta^{-1} \alpha^{-1} = \gamma^{-1}$, the list $(x, e, \beta)$, $(y, e, \alpha)$, $(x, e, \beta^{-1})$, $(y, e, \alpha^{-1})$ computes $\neg x \wedge \neg y$ with $\gamma^{-1}$. For the negation, change the last instruction to $(y, \gamma, \alpha^{-1} \gamma)$. The length is $4$.
2. It is the inverse of $\alpha \beta \alpha^{-1} \beta^{-1}$, so it is $\gamma^{-1} = (1\,4\,5\,2\,3)$.
3. For a gate we need lists for its nodes with the cycles $p$, $q$, $p^{-1}$ and $q^{-1}$, and for a negation with $\sigma^{-1}$. These are other cycles than $\sigma$.
:::

::: answer chk:ckts-small-depth
1. $(x_1 \wedge \neg x_2 \wedge \neg x_3) \vee (\neg x_1 \wedge x_2 \wedge \neg x_3) \vee (\neg x_1 \wedge \neg x_2 \wedge x_3) \vee (x_1 \wedge x_2 \wedge x_3)$, with $2^{3-1} = 4$ conjunctions.
2. By induction over the gates: if an input changes from $0$ to $1$, then no node changes from $1$ to $0$, because $\wedge$ and $\vee$ have this property for each of their nodes.
3. $\mathrm{NC} \subseteq \mathrm{P}$, since $\mathrm{CVP} \in \mathrm{P}$.
:::

::: answer chk:ckts-link-solvable
1. The group $V = \{e, (1\,2)(3\,4), (1\,3)(2\,4), (1\,4)(2\,3)\}$. It is commutative, so all commutators of its elements are $e$.
2. Yes. With products from left to right, $p = (1\,2\,3)$ and $q = (3\,4\,5)$ give $p \, q \, p^{-1} q^{-1} = (2\,3\,5)$. A new name for each point gives every other 3-cycle. So the 3-cycles also work.
:::

## Exercises

::: solution exr:ckts-adder
Let the numbers have the digits $a_0, \dots, a_{n-1}$ and $b_0, \dots, b_{n-1}$, where $a_0$ and $b_0$ are the lowest. At the lowest place the digit of the sum is $a_0 \oplus b_0$ and the carry is $c_1 = a_0 \wedge b_0$. These are $2$ gates. At the place $i \geq 1$ there is a carry $c_i$. Compute $d = a_i \oplus b_i$ and the digit $d \oplus c_i$. The next carry is the majority of $a_i, b_i, c_i$. By @eq:ckts-majority it is $(d \wedge (b_i \oplus c_i)) \oplus b_i$, which needs $3$ more gates. So the place $i$ has $5$ gates. The last carry is the highest digit. Together these are $2 + 5(n - 1) = 5n - 3$ gates.
:::

::: solution exr:ckts-all-variables
Take a circuit for $f$ with the least number $s$ of gates. If $s = 0$, then $f$ is a constant or an input, so $n = 1$ and the claim holds. Let $s \geq 1$. The output is a gate. Each gate other than the output is a node of another gate, since otherwise we could delete it. Each input is a node of some gate, since $f$ depends on it. So at least $n + s - 1$ places for nodes are used. There are $2s$ places. So $n + s - 1 \leq 2s$ and $s \geq n - 1$.
:::

::: solution exr:ckts-parity
(a) The gates $x_1 \oplus x_2$, $(x_1 \oplus x_2) \oplus x_3$ and so on are $n - 1$ gates. The parity depends on all variables, so @exr:ckts-all-variables gives the lower bound.

(b) The conjunction and the disjunction of all inputs also depend on all variables, and $n - 1$ gates compute them.

(c) A node of depth $d$ depends on at most $2^d$ inputs, by induction on $d$. So the depth is at least $\lceil \log n \rceil$. A balanced tree reaches it with $n - 1$ gates.
:::

::: solution exr:ckts-undecidable
(a) For each set $M$ of natural numbers, $\{1^m : m \in M\}$ is in $\mathrm{P/poly}$ by @prop:ckts-tally. There are uncountably many sets $M$. A machine is given by a word, so there are only countably many machines.

(b) For $n \geq 6$ let $f_n$ be a function of $n$ variables with a size larger than $2^n / (2n)$ (@thm:ckts-shannon). Let $A$ be the set of the words $x$ of length $n \geq 6$ with $f_n(x) = 1$. For each $k$ we have $2^n / (2n) > n^k + k$ for all large $n$, so no family of polynomial size decides $A$.
:::

::: solution exr:ckts-exp-hard
Let $n \geq 6$, $N = 2^n$ and $S = \lfloor 2^n / (2n) \rfloor$. We read a word $w$ of length $N$ as the table of a function $f_w$ of $n$ variables. Call $w$ *hard* if no circuit with at most $S$ gates computes $f_w$. By @thm:ckts-shannon there is a hard word. Let $w_n$ be the first one in the order of words.

Let $T$ be the set of all $\langle 1^N, j \rangle$ with $N = 2^n$, $n \geq 6$ and $|j| = n$ such that the letter of $w_n$ at the place $j$ is $1$. Here $C$ and $C'$ are circuits with at most $S$ gates, and $w, w'$ are words of length $N$. The condition is that there is a $w$ with this letter such that for all $C$ and $w'$ there is a $C'$ with two properties. $C$ does not compute $f_w$, and $w' \geq w$ or $C'$ computes $f_{w'}$. The codes have the length $O(S \log N) = O(N)$. To test if a circuit computes a given table, a machine looks at $N$ points, in time polynomial in $N$. So $T \in \Sigma_3^p$.

By @exr:phie-p-np, $\mathrm{P} = \mathrm{NP}$ gives $\mathrm{PH} = \mathrm{P}$. So a machine decides $T$ in time polynomial in $N$. Let $A$ be the set of all $x$ with $|x| = n \geq 6$ and $\langle 1^{2^n}, x \rangle \in T$. A machine writes $1^{2^n}$ and decides this in time $2^{O(n)}$, so $A \in \mathrm{E}$. For the length $n$ the set $A$ is the function $f_{w_n}$, so each circuit has more than $S$ gates. The number of gates is an integer above $S$, so it is above $2^n / (2n)$.
:::

::: solution exr:ckts-formula-depth
*Leaves.* Delete gates that do not lead to the output. The other gates have $2s$ places for nodes, and $s - 1$ of them hold gates. So the formula is a tree with at most $s + 1$ leaves, which are inputs or constants. We replace a gate with a constant node by a constant or by its other node or the negation of it. A negation goes into the type of the next gate. So after this the formula has no constants, all its gates depend on both nodes, and perhaps the output is negated at the end. If the function is constant, depth $0$ is enough.

*Claim.* A formula of this kind with $L \leq (3/2)^j$ leaves has a circuit of depth at most $2j$, up to a negation of the output. For $L = 1$ the formula is a variable, and depth $0$ is enough. Let $L \geq 2$, so $j \geq 1$. Go down from the output, always to the node with more leaves, until a node $G$ has at most $\frac23 L$ leaves. The node before had more than $\frac23 L$, so $G$ has at least half of this, more than $\frac13 L$. Let $F_1$ and $F_0$ be the formulas in which $G$ is replaced by $1$ and by $0$, without constants. They have fewer than $\frac23 L$ leaves. The function is
$$ (G \wedge F_1) \vee (\neg G \wedge F_0) . $$
By induction $G$, $F_1$ and $F_0$ have circuits of depth at most $2(j - 1)$, up to negations, and the next gates contain the negations. So the depth is at most $2(j-1) + 2 = 2j$.

With $L \leq s + 1$ we take $j = \lceil \log_{3/2} (s + 1) \rceil$, and a last negation adds at most $1$.
:::

::: solution exr:ckts-monotone-cvp
$\mathrm{MCVP} \in \mathrm{P}$, since a machine evaluates the circuit. For the hardness we reduce $\mathrm{CVP}$ to it (@thm:ckts-cvp, @prop:spcx-log-composition). Let $\langle C, x \rangle$ be given. The new circuit has for each node $u$ of $C$ two nodes $u^+$ and $u^-$ with the values of $u$ and $\neg u$. For the input $x_i$ these are two inputs, and the new input word is $x$ followed by the word of all negated letters. For a constant they are the two constants.

For a gate $u = o(v, w)$ write $v^1 = v^+$ and $v^0 = v^-$. Then $u^+$ is the disjunction of the terms $v^a \wedge w^b$ over all $(a, b)$ with $o(a, b) = 1$, and $u^-$ is the same with $o(a, b) = 0$. We use four gates $\wedge$ and three gates $\vee$ for each, and we fill places that are not needed with the constant $0$. So each gate becomes a block of $14$ gates, and the numbers of the new nodes are explicit. The machine needs only a few counters, so the reduction works in logarithmic space. The output is $u^+$ for the output $u$ of $C$. All words that are not of the form $\langle C, x \rangle$ go to one fixed word outside of $\mathrm{MCVP}$.
:::

::: solution exr:ckts-bpp-advice
Fix $n$ and $a = a_n$. For the inputs $\langle x, a \rangle$ with $|x| = n$ run $M$ for $k = 18(n + 1)$ times with new coins and take the majority. As in the proof of @thm:bppr-amplification, with the advantage $\frac16$, the majority is wrong for a fixed $x$ with probability at most $e^{-2k/36} = e^{-(n + 1)} < 2^{-n}$. By the union bound there is a word $r_n$ for all coins of the $k$ runs that gives the right answer for all $2^n$ words $x$ of length $n$. Take the pair $\langle a_n, r_n \rangle$ as the advice. Its length is polynomial, and a deterministic machine makes the $k$ runs with the coins $r_n$. So $A \in \mathrm{P/poly}$ by @thm:ckts-advice. The error on pairs $\langle x, a \rangle$ with another word $a$ plays no part.
:::

::: solution exr:ckts-conp-advice
Let $A \in \Pi_3^p$, so $x \in A \iff \forall u \, \exists v \; \langle x, uv \rangle \in K$ for a set $K \in \mathrm{coNP}$, with words $u, v$ of polynomial length. By the hypothesis there are $D \in \mathrm{P}$, a polynomial $q$ and words $a_m$ such that $s \in K \iff \exists t \; \langle s, \langle a_{|s|}, t \rangle \rangle \in D$. Here $t$ has a fixed length that is polynomial in $|s|$, and we may assume $|a_m| = q(m)$. Let $m$ be the length of the words $\langle x, uv \rangle$ for the given $x$.

Call a word $a$ of length $q(m)$ *correct* if for all $s$ of length $m$: $s \in K$ exactly if $\exists t \; \langle s, \langle a, t \rangle \rangle \in D$. This says: for all $s$, ($s \notin K$ or $\exists t \dots$) and ($s \in K$ or $\neg \exists t \dots$). The first bracket has the form $\exists$, the second one the form $\forall$. So "$a$ is correct" has the form $\forall \exists$. Therefore
$$ x \in A \iff \exists a \, \bigl[ a \text{ is correct, and } \forall u \, \exists v \, \exists t \; \langle \langle x, uv \rangle, \langle a, t \rangle \rangle \in D \bigr] . $$
Both parts in the bracket have the form $\forall \exists$, so $A \in \Sigma_3^p$. So $\Pi_3^p \subseteq \Sigma_3^p$, and $\mathrm{PH} = \Sigma_3^p$ by @thm:phie-collapse.
:::

::: solution exr:ckts-pspace
Let $A \in \mathrm{PSPACE}$. A machine with one tape decides $A$ in polynomial space: one cell holds the symbols of all tapes and marks for the heads. So it stays in the cells $|j| \leq r(n)$ and halts within $t = 2^{r(n)}$ steps, for a polynomial $r$. Use the proof of @thm:ckts-meyer with these cells only. The set $B$ of the bits of all $R(i, j)$ is now in $\mathrm{PSPACE}$, because a machine runs $i$ steps with a counter of $r(n) + 1$ digits. By the hypothesis, circuits of polynomial size decide $B$. The formula in the proof of @thm:ckts-meyer has the form $\exists \forall$, so $A \in \Sigma_2^p$. The inclusion $\Sigma_2^p \subseteq \mathrm{PSPACE}$ is @exr:phie-ph-pspace.
:::

::: solution exr:ckts-nc-closed
Let $f$ be the reduction, and let $|f(x)| \leq r = n^k + k$ for $|x| = n$. Consider the sets of all words $x \, 1^h \, 0^{r - h} \, 1$ with $h \leq r$ such that the letter $h$ of $f(x)$ exists and is $1$, or such that $|f(x)| = h$. A machine finds $n$ from the length, computes $f(x)$ and counts, so both sets are in $\mathrm{L} \subseteq \mathrm{NC}^2$ (@thm:ckts-nl-nc). If we fix all letters but $x$, we get for each $h \leq r$ circuits of depth $O((\log n)^2)$ for the letter $h$ of $f(x)$ and for the test $|f(x)| = h$.

Let $C_h$ be the circuit for $B$ and the length $h$. It has depth $O((\log r)^i) = O((\log n)^i)$. The circuit for $A$ is
$$ \bigvee_{h = 0}^{r} \bigl( |f(x)| = h \, \wedge \, C_h(\text{the letters } 1, \dots, h \text{ of } f(x)) \bigr) , $$
with a balanced tree for the disjunction. The depth is $O((\log n)^2 + (\log n)^i + \log n)$. All parts are log-space uniform, so $A \in \mathrm{NC}^{\max(i, 2)}$.
:::

::: solution exr:ckts-matrix-product
An entry of the product of two matrices is $\bigoplus_{k=1}^n a_{ik} b_{kj}$. This is one layer of $n$ gates $\wedge$ and a balanced tree of $n - 1$ gates $\oplus$, so the depth is $1 + \lceil \log n \rceil$ and the size of a product is $n^2 (2n - 1)$. The product of matrices is associative. So a balanced tree with $n - 1$ products and $\lceil \log n \rceil$ layers computes the product of all $n$ matrices. The depth is $\lceil \log n \rceil (1 + \lceil \log n \rceil)$, and the size is $(n - 1) n^2 (2n - 1)$.
:::

::: solution exr:ckts-a-four
(a) There are three ways to divide $\{1, 2, 3, 4\}$ into two pairs: $12|34$, $13|24$ and $14|23$. Each $p \in A_4$ permutes these three objects. Call this permutation $h(p)$. Then $h(pq) = h(p) h(q)$. The group $A_4$ consists of $e$, the three products of two disjoint exchanges, and the eight 3-cycles. The first four keep each division, so $h(p) = e$. A 3-cycle permutes the three divisions in a cycle. So all values of $h$ are the identity or one of the two rotations of three objects, and these commute. So $h(p \, q \, p^{-1} q^{-1}) = e$, and $p \, q \, p^{-1} q^{-1}$ is one of the first four.

(b) Let $X$ be such a set. Each element of $X$ is a commutator, so by (a) it is a product of two disjoint exchanges. These products commute with each other. So each commutator of elements of $X$ is $e$, but $e \notin X$. So $X$ is empty.
:::

::: solution exr:ckts-log-advice
Let $\varphi$ be a formula with $m$ variables. For all $u$ with $|u| \leq m$ the word $w_u = \langle \varphi, u \, 1 \, 0^{m - |u|} \rangle$ has the same length $N = 2 |\varphi| + m + 3$. So one advice word $a_N$ is right for all these questions.

A machine tries all words $a$ with $|a| \leq c \log N + c$. There are fewer than $2^{c+1} N^c$ of them. For each $a$ it makes the search of @thm:ckts-karp-lipton: start with the empty word $u$, and add $m$ times the letter $1$ if $\langle w_{u1}, a \rangle \in D$, and the letter $0$ otherwise. Then it tests if the word $u$ of length $m$ satisfies $\varphi$. It accepts if this is so for at least one $a$.

If the machine accepts, it has seen a satisfying assignment. If $\varphi$ is satisfiable, then the search with $a = a_N$ finds one. The time is polynomial. So $\mathrm{SAT} \in \mathrm{P}$ and $\mathrm{P} = \mathrm{NP}$. The machine does not know which $a$ is right, but a wrong $a$ cannot deceive it.
:::

::: solution exr:ckts-kannan-both
(a) In the first case of the proof, $A = \mathrm{SAT} \in \mathrm{NP}$, and $\mathrm{NP} = \Sigma_1^p \subseteq \Sigma_2^p \cap \Pi_2^p$ by Part 2 of @prop:phie-rules. In the second case, $\mathrm{PH} = \Sigma_2^p$. The class $\mathrm{PH}$ is closed under complements, so $\Pi_2^p = \Sigma_2^p$ too, and $L_k$ is in both.

(b) Suppose that $\mathrm{P} = \mathrm{NP}$. Then $\Sigma_2^p = \mathrm{PH} = \mathrm{P}$ by @exr:phie-p-np. So the set $A$ of @thm:ckts-kannan for this $k$ is in $\mathrm{P}$. But no circuits with at most $c \, n^k + c$ gates decide it, for any $c$. This contradicts the hypothesis.
:::

::: solution exr:ckts-two-ones
For $n = 2$ the function is $x_1 \wedge x_2$ and needs $1$ gate. Let $n \geq 3$, and let the claim hold for $n - 1$. Take a circuit for $T_n$ with the least number of gates. Each gate depends on both of its nodes, leads to the output, and has no constant as a node, because otherwise we could remove a gate. In the first gate $g$ both nodes are inputs, $x_i$ and $x_j$ with $i \neq j$.

*One of the two is used again.* Suppose that $x_i$ and $x_j$ are nodes of $g$ only. Then the circuit depends on $(x_i, x_j)$ only through the one bit $g(x_i, x_j)$. So the four choices of $(x_i, x_j)$ leave at most two different functions of the other $n - 2 \geq 1$ variables. But for $T_n$ they leave three: with $00$ we get "at least two ones", with $01$ "at least one", and with $11$ the constant $1$. This is a contradiction. So let $x_i$ be a node of $g$ and of another gate $h$.

*Two gates disappear.* Put $x_i = 0$. The circuit now computes $T_{n-1}$ of the other variables. The gates $g$ and $h$ have a constant node, so each is a constant, or its other node, or the negation of it. We remove both. A copy is replaced by the node itself, and a negation goes into the types of the gates that use it. The only problem is a negation at the output, if $h$ was the output gate. Then the output is $\neg u$ for a node $u$. The node $u$ is a gate, since $T_{n-1}$ is not the negation of a variable. No other gate that leads to the output uses $u$, so we may change the type of $u$ to its negation.

So $T_{n-1}$ has a circuit with two gates fewer. By the induction hypothesis the circuit for $T_n$ has at least $2 + 2(n - 1) - 3 = 2n - 3$ gates.
:::

::: solution exr:ckts-compute
(a) No. With all $16$ types, `Formulas` gives the same number as `Least` for each of the $256$ functions.

(b) With the other $14$ types the counts are:

| Gates | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Functions | $5$ | $27$ | $64$ | $30$ | $80$ | $32$ | $0$ | $16$ | $0$ | $2$ |

The parity and its negation are the two functions that need $9$ gates. If values may be used more than once, $6$ gates of these types are enough, three for each $\oplus$.
:::

::: solution exr:ckts-lean
The functions with a description are the image of `eval`, so there are at most $|D|$ of them. Together with the others they are all $2^{2^n}$ functions.

```lean
import Mathlib.Data.Fintype.BigOperators

open Finset Classical in
theorem half_hard {n : ℕ} {D : Type*} [Fintype D]
    (eval : D → (Fin n → Bool) → Bool) (h : 2 * Fintype.card D < 2 ^ 2 ^ n) :
    2 ^ 2 ^ n < 2 * #{f : (Fin n → Bool) → Bool | ∀ d, eval d ≠ f} := by
  have hall : Fintype.card ((Fin n → Bool) → Bool) = 2 ^ 2 ^ n := by simp
  have hsplit := card_filter_add_card_filter_not
    (s := (univ : Finset ((Fin n → Bool) → Bool))) (fun f => ∃ d, eval d = f)
  have hle : #{f : (Fin n → Bool) → Bool | ∃ d, eval d = f} ≤ Fintype.card D := by
    have : ({f : (Fin n → Bool) → Bool | ∃ d, eval d = f} : Finset _) = univ.image eval := by
      ext f; simp
    rw [this]
    exact card_image_le
  rw [card_univ, hall] at hsplit
  simp only [not_exists] at hsplit
  simp only [ne_eq]
  omega
```

For @thm:ckts-shannon take for $D$ the lists of $S$ gates that @eq:ckts-count counts.
:::
