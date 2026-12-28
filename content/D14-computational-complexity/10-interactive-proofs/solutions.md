---
title: Solutions
---

## Check yourself

::: answer chk:ipsp-opening
1. The message is $G_0$ or $G_1$ itself. The graphs are different as sets of edges, so I compare the message with both and always know the coin. You accept a false claim.
2. The step "comes from the first graph and from the second with the same probability". Each graph now leads to one message only, and if the two messages differ, I know the coin.
3. Two. Each new order of the names gives the complete graph again, and also the graph without edges.
:::

::: answer chk:ipsp-protocols
1. In Part 1 there is one function $P$, and it takes $x$ as an argument. It is a function and not a machine. The definition speaks only of probabilities, and the verifier gets the answers as messages.
2. The bound for run $i$ holds for all fixed values of the coins of the earlier runs. For fixed coins the prover is one of the provers in Part 2 of @def:ipsp-class, whether it knows these coins or not.
3. The question $0$ comes from $00$ only and gives $1$. The question $2$ comes from $11$ only and gives $1$. The question $1$ comes from $01$ and $10$, and one of the two is right. The value is $\frac34$ again.
:::

::: answer chk:ipsp-non-isomorphism
1. The permutation $\pi$ acts on the vertices of both graphs, and in the proof of soundness $\pi \circ \sigma$ has to be a permutation of the same set.
2. Yes. The two pairs $(b, \pi)$ are independent. For given messages $H_1, H_2$ the four values of the two coins still have probability $\frac14$ each. So an answer to both is right with probability $\frac14$.
3. $H$ is still independent of $b$. The prover always says $1$ and is right with probability $\frac34$. No other answer is better.
:::

::: answer chk:ipsp-public-coins
1. Vote $i$ can be "yes" only if a good word for $r_i$ exists, and this depends only on $r_i$. Merlin cannot use $r_2$ to find a good word for $r_1$.
2. The union bound. With error $\frac13$ it gives $\frac13 \cdot 2^q$, which is not less than $1$ for $q \geq 2$.
3. With empty messages the order is A MA MA M, or AMAMAM. The exchange of the messages $2$ and $3$ gives AMAM, where the first message of Merlin contains his first message of the game and the $l$ copies of his second.
:::

::: answer chk:ipsp-set-size
1. Arthur can compute $\sigma(H)$ and compare it with $H$. He knows no fast way to find a bijection from $G_i$ to $H$, so Merlin sends it.
2. $2^2 < 5 \leq 2^3$, so $k = 4$ and $p = \frac{5}{16}$. The bounds are $\frac{15}{64}$ and $\frac{5}{32}$.
3. In the second step. @thm:ipsp-babai-moran is about protocols with public coins, so the protocol for $\mathrm{GNI}$ from @cor:ipsp-gni-am is needed there, and not the one of @thm:ipsp-gni.
:::

::: answer chk:ipsp-sum-check
1. At the points with $2 + x - x^2 = 53$. Modulo $101$ these are $46$ and $56$. The constant has the values $53 + 53 = 106 = 5$, so it passes the first check.
2. A polynomial with more coefficients can agree with the true one at more points. A polynomial of degree $p - 1$ can have any given values at all points of $\mathbb{F}_p$.
3. The first one, since $105 > 2^3$. Without this step the claim $4 + 101$ would pass modulo $101$, but not modulo another prime.
:::

::: answer chk:ipsp-shamir
1. The value of the row is $0$ or $1$ in the integers and in each field $\mathbb{F}_p$. A false claim says $1$ in the place of $0$, and these differ modulo each prime. A wrong count can be right modulo some primes.
2. The values at $0$ and $1$ are $1$ and $1$, so $\Lambda_x$ gives the constant $1$. At $x = 2$ the value was $1 - 2 + 4 = 3$, and now it is $1$.
3. The row is $\forall_x \Lambda_x \exists_y \Lambda_x \Lambda_y$. The point for $x$ is chosen in round 1 and changes in the rounds 2 and 4.
:::

