---
title: Solutions
---

## Check yourself

::: answer chk:phie-opening
1. Question 1 is in $\mathrm{NP}$, with "there is a set of $k$ vertices". Question 2 is in $\mathrm{coNP}$, with "for all sets of $k + 1$ vertices". Question 3 uses both quantifiers. It is in $\mathrm{NP}$ or in $\mathrm{coNP}$ only if $\mathrm{NP} = \mathrm{coNP}$, since it is complete for $\mathrm{DP}$ (@prop:phie-exact-independence, @pit:phie-dp).
2. A proof that no set of $4$ vertices is independent: each of the $\binom{6}{4} = 15$ sets of $4$ vertices contains an edge.
3. "There is an input $a$ such that $D(a) \neq C(a)$ for each circuit $D$ with fewer gates." One input must separate $C$ from all smaller circuits at once. If $C$ has at least $3$ gates, then $x_1 \wedge \neg x_1$ and $x_1 \vee \neg x_1$ have fewer gates, and one of them agrees with $C$ at $a$. So the statement is false for these $C$.
:::

::: answer chk:phie-levels
1. Let $n$ be the number of vertices, and let $y_1$ and $y_2$ be sets of vertices, written as words of $n$ letters. Then $\alpha(G) = k$ exactly if $\exists y_1 \, \forall y_2$: $y_1$ is an independent set with $k$ vertices, and $y_2$ is not an independent set with $k + 1$ vertices. By Part 1 of @prop:phie-rules with $\ell_i(x) = n$ the set is in $\Sigma_2^p$.
2. The matrix must find $\ell_i(x)$ to cut the words. Let $\ell(x) = 1$ if the machine with the code $\operatorname{bin}(|x|)$ halts on the empty word, and $\ell(x) = 0$ if not, and let $D$ be the set of the pairs $\langle x, 1 \rangle$. Then $\exists y \in \{0, 1\}^{\ell(x)} \, \langle x, y \rangle \in D$ holds exactly if $\ell(x) = 1$. This set is undecidable, so it is not in $\Sigma_1^p$.
3. Complements give $\Sigma_3^p \subseteq \Pi_3^p$. By @thm:phie-collapse, $\Sigma_j^p = \Pi_j^p = \Sigma_3^p = \mathrm{PH}$ for all $j \geq 3$, and so $\Delta_j^p = \mathrm{PH}$ for $j \geq 4$.
:::

::: answer chk:phie-complete
1. Yes. The last quantifier is $\exists$, so the formula must be in conjunctive normal form, and it is, with two clauses. For each $x$ the value $y = \neg x$ makes both clauses true, so the formula is true.
2. The last block, together with $Y_3$, since $k = 3$ is odd and the last quantifier is $\exists$.
3. Every set of $\mathrm{PH}$ lies in some $\Sigma_k^p$, and the proof needs this $k$ for $C$: Part 4 of @prop:phie-rules then puts all of $\mathrm{PH}$ into $\Sigma_k^p$. A set that is only hard for $\mathrm{PH}$, such as $\mathrm{TQBF}$, may lie outside $\mathrm{PH}$ and gives nothing.
:::

::: answer chk:phie-oracles
1. $7$ steps: $2$ for writing $01$, $1$ for the question, $3$ for writing $110$ and $1$ for the question. The query tape is blank after each question without extra steps.
2. For $k = 2$ the quantifiers of a no answer are at the places $2$ and $3$. So $w_1^j$ is in $Z_2$, which has $\forall$.
3. By Part 1 of @prop:phie-oracle-rules, $\mathrm{P}^A = \mathrm{P}^{\overline{A}}$, and $A \in \mathrm{NP}$ exactly if $\overline{A} \in \mathrm{coNP}$. So both unions run over the same classes $\mathrm{P}^A$.
:::