::: answer chk:ipsp-consequences
1. If Merlin sees the coins, he can choose for each coin word a circuit that makes $V$ accept. Then the circuits for different coins are different provers, and the bound for one prover does not apply.
2. In the last step. The conversations with the two oracles are compared for the same answers of the prover. If the prover changed, the questions could change too.
3. Yes. $\overline{L_A} \in \mathrm{NP}^A$ (add the words that are not of the form $1^n$), and @prop:ipsp-deterministic holds with an oracle.
:::

::: answer chk:ipsp-many-provers
1. The verifier can ignore all provers but one.
2. That at least one of them did not follow the common function for this question. So a verifier rejects then.
3. $12 + 4 = 16$, one for each copy of the path and one for each copy of the star.
:::

::: answer chk:ipsp-link-zero-knowledge
1. It chooses $b$ and $\pi$ and computes $H = \pi(G_b)$. For a member the answer of the honest prover is $b$, so it writes $b$ as the answer.
2. The prover makes $H$ from the graph that the coin selects, with a random permutation that it knows. Then it can always show the bijection, also for two graphs that are not isomorphic.
:::

## Exercises

::: solution exr:ipsp-three-graphs
As in @thm:ipsp-gni, $H$ has the same distribution for the indices of isomorphic graphs.

If exactly two graphs are isomorphic, then the prover sees if $H$ belongs to the third. This happens with probability $\frac13$, and the answer is right. Otherwise both other indices are equally likely, and the answer is right with probability $\frac12$. Together $\frac13 + \frac23 \cdot \frac12 = \frac23$. If all three are isomorphic, the chance is $\frac13$.

So the error of one run is $\frac23$. With new coins in each run, $t$ runs have the error $\bigl( \frac23 \bigr)^t$. This is $\frac49$ for $t = 2$ and $\frac{8}{27} < \frac13$ for $t = 3$. Three runs are enough.
:::

::: solution exr:ipsp-few-coins
Merlin sends a certificate $y$, filled up to a length $q(n)$, and Arthur checks it and ignores $r$. For $x \in A$ the right $y$ is accepted with probability $1$, and for $x \notin A$ each $y$ with probability $0$.

For the second part let $k = \lfloor c \log n \rfloor$. There are $2^k \leq n^c$ words $u \in \{0, 1\}^k$. For given $y$, a deterministic machine runs the test for all $u$, followed by zeros, and counts how many are accepted. The share of these $u$ is exactly the probability over $r$. So $y$ is a certificate: accept if the share is at least $\frac23$. This takes $n^c$ runs of polynomial time.
:::

::: solution exr:ipsp-product
By @prop:ipsp-repeat there are verifiers $V_A$ and $V_B$ with error at most $\frac18$. The new verifier runs $V_A$ and then $V_B$ with new coins, and it writes the name of the verifier in front of each question. The honest prover plays both honest provers, one after the other.

*Intersection.* Accept if both accept. For $x \in A \cap B$ one of the two rejects with probability at most $\frac18 + \frac18 = \frac14$. For $x \notin A$ the run of $V_A$ accepts with probability at most $\frac18$. For $x \notin B$ fix the coins of $V_A$. Then the prover in the second run is a fixed function, and $V_B$ accepts with probability at most $\frac18$.

*Union.* Accept if at least one accepts. For $x \in A \cup B$ one of the runs accepts with probability at least $\frac78$. For $x \notin A \cup B$ each run accepts with probability at most $\frac18$, whatever happened before. So one of them accepts with probability at most $\frac14$.
:::

::: solution exr:ipsp-clause
By the second form of the rule for $\lor$, the clause is false only if all its literals are false:
$$ 1 - (1 - x_1) \, x_2 \, (1 - x_3) = 1 - x_2 + x_1 x_2 + x_2 x_3 - x_1 x_2 x_3 . $$
The sum over the cube is $8 - 1 = 7$: only the point $(0, 1, 0)$ makes the clause false. For $x_1 \lor x_1$ the rule gives $2x_1 - x_1^2$. This has the right values at $0$ and $1$, but degree $2$. So we remove repeated literals first.
:::

::: solution exr:ipsp-colours
Your friend holds one ball in each hand and shows them to you. Behind the back he tosses a coin and exchanges the balls or not, and shows them again. You say if they have been exchanged. After $20$ rounds with new coins he believes you if all answers were right. If the balls were equal, the picture that you see would not depend on the coin, so each answer would be right with probability $\frac12$, and $2^{-20} < 10^{-6}$.

The two balls are the two graphs, and the coin is the coin. The permutation corresponds to the fact that the hands show no other trace of the exchange. At the end your friend knows that the balls differ. He does not know which of them is red, and he cannot convince a third person.
:::

::: solution exr:ipsp-one-sided
(a) By @prop:ipsp-in-pspace the set is in $\mathrm{PSPACE}$, and by @thm:ipsp-shamir it has a protocol with completeness $1$.

(b) A certificate for $x$ is a coin word $r$ with a list of answers such that $V$ accepts with these coins and answers. A deterministic machine checks it in polynomial time. For $x \in A$ there is such a certificate, because the probability $\frac23$ is not $0$. For $x \notin A$ there is none. Suppose that $r$ and $a_1, \dots, a_j$ were one. The prover that always gives $a_i$ as its answer number $i$ would make $V$ accept for the coin word $r$, so with a positive probability.
:::

::: solution exr:ipsp-gap
Each set in $\mathrm{MA}$ is in the new class, with $a = \frac13$ and $s = 3$. For the converse Merlin sends one $y$. Arthur tests it with $t = 4 s(n)^2$ independent words $r_1, \dots, r_t$ and accepts if the share of accepting tests is at least $a(n) + \frac{1}{2s(n)}$. The share has the mean of one test. If the result is wrong, the share is on the wrong side of its mean by at least $\frac{1}{2s(n)}$. By @thm:hoeffding this has probability at most
$$ e^{-2t / (4 s(n)^2)} = e^{-2} = 0.135\ldots < \frac13 . $$
The number $t$ is a polynomial, and $a(n)$ is computed in polynomial time.
:::

::: solution exr:ipsp-conp-am
By @thm:ipsp-babai-moran with $k = 100$ this set is in $\mathrm{AM}$. It is complete for $\mathrm{coNP}$: for $B \in \mathrm{coNP}$ a reduction of $\overline{B}$ to $\mathrm{3SAT}$ takes the words of $B$ to formulas without a satisfying assignment. Arthur can compute the reduction first, so $\mathrm{coNP} \subseteq \mathrm{AM}$. The second and the third step of the proof of @thm:ipsp-gi-not-complete use only this. They give $\Sigma_2^p \subseteq \mathrm{AM} \subseteq \Pi_2^p$ and $\mathrm{PH} = \Sigma_2^p$.

The sum-check protocol for a formula with $n$ variables has $n$ rounds. For $n > 50$ it has more than $100$ messages, and no constant bounds them.
:::

::: solution exr:ipsp-triangles
For words $u, v$ of length $l$ let $a(u, v)$ be $1$ if $uv$ is an edge and $0$ otherwise. For $u \in \{0, 1\}^l$ let $\chi_u(x) = \prod_{i} \bigl( u_i x_i + (1 - u_i)(1 - x_i) \bigr)$. This has the value $1$ at $x = u$ and $0$ at the other words. The polynomial
$$ f(x, y) = \sum_{u, v} a(u, v) \, \chi_u(x) \, \chi_v(y) $$
has degree at most $1$ in each variable, and $f = a$ on words. Put $g(x, y, z) = f(x, y) f(y, z) f(x, z)$. Each variable occurs in two of the factors, so the degree is at most $2$. The sum over $\{0, 1\}^{3l}$ counts the lists $(x, y, z)$ of three vertices that form a triangle. Each triangle is counted $6$ times.

The sum is at most $n^3$. Take the smallest prime $p > \max(n^3, 36l)$. The prover sends the sum $c$, and the verifier rejects if $c > n^3$ or if $6$ does not divide $c$. So a false claim is false modulo $p$ too. By @thm:ipsp-sum-check the error is at most $2 \cdot \frac{3l \cdot 2}{p} \leq \frac13$, with the factor $2$ for points from coins.

The prover sends each polynomial by its values at three points, and for this it adds up at most $\frac32 n^3$ values of $g$ for each message. The verifier needs $g$ at one point $(r, r', r'')$. It computes the $3n$ numbers $\chi_u(r)$, $\chi_u(r')$, $\chi_u(r'')$ with $O(nl)$ operations, and then three sums over the $n^2$ pairs $u, v$.
:::