::: answer chk:phie-few-questions
1. Ask "is $\alpha(G) \geq k$?" and "is $\alpha(G) \geq k + 1$?" in parallel, and accept unless the answers are yes and no. The set is the complement of a set that is complete for $\mathrm{DP}$. So it is in $\mathrm{DP}$ exactly if $\mathrm{DP}$ is closed under complements. On 25 December 2026 nobody knows whether it is.
2. $\alpha(H) = 2a + b$ with $a \in \{3, 2\}$ and $b \in \{2, 1\}$ gives $8$, $7$, $6$ and $5$. Here $k = 7$, the case "$\varphi$ satisfiable, $\psi$ not".
3. With $s < t$, a certificate for $B_2$ may choose only some of the yes answers, and then the word $a$ has a wrong $0$. With $s > t$, no such indices exist. Only for $s = t$ is $a$ the word of the right answers.
:::

::: answer chk:phie-alternation
1. With $h = 3$ it checks $(1, 3, 2)$ and $(3, 5, 1)$. Both are right, since $11$ has two ones and $01$ has one. So the claim $(1, 5, 0)$ is accepted: $1101$ has three ones.
2. A universal choice sends each path into one of the two halves, and the path never returns. Savitch's procedure runs both calls one after the other on one machine. It must keep $C$, $D$, $E$ and $i$ of each level to continue after the first call.
3. Part 2 with $T(n) = n^k + 1$, which is time-constructible: $\mathrm{SPACE}(n^k + 1) \subseteq \mathrm{ATIME}((n^k + 1)^2) \subseteq \mathrm{AP}$.
:::

::: answer chk:phie-fortnow
1. The input head of $\mathrm{Sol}$ moves by one cell at a time. With the clauses for $x$ first, the clause $j < n$ needs the letter $x_{j+1}$, and $D$ keeps its own input head on that cell. At other places, $D$ would have to move its head far for one letter.
2. Then $ks \approx n^{0.9}$, but each part has $t/k \approx n^{1.9}$ steps. The condition $t \leq k^2 s$ of @lem:phie-cut fails. $Q$ needs time about $n^{1.9}$ on inputs of length $M \approx 2n$, and @lem:phie-solver gives time about $n^{2.28}$, which is more than $n^2$: no contradiction.
3. The time of the last machine is $n^{1.68}$ times a power of $\log n$, which is not $O(n^{1.68})$. The function $f$ must also be time-constructible with integer values and satisfy $f(n + 1) = o(g(n))$. Any exponent strictly between $1.68$ and $2$ works.
:::

::: answer chk:phie-two-oracles
1. $n_2 > 6$ and $4n^2 < 2^n$. For $n = 7$, $196 > 128$, and for $n = 8$, $256 = 256$. So $n_2 = 9$, with $324 < 512$.
2. The run of $P_j$ asks words of lengths up to $p_j(n_j)$. A word added at the length $n_i$ with $n_i \leq p_j(n_j)$ could change one of its answers. For an early $j$ with a polynomial of high degree, $p_j(n_j)$ can be larger than $p_{i-1}(n_{i-1})$.
3. The least word of length $3$ not asked, which is $010$.
:::

## Exercises

::: solution exr:phie-three-problems
(a) $\exists y$: $y$ is a list of all vertices in which consecutive vertices and the last and first vertex are joined. Level $1$, $\Sigma_1^p$. (b) $\forall y$: the assignment $y$ makes some term true. Level $1$, $\Pi_1^p$. (c) $\forall \psi \, \exists a$: if $\psi$ is a formula with fewer symbols than $\varphi$, then $\psi(a) \neq \varphi(a)$. Here $\psi$ is padded to the length of the code of $\varphi$, and $a$ is an assignment to the variables of $\varphi$ and $\psi$. Level $2$, $\Pi_2^p$. In each case Part 1 of @prop:phie-rules handles the lengths.
:::

::: solution exr:phie-sigma-one
Let $A \in \Sigma_1^p$ with $q$ and $D$. The verifier $V(x, y)$ checks $|y| = q(|x|)$ and $\langle x, y \rangle \in D$. Its time is polynomial in $|\langle x, y \rangle| = 2|x| + 2 + q(|x|)$, so in $|x|$. Conversely, let $V$ and $p$ be a verifier for $A$. Code a word $y$ with $|y| \leq p(|x|)$ by $y 1 0^{p(|x|) - |y|}$, of length $q(|x|) = p(|x|) + 1$. Let $D$ be the set of the pairs $\langle x, z \rangle$ such that $z$ contains a $1$, and $V(x, y) = 1$ for the word $y$ before the last $1$ of $z$. Then $D \in \mathrm{P}$, and $x \in A$ exactly if $\exists z \in \{0, 1\}^{q(|x|)} \, \langle x, z \rangle \in D$.
:::