::: solution exr:ipsp-three-values
In round $i$ the verifier checks $\tilde{s}_i(0) + \tilde{s}_i(1) + \tilde{s}_i(2) = c_{i-1}$. The rest is the same. The proof of soundness uses only two facts: a false claim that passes the check has $\tilde{s}_i \neq s_i$, and such polynomials agree at no more than $d$ points. So the error is again at most $\frac{nd}{p}$.

The number of the points with $g(x) = 1$ is the sum, taken in the integers, and it is at most $3^n$. For $p > 3^n$ a claim $c \leq 3^n$ is right if it is right modulo $p$. For a smaller $p$ one uses several primes whose product is more than $3^n$, as in @thm:ipsp-sharp-sat.
:::

::: solution exr:ipsp-prover-power
The first answer is the number of satisfying assignments, a value of a function in $\mathrm{\#P}$. The other answers are polynomials $s_i$ modulo a prime $p \leq 128 N^3$, given by $d + 1$ values at the points $X = 0, \dots, d$ (with $d < p$). From these values a machine computes the coefficients in polynomial time.

So consider $s_i(X)$ for fixed $p$, $r_1, \dots, r_{i-1}$ and $X$. For a word $w$ of values for $x_{i+1}, \dots, x_n$ and for clause $j$ let $v_j(w) \in \{0, \dots, p - 1\}$ be the residue of the polynomial of clause $j$ at the point $(r_1, \dots, r_{i-1}, X, w)$. The integer
$$ T = \sum_{w} \prod_{j=1}^{m} v_j(w) $$
has the residue $s_i(X)$ modulo $p$. It counts all lists $(w, e_1, \dots, e_m)$ of integers with $0 \leq e_j < v_j(w)$ for all $j$. Such a list has polynomial length and is checked in polynomial time. So $T$ is a value of a function in $\mathrm{\#P}$, whose input contains $\varphi$, $p$, $X$ and the points. The machine asks for $T$ and reduces it modulo $p$. All in all it asks two functions in $\mathrm{\#P}$. One function with an extra bit in its input that selects one of them is also in $\mathrm{\#P}$.
:::

::: solution exr:ipsp-degree
(a) The polynomial $x_1$ does not contain $x_n$, so $\forall_n x_1 = x_1 \cdot x_1 = x_1^2$. Each operator squares again. After $n - 1$ operators the result is $x_1^{2^{n-1}}$.

(b) $\forall_n x_1 = x_1^2$ and $\Lambda_1 x_1^2 = (1 - x_1) \cdot 0 + x_1 \cdot 1 = x_1$. So after each pair $\Lambda_1 \forall_i$ the result is $x_1$ again.

(c) In the round for $x_1$ the polynomial can have degree $2^{n-1} \geq p$. The bound for the probability that two different polynomials agree at a random point is then $\frac{2^{n-1}}{p} \geq 1$. In fact, two different polynomials can agree at all points of $\mathbb{F}_p$, such as $x^p$ and $x$. The prover would also have to send $2^{n-1} + 1$ coefficients.
:::

::: solution exr:ipsp-np-bpp
Let a nondeterministic machine $N$ with the oracle $B \in \mathrm{BPP}$ decide $A$ in time $t = t(n)$, where $t(n) \geq 1$ is a polynomial. So $N$ makes at most $t$ choices and asks at most $t$ questions, each with at most $t$ letters. Let $M$ be a machine with coins for $B$ with error at most $\frac13$.

Merlin sends the choices $y$ of $N$. Arthur follows $N$ on $x$ along this path. He answers each question to $B$ by himself: he runs $M$ for $18 \, (1 + \lceil \log 3t \rceil)$ times with new coins and takes the majority. By @thm:hoeffding, with the advantage $\frac16$, one answer is wrong with probability at most $e^{-\lceil \log 3t \rceil - 1} \leq \frac{1}{3t}$. He accepts if this path accepts.

For fixed $y$ consider the run of $N$ along $y$ with the true answers of $B$. Its questions are fixed. If Arthur's answers to these at most $t$ questions are all right, he follows this run. So he differs from it with probability at most $\frac13$. For $x \in A$ some $y$ leads to acceptance with the oracle $B$, and Arthur accepts it with probability at least $\frac23$. For $x \notin A$ no $y$ does, and he accepts each $y$ with probability at most $\frac13$. All coins can be tossed after Merlin's message.
:::

::: solution exr:ipsp-perfect
Let $A \in \mathrm{MA}$ with $p = p(n) \geq 1$ coins. Take $120p$ votes for the same $y$. This needs $m = 120p^2$ coins, and as in @lem:ipsp-votes the error is at most $e^{-2 \cdot 120p / 36} = e^{-20p/3}$. We claim
$$ e^{-20p/3} \leq \frac{1}{360 p^2} = \frac{1}{3m} . $$
For $p = 1$ this is $0.0012\ldots \leq 0.0027\ldots$. From $p$ to $p + 1$ the product $360 p^2 e^{-20p/3}$ changes by a factor of at most $4 e^{-20/3} < 1$.

For given $x$ and $y$ let $S_y \subseteq \{0, 1\}^m$ be the set of the coin words with which $y$ is accepted. In the new protocol Merlin sends $y$ and words $u_1, \dots, u_m$ of length $m$. Arthur chooses $r \in \{0, 1\}^m$ and accepts if $r \oplus u_i \in S_y$ for some $i$.

*Members.* Take the best $y$. A coin word is outside $S_y$ with probability at most $\frac{1}{3m} < \frac1m$. By the first computation in the proof of @thm:bppr-sigma-two some $u_1, \dots, u_m$ have the property that each $r$ has an $i$ with $r \oplus u_i \in S_y$. So Arthur accepts with probability $1$.

*Non-members.* For each $y$ and all $u_1, \dots, u_m$, each word $r \oplus u_i$ is uniform and is in $S_y$ with probability at most $\frac{1}{3m}$. The union bound gives at most $m \cdot \frac{1}{3m} = \frac13$.

*The level.* Now $x \in A$ if and only if there are $y, u_1, \dots, u_m$ such that Arthur accepts for all $r$. For non-members at least two thirds of the $r$ are counterexamples. The check is in polynomial time. After all blocks get the same length, this is the form of $\Sigma_2^p$ in @def:phie-hierarchy.
:::

::: solution exr:ipsp-no-toda
Each set in $\mathrm{PH}$ is in $\Sigma_k^p$ for some $k \geq 1$.

(a) By @thm:phie-sigma-sat a reduction takes $x$ to a quantified formula $\Phi$ with $k$ blocks, which is true if and only if $x \in A$. Its matrix $\varphi$ is a conjunction of clauses or a disjunction of terms. Remove repeated literals, clauses that are always true, and terms that are never true. If $\varphi$ is a conjunction of $m$ clauses, then $\hat\varphi$ has degree at most $m$ in each variable. If it is a disjunction of $m$ terms with the polynomials $t_1, \dots, t_m$, put $\hat\varphi = 1 - (1 - t_1) \cdots (1 - t_m)$, again of degree at most $m$. The verifier can compute $\hat\varphi$ at a point. With the prime of @thm:ipsp-shamir, the protocol of @lem:ipsp-shen proves that $\Phi$ is true. The proof never uses that $k$ is a constant, but a constant $k$ is all that we need. Neither a machine in polynomial space nor its configurations occur.

(b) Use @thm:shrp-ph-parity with $a = 3$. It gives $B \in \mathrm{\oplus P}$ and a polynomial $r$. By @def:shrp-parity there is a function $f \in \mathrm{\#P}$ with $z \in B$ if and only if $f(z)$ is odd. The verifier chooses $w \in \{0, 1\}^{r(|x|)}$ at random, sends it, and computes a 3-CNF $\varphi$ with exactly $f(\langle x, w \rangle)$ satisfying assignments (@thm:shrp-sharp-sat). The prover sends this number and proves it with the protocol of @thm:ipsp-sharp-sat, two times one after the other. The verifier accepts if both proofs are accepted and the number is odd.

The word $w$ is bad, which means that $x \in A \iff \langle x, w \rangle \in B$ fails, with probability at most $\frac18$. For $x \in A$ the honest prover succeeds for each good $w$, so with probability at least $\frac78$. For $x \notin A$ and a good $w$ the true number is even. So the prover has to prove a wrong number, and this succeeds with probability at most $\frac19$. Together the error is at most $\frac18 + \frac19 < \frac13$.
:::

::: solution exr:ipsp-upper
*Part 1.* The prover answers with an element $y \in S$ that has $h(y) = h(r)$. If $r$ is the only one, the answer is right. For $y \neq r$ the equation $h(y) = h(r)$ says $a_i \cdot (y + r) = 0$ for all $i \leq k$. The word $y + r$ has a letter $1$, so each $a_i$ fulfils this with probability $\frac12$, and together this gives $2^{-k}$. The map $h$ is independent of $r$. By the union bound another such $y$ exists with probability at most $\frac{|S| - 1}{2^k} < \frac{K}{4K} = \frac14$.

*Part 2.* Fix $h$. The prover's answer is a function of $h$ and $z = h(r)$. There are at most $2^k$ values $z$, so there are at most $2^k$ different answers. The verifier accepts only if $r$ is one of them. Since $r$ is uniform in $S$ and independent of $h$, this has probability at most $\frac{2^k}{|S|}$, for each $h$. By the choice of $k$ we have $2^k < 8K$. For $|S| \geq 32K$ the probability is less than $\frac{8K}{32K} = \frac14$. So the protocol tells $|S| \leq K$ from $|S| \geq 32K$, with errors at most $\frac14$.

*Part 3.* It answers $r$ and is always right, for each $S$. So here the secret is necessary for the proof. The verifier also must not take $r$ from the prover.
:::

::: solution exr:ipsp-liar
(a) The liar wins $3889$ times. The test `TestLiar` in `examples/D14/interactive` repeats this.

(b) Let the claim before a round with degree $d$ be false. It becomes true with probability at most $\frac{d}{101}$, as in the proof of @thm:ipsp-sum-check. So all three rounds leave it false with probability at least $\frac{99}{101} \cdot \frac{100}{101} \cdot \frac{100}{101}$. A liar can reach these bounds. In each round it adds to the true polynomial a multiple of $e(X) = (X - z_1) \cdots (X - z_d)$ with different $z_i$ and $e(0) + e(1) \neq 0$, with the factor that repairs the check. For $d = 2$ take $z = 0$ and $2$, and for $d = 1$ take $z = 0$. After a true claim it is honest. So the largest probability is
$$ 1 - \frac{99 \cdot 100 \cdot 100}{101^3} = \frac{40\,301}{1\,030\,301} = 0.0391\ldots . $$
The program finds $0.0389$. It chooses its zeros at random, and sometimes two of them are equal.

(c) We need $p \geq 4000$. The number $4000$ is not prime, and $4001$ is prime: it has no prime divisor up to $61$, and $67^2 > 4001$. So $p = 4001$.
:::

::: solution exr:ipsp-lean
The difference $t - s$ is not zero, because equal polynomials have equal sums. Each point at which they agree is a root of $t - s$, and a nonzero polynomial has no more roots than its degree.

```lean
import Mathlib.Algebra.Polynomial.Roots

open Polynomial

theorem one_round {F : Type*} [Field F] [Fintype F] [DecidableEq F] (s t : F[X]) (d : ℕ)
    (hs : s.natDegree ≤ d) (ht : t.natDegree ≤ d)
    (h : t.eval 0 + t.eval 1 ≠ s.eval 0 + s.eval 1) :
    (Finset.univ.filter fun r => t.eval r = s.eval r).card ≤ d := by
  have hne : t - s ≠ 0 := fun h0 => h (by rw [sub_eq_zero.1 h0])
  calc (Finset.univ.filter fun r => t.eval r = s.eval r).card
      ≤ (t - s).roots.toFinset.card := Finset.card_le_card fun r hr => by
        simpa [hne, sub_eq_zero] using hr
    _ ≤ (t - s).roots.card := Multiset.toFinset_card_le _
    _ ≤ (t - s).natDegree := card_roots' _
    _ ≤ d := (natDegree_sub_le t s).trans (max_le ht hs)
```
:::