::: solution exr:phie-ph-pspace
Let $A \in \Sigma_k^p$ with $q$ and $D$. A machine keeps $y_1, \dots, y_k$ on a tape and evaluates the quantifiers recursively. For $\exists y_i$ it runs through all values of $y_i$ in the order of a counter and stops with yes at the first value that gives yes. For $\forall y_i$ it stops with no at the first no. For all values it decides $\langle x, y_1 \cdots y_k \rangle \in D$ in time, and so in space, $r(2n + 2 + k \, q(n))$. The tapes hold the $k$ words and one bit for each level. The space is $O(k \, q(n) + n) + r(2n + 2 + k \, q(n))$, a polynomial. So $\Sigma_k^p \subseteq \mathrm{PSPACE}$, and $\mathrm{PH} \subseteq \mathrm{PSPACE}$. The time is about $2^{k q(n)}$ runs of $D$.
:::

::: solution exr:phie-p-p
Let $M$ decide $L$ with the oracle $A \in \mathrm{P}$ in time $p(n)$, and let a machine $M_A$ decide $A$ in time $r(n)$, with $r$ nondecreasing. A machine without an oracle runs $M$. At a question $u$ it copies $u$ to a work tape, runs $M_A$ on $u$ with this tape as input, and continues with the answer. Since $|u| \leq p(n)$ and there are at most $p(n)$ questions, the time is $O(p(n) (p(n) + r(p(n))))$. This shows $\mathrm{P}^{\mathrm{P}} \subseteq \mathrm{P}$, and the same proof for a nondeterministic $M$ shows $\mathrm{NP}^{\mathrm{P}} \subseteq \mathrm{NP}$. The other inclusions hold since a machine need not ask.
:::

::: solution exr:phie-p-np
By induction we show $\Sigma_k^p = \mathrm{P}$. For $k = 0$ this is the definition. If $\Sigma_k^p = \mathrm{P}$, then @thm:phie-oracle and @exr:phie-p-p give $\Sigma_{k+1}^p = \mathrm{NP}^{\Sigma_k^p} = \mathrm{NP}^{\mathrm{P}} = \mathrm{NP} = \mathrm{P}$. Without oracles: a set of $\Sigma_{k+1}^p$ has the form $\exists y \, \langle x, y \rangle \in B$ with $B \in \Pi_k^p$, and $\Pi_k^p = \mathrm{P}$ since $\mathrm{P}$ is closed under complements. So it is in $\mathrm{NP} = \mathrm{P}$.
:::

::: solution exr:phie-ph-pspace-collapse
$\mathrm{TQBF} \in \mathrm{PSPACE} = \mathrm{PH}$, so $\mathrm{TQBF} \in \Sigma_k^p$ for some $k$. Each set of $\mathrm{PSPACE}$ reduces to $\mathrm{TQBF}$ (@thm:spcx-tqbf), so it is in $\Sigma_k^p$ by Part 4 of @prop:phie-rules. Hence $\mathrm{PH} \subseteq \mathrm{PSPACE} \subseteq \Sigma_k^p \subseteq \mathrm{PH}$. This is @cor:phie-complete-collapse with $C = \mathrm{TQBF}$.
:::

::: solution exr:phie-critical
Let $\varphi$ have the clauses $C_1, \dots, C_m$, and let $\varphi_i$ be $\varphi$ without $C_i$. Let $L_1$ be the set of the codes $\varphi$ such that every $\varphi_i$ is satisfiable; a certificate is a list of $m$ assignments, one for each $\varphi_i$, so $L_1 \in \mathrm{NP}$. Let $L_2$ be the set of the words that are not codes of satisfiable formulas, which is in $\mathrm{coNP}$. The minimal unsatisfiable formulas form $L_1 \cap L_2$.
:::

::: solution exr:phie-last-assignment
(a) Find $a_1, a_2, \dots$ in turn. With $a_1, \dots, a_{i-1}$ fixed, ask $\mathrm{SAT}$ if $\varphi$ with $x_1 = a_1, \dots, x_{i-1} = a_{i-1}, x_i = 1$ is satisfiable, and put $a_i = 1$ after yes and $a_i = 0$ after no. The first question checks that $\varphi$ is satisfiable. These are $n + 1$ questions. So $\mathrm{LASTBIT} \in \mathrm{P}^{\mathrm{NP}}$.

(b) Let $A \in \mathrm{P}^{\mathrm{NP}}$. By Part 3 of @prop:phie-oracle-rules a machine $M$ decides $A$ with the oracle $\mathrm{SAT}$ in time $p(n)$, with at most $p(n)$ questions. Let $V$ be the deterministic machine that gets $x$, a word $a$ of $p(n)$ claimed answers, a bit $r$ and words $w_1, \dots, w_{p(n)}$. It runs $M$ on $x$ with the answers $a_j$, and accepts if $r$ is the answer of this run and $w_j$ satisfies the question $u_j$ for each $j$ with $a_j = 1$. As in the proof of @thm:phie-sigma-sat, @thm:npcr-short-cook-levin gives a formula $\psi_x$ in conjunctive normal form, with the variables of $a$, then $r$, then all others. The formula $\psi_x$ is satisfiable with given values of $a$, $r$ and the $w_j$ exactly if $V$ accepts. It is computed in polynomial time.

The largest satisfying assignment has the right answers in $a$. Suppose that $a_1, \dots, a_{j-1}$ are right. Then $u_j$ is fixed. If $u_j \in \mathrm{SAT}$, then $a_j = 1$ is possible with a satisfying $w_j$, so the largest assignment has $a_j = 1$. If $u_j \notin \mathrm{SAT}$, then $a_j = 1$ is impossible. So $a$ is right, and then $r$ is the answer of $M$ on $x$. The formula is satisfiable, with $a = 0 \cdots 0$ and the matching $r$. So $x \mapsto \langle \psi_x, p(n) + 1 \rangle$ reduces $A$ to $\mathrm{LASTBIT}$.
:::

::: solution exr:phie-np-cap-conp
Let $N$ decide $L$ with an oracle $A \in \mathrm{NP} \cap \mathrm{coNP}$ in time $p(n)$. Let $V_1$ and $V_0$ be verifiers for $A$ and $\overline{A}$. A nondeterministic machine without an oracle runs $N$. At each question $u$ it guesses an answer and a certificate of length polynomial in $|u| \leq p(n)$, checks it with $V_1$ after the answer yes and with $V_0$ after no, and rejects if the check fails. Every path that survives has the right answers. So the machine accepts $x$ exactly if $N$ with the oracle $A$ does, in polynomial time.
:::

::: solution exr:phie-oracle-in-p
By @exr:phie-p-p, $\mathrm{P}^A = \mathrm{P}$, so the matrices of $\Sigma_k^{p, A}$ are the sets of $\mathrm{P}$, and $\Sigma_k^{p, A} = \Sigma_k^p$. In the same way $\mathrm{NP}^A = \mathrm{NP}$, so $\mathrm{NP}^{\mathrm{NP}^A} = \mathrm{NP}^{\mathrm{NP}} = \Sigma_2^p$ by @thm:phie-oracle.
:::

::: solution exr:phie-alternating-path
Let $R_0 = \{t\}$, and let $R_{i+1}$ be $R_i$ together with the vertices that the rules put in from $R_i$. The sets grow, so $R_n = R_{n+1}$ for $n$ vertices, and $R_n$ has the rules and lies in every set with the rules. So $R = R_n$.

The alternating machine keeps a vertex $v$ and a counter $c$, both in $O(\log n)$ cells, and starts with $v = s$, $c = n$. If $v = t$ it accepts. If $c = 0$, or $v$ is universal without successors, it rejects. At an existential $v$ it guesses a number $w$ bit by bit in existential states, and rejects if $(v, w)$ is not an edge. At a universal $v$ it chooses $w$ in universal states, and accepts if $(v, w)$ is not an edge. Then it goes on with $w$ and $c - 1$. By induction on $c$, it accepts from $(v, c)$ exactly if $v \in R_c$. So it decides the set in space $O(\log n)$.

Directly: mark $t$, then repeat $n$ times: mark each existential vertex with a marked successor, and each universal vertex with successors that are all marked. This takes time $O(n^3)$. It also follows from $\mathrm{AL} = \mathrm{P}$ (@cor:phie-ap).
:::

::: solution exr:phie-turing-complete
$A \in \mathrm{NP}$, so $\mathrm{NP}^A \subseteq \mathrm{NP}^{\mathrm{NP}} = \Sigma_2^p$. Conversely, $\Sigma_2^p = \mathrm{NP}^{\mathrm{SAT}}$. Let $N$ decide $L$ with the oracle $\mathrm{SAT}$ in time $p(n)$, and let $M$ decide $\mathrm{SAT}$ with the oracle $A$ in time $r(n)$. Run $N$, and at each question $u$ run $M$ on $u$ with the oracle $A$ on the same query tape. Each such run takes time $r(p(n))$ plus the copy of $u$, so $L \in \mathrm{NP}^A$.
:::

::: solution exr:phie-all-words
Let $w$ be a word of length $n$ that $M$ does not ask on $1^n$ with the oracle $\emptyset$. With the oracle $\{w\}$, the run gets the same answers, so it is the same run with the same result. But the right answers differ: no for $\emptyset$ and yes for $\{w\}$. So every word of length $n$ is asked, and the run has at least $2^n$ questions. A nondeterministic machine needs one question on each path: it guesses $w$ and asks it. This is why stage $i$ of the proof of @thm:phie-baker-gill-solovay needs $p_i(n_i) < 2^{n_i}$.
:::

::: solution exr:phie-simulation
(a) Each set of $\mathrm{PSPACE} = \mathrm{P}^{\mathrm{TQBF}}$ is in $\Sigma_k^{p, \mathrm{TQBF}}$ with a matrix that ignores the quantified words. Conversely, let $A \in \Sigma_k^{p, \mathrm{TQBF}}$ with a matrix in $\mathrm{P}^{\mathrm{TQBF}} = \mathrm{PSPACE}$ (@thm:phie-baker-gill-solovay). The machine of @exr:phie-ph-pspace runs through all values of the quantified words and decides the matrix in polynomial space. So $A \in \mathrm{PSPACE}$.

(b) A proof that relativizes shows $\Sigma_2^{p, X} \neq \Sigma_1^{p, X}$ for every oracle $X$. For $X = \mathrm{TQBF}$ both classes are $\mathrm{PSPACE}$ by (a). So no such proof exists. A simulation runs a machine step by step and treats each question as one step, so it works with every oracle, and the same holds for diagonalization over a list of machines.
:::

::: solution exr:phie-root-two
Follow the proof of @thm:phie-fortnow with $g(n) = n^2 + 2$ and $f(n) = \lfloor n^e \rfloor + 2$ for a rational $e$ with $c (c + \varepsilon) < e < 2$. Let $L \in \mathrm{NTIME}(g) \setminus \mathrm{NTIME}(f)$. @lem:phie-solver, with the exponents $c$ and $\varepsilon$ in place of $1.2$ and $0.2$, gives a machine for $L$ with time $t \approx n^{2c}$ and space $s \approx n^{2\varepsilon}$, up to powers of $\log n$. Take $k \approx n^{c - \varepsilon}$, so that $k^2 s \approx t$. Since $c \geq 1$ and $c (c + \varepsilon) < 2$, we have $\varepsilon < 1 \leq c$, so $k$ grows. @lem:phie-cut gives $Q \in \mathrm{NTIME}(M + 1)$ with $M \approx ks \approx n^{c + \varepsilon} \geq n$. @lem:phie-solver for $Q$ gives time about $M^c \approx n^{c (c + \varepsilon)}$, and guessing $C$ gives $L \in \mathrm{NTIME}(f)$, a contradiction. For $\varepsilon \to 0$ the condition becomes $c^2 < 2$, so every $c < \sqrt{2}$ is allowed with a small enough $\varepsilon$.
:::

::: solution exr:phie-sparse
Let $|S \cap \{0, 1\}^{\leq r}| \leq d(r)$ for a polynomial $d$, and let $c(r)$ be this number, the *census*. The set of the pairs $\langle 1^r, s \rangle$ with $c(r) \geq s$ is in $\mathrm{NP}$: a certificate lists $s$ different words of $S$ of length at most $r$, each with its certificate. So a machine with an oracle in $\mathrm{NP}$ finds $c(r)$ by a binary search with about $\log d(r)$ questions.

Let $A \in \Sigma_2^p$, with $x \in A$ exactly if $\exists y \, \langle x, y \rangle \in B$, where $|y| = q(|x|)$ and $B \in \mathrm{coNP}$. The complement of $B$ reduces to $\mathrm{SAT}$, so $B \leq_T^p \mathrm{SAT} \leq_T^p S$, and a machine $M$ decides $B$ with the oracle $S$ in time $r(m)$ on inputs of length $m$. A deterministic machine for $A$ computes $m = 2|x| + 2 + q(|x|)$ and the census $c(r(m))$. Then it asks one question to $\mathrm{NP}$, about a word $y$ and a list of $c(r(m))$ different words of $S$ of length at most $r(m)$, each with a certificate. Are there such $y$ and such a list for which $M$ accepts $\langle x, y \rangle$ when it answers its questions by "in the list"? The list is all of $S$ up to the length $r(m)$, so these answers are right. Hence $A \in \mathrm{P}^{\mathrm{NP}} = \Delta_2^p$. So $\Sigma_2^p \subseteq \Delta_2^p \subseteq \Pi_2^p$, and @thm:phie-collapse gives $\mathrm{PH} = \Sigma_2^p = \Delta_2^p$.
:::

::: solution exr:phie-compute
The tests of the package draw the graphs with the generator PCG of Go, with the seeds $(n, 7)$. Over $100$ graphs the sums are: for $n = 16$, $\alpha$ gives $495$, `Search` $400$ and `Doubling` $600$ questions; for $n = 32$, $639$, $500$ and $602$; for $n = 64$, $816$, $600$ and $798$. `Search` asks $\lceil \log (n + 1) \rceil$ questions or one less. `Doubling` asks about $2 \log \alpha + 1$ questions. Since $\alpha(G)$ is about $2 \log n$ for most such graphs, `Doubling` asks about $2 \log \log n$ questions and wins for large $n$, but not yet for $n = 64$.
:::

::: solution exr:phie-lean
Use induction on $j$, starting at $k$. Let $\sigma_j \subseteq \sigma_k$. If $A \in \pi_j$, then $A^c \in \sigma_j \subseteq \sigma_k \subseteq \pi_k$, so $(A^c)^c = A \in \sigma_k$. Thus $\pi_j \subseteq \sigma_k$, and $\sigma_{j+1} = E(\pi_j) \subseteq E(\sigma_k) \subseteq \sigma_k$.

```lean
import Mathlib.Order.Monotone.Basic
import Mathlib.Order.BooleanAlgebra.Set

theorem collapse {β : Type*} (E : Set (Set β) → Set (Set β)) (hE : Monotone E)
    (σ π : ℕ → Set (Set β)) (hπ : ∀ k, π k = {A | Aᶜ ∈ σ k})
    (hσ : ∀ k, σ (k + 1) = E (π k)) (hmerge : ∀ k, E (σ k) ⊆ σ k)
    (k : ℕ) (h : σ k ⊆ π k) : ∀ j, k ≤ j → σ j ⊆ σ k := by
  intro j hj
  induction j, hj using Nat.le_induction with
  | base => exact fun _ hA => hA
  | succ j _ ih =>
    rw [hσ j]
    have hj : π j ⊆ σ k := by
      intro A hA
      rw [hπ] at hA
      have hc : Aᶜ ∈ π k := h (ih hA)
      rw [hπ] at hc
      simpa using hc
    exact (hE hj).trans (hmerge k)
```

The step with the two complements is the first part of the proof of @thm:phie-collapse. In the hierarchy, $E$ is the existential quantifier over words of polynomial length, and $E(\sigma_k) \subseteq \sigma_k$ is Part 3 of @prop:phie-rules.
:::
