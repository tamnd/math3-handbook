---
title: Solutions
---

## Check yourself

::: answer chk:soar-opening

1. $c_9 = \frac{45}{64} + 2^{-7} = \frac{90}{128} + \frac{1}{128} = \frac{91}{128}$.
2. The missing part is $\frac{45}{64} - \frac{41}{64} = \frac{1}{16}$. Programs 0, 2 and 5 have halted already. Program 1 would bring $\frac{1}{4}$, which is too much. Program 3 would bring $\frac{1}{16}$, which is exactly what is missing. Program 4 would bring $\frac{1}{32}$. Then another $\frac{1}{32}$ would be missing, but all programs after number 5 together bring at most $2^{-7} + 2^{-8} + \dots = \frac{1}{64}$. So of the programs 0 to 5 only program 3 can still halt, and if the claim is true, it does.
3. The sum $c_s$ counts program $e$ only if $e \le s$. Without $s \ge e$, program $e$ could have halted within $s$ steps and its term could still be missing in $c_s$.
:::

::: answer chk:soar-language

1. $\exists n \, \bigl( n \in X \wedge \forall m \, ( m \in X \rightarrow m \le n ) \bigr)$. No set is quantified, so it is arithmetical. After $\exists n$ there is an unbounded $\forall m$. So the form is $\Sigma^0_2$ and not $\Sigma^0_1$.
2. Comprehension in $\mathsf{RCA}_0$ needs a $\Pi^0_1$ formula that is equivalent to the $\Sigma^0_1$ formula, and there is none. The lemma gives for each $k$ a set, the piece below $k$. It does not give one set that contains all pieces.
3. A program stops after finitely many questions. If all differences that it has seen are at most $2^{-k + 1}$, then a later one can still be larger. So it can find out that $x \ne y$, but never that $x = y$.
:::

::: answer chk:soar-omega-models

1. No. It contains $\emptyset$, and $\mathbb{N}$ is computable. So a Turing ideal contains $\mathbb{N}$, which is not finite.
2. It is true in the first family, since $K$ is in it. It is false in $\mathrm{REC}$.
3. In the second half. That $\mathcal{S}$ contains *all* $Y \le_T X$ comes from comprehension with the set parameter $X$, and the join needs two set parameters. In the first half we have to treat such parameters, and there property 2 joins them to one oracle.
:::

::: answer chk:soar-aca

1. We need $c - c_k < 2^{-7} = \frac{1}{128}$, and $k = 3$ is the first such $k$. The number 6 is not among 2, 0, 5, 3.
2. For the bound of the sums: the value $j + 1$ brings at most one new term. If $f$ took one value infinitely often, then the sums would have no bound.
3. The set $E$ is defined by an arithmetical formula that is neither $\Sigma^0_1$ nor $\Pi^0_1$ by its form, so its existence needs $\mathsf{ACA}_0$. The proof that $\sigma \in E$ has a child in $E$ also uses collection for more than $\Sigma^0_1$ formulas.
4. One sentence is enough: $\mathsf{RCA}_0$ and "each one-to-one function has a range" prove all axioms of the scheme.
:::

::: answer chk:soar-wkl

1. On level 9 the digit of program 8 must be 0. So each of the 32 nodes on level 8 has one child, and there are 32 nodes.
2. The nodes of length $k$ are compared only with the intervals number $i < k$. For $k \le i$ the interval $(a_i, b_i)$ has not yet been tested.
3. The sequences just outside are 00, 01, 10 and 11, so there are the four intervals $U_{00}$, $U_{01}$, $U_{10}$ and $U_{11}$.
4. For example the irrational number $z = \frac{1}{\sqrt{2}}$. The intervals $(-1, a)$ with rational $a < z$ and $(b, 2)$ with rational $b > z$ cover all rational numbers in $[0, 1]$. Finitely many of them leave out all rational numbers that are near enough to $z$.
:::

::: answer chk:soar-low-basis

1. No. The digit 1 at all places from 3 on is allowed, since program 3 asks for a 1 and no later program puts a condition. So the smaller tree has nodes on each level.
2. In step 4. The questions "is $T_e \cap U_e$ finite?" are questions to $X'$. Since $X' \le_T \emptyset'$, the oracle $\emptyset'$ answers them.
3. After one step the family contains trees that are computable from a path $P$ and not computable. They need paths too. And the new path must be low *together* with all that is already there, since the family is closed under the join.
:::

::: answer chk:soar-conservation

1. No, it has set variables. (It is provable in $\mathsf{RCA}_0$, but the theorem does not say so.)
2. Nowhere. In these parts all definable sets are added, so it does not matter in which class the formula is after the replacement.
3. Yes. "The program halts on each input" is a sentence $\forall x \, \exists y \, \theta$ about numbers, without set variables. So part 1 of @thm:soar-aca-conservative applies.
:::

::: answer chk:soar-five

1. $Y$ computes $\emptyset''''$, and by @thm:ahier-jump this set is not computable from $\emptyset'''$.
2. No. It says "for each tree there *is* a path", so an existential quantifier over sets stands behind the universal one. If it were equivalent in $\mathsf{RCA}_0$ to a $\Pi^1_1$ sentence, then $\mathsf{RCA}_0$ would prove it by @thm:soar-harrington.
3. A primitive recursive function. The proof is one in $\mathsf{WKL}_0$. So $\mathsf{PRA}$ proves that the program halts on each input (@cor:soar-friedman), and @cor:frag-primitive-recursive applies. This rests on the theorem of Harrington.
:::

::: answer chk:soar-computing

1. A rational number that is near to the limit $c$, for each $e$ with an error of at most $2^{-e - 3}$.
2. Only that the program does not halt within 1000 steps.
3. This is not known. Perhaps all its extensions end on level 101.
:::

## Exercises

::: solution exr:soar-five-sums
$c_0 = 0$, $c_1 = \frac{1}{4}$, $c_2 = \frac{1}{4}$, $c_3 = \frac{1}{4} + \frac{1}{16} = \frac{5}{16}$ and $c_4 = \frac{5}{16} + \frac{1}{2} + \frac{1}{32} = \frac{27}{32}$. Program 3 enters at stage 3. It has halted after 2 steps, but at stage 2 only the programs 0, 1 and 2 are run.
:::

::: solution exr:soar-primes
The formula $2 \le n \wedge \forall a \le n \, \forall b \le n \, ( n = a \cdot b \rightarrow a = 1 \vee b = 1 )$ is bounded, so it is $\Sigma^0_1$ and $\Pi^0_1$, and recursive comprehension gives the set. With $n \in Y$ as a further condition the formula is still bounded. So the first set exists in the same way.

The formula $\exists p \, ( p > n \wedge p \in Y \wedge p \text{ is prime} )$ is only $\Sigma^0_1$ by its form, so the same way does not work. (The set exists for another reason. If the primes in $Y$ have no bound, it is the set of all numbers. If they have one, it is $\emptyset$ or the set of all numbers below the largest prime in $Y$.)
:::

::: solution exr:soar-four-families

1. No. The family contains $\emptyset$, and the set of the even numbers is computable, but neither this set nor its complement is finite.
2. No. $K$ is in the family and $\overline{K} \le_T K$, so $K \oplus \overline{K} \le_T K$. If $K \oplus \overline{K}$ were computably enumerable, then so would be $\overline{K}$. If its complement were, then so would be the complement of the first part, and this is $\overline{K}$ again. But $\overline{K}$ is not computably enumerable (@thm:cenum-complement).
3. Yes, this is the second family of @ex:soar-three-ideals for $X = \emptyset'$.
4. No. $A$ and $B$ are in the family. If $A \oplus B \le_T A$, then $B \le_T A$, which is false, and in the same way $A \oplus B \not\le_T B$.
:::

::: solution exr:soar-total
Let $D$ be this set. It is defined by "for each input there is a finished run", an arithmetical formula. So $\mathsf{ACA}_0$ proves that it exists, and it has the same members in each ω-model.

We show $K \le_T D$. From $e$ one can write down a program that forgets its input and runs $P_e$ on $e$ (@thm:halt-smn). It halts on every input if and only if $e \in K$. So $D$ answers if $e \in K$. If $D$ were in the ω-model of @cor:soar-wkl-not-aca, then so would be $K$ and $\emptyset'$, but all its sets are low.
:::

::: solution exr:soar-chain
If $X$ is in the union and $Y \le_T X$, then $X \in \mathcal{S}_i$ for some $i$, and so $Y \in \mathcal{S}_i$. If $X \in \mathcal{S}_i$ and $Y \in \mathcal{S}_j$ with $i \le j$, then both are in $\mathcal{S}_j$, and so is $X \oplus Y$. The answer to the question is yes. An infinite 0-1 tree in the union belongs to some $\mathcal{S}_i$, and this family already contains a path.
:::

::: solution exr:soar-composition
Take the set of all pairs $(n, k)$ that satisfy
$$ \exists m \, \bigl( f(n) = m \wedge g(m) = k \bigr) , \qquad \text{or} \qquad \forall m \, \bigl( f(n) = m \rightarrow g(m) = k \bigr) . $$
The first formula is $\Sigma^0_1$ and the second one $\Pi^0_1$. They are equivalent, because there is exactly one $m$ with $f(n) = m$. So the set exists. For each $n$ it has exactly one pair $(n, k)$, so it is a function.
:::

::: solution exr:soar-intermediate-value
We work in $\mathsf{RCA}_0$. If $F(a) = 0$ for some rational $a$, we are done. Suppose that this is not so. Then for each rational $a$ exactly one of $F(a) < 0$ and $F(a) > 0$ holds. Both formulas are $\Sigma^0_1$, so the set of all $a$ with $F(a) < 0$ exists.

Let $a_0 = 0$ and $b_0 = 1$. From $a_k$ and $b_k$ take the middle point $c$. If $F(c) < 0$, let $a_{k + 1} = c$ and $b_{k + 1} = b_k$. If $F(c) > 0$, let $a_{k + 1} = a_k$ and $b_{k + 1} = c$. By @lem:soar-recursion these sequences exist. We have $b_k - a_k = 2^{-k}$ and $F(a_k) < 0 < F(b_k)$. For $k \le i$ both $a_k$ and $a_i$ lie in $[a_k, b_k]$, so $a_0, a_1, \dots$ is a real number $x$, and $x \in [a_k, b_k]$ for all $k$.

Let $j \ge \mu(k)$. Then $|x - a_j| \le 2^{-\mu(k)}$, and so $F(x) \le F(a_j) + 2^{-k} < 2^{-k}$. With $b_j$ we get $F(x) > -2^{-k}$. This holds for all $k$, so $F(x) = 0$.
:::

::: solution exr:soar-pigeonhole
We work in $\mathsf{RCA}_0$. The sets $H_0 = \{ n : f(n) = 0 \}$ and $H_1 = \{ n : f(n) = 1 \}$ exist. If both were empty or had a largest member, there would be a number $w$ larger than all members of both. But $f(w)$ is 0 or 1, a contradiction. So one of the two sets is nonempty without a largest member.

For 3 colours there are three sets and three bounds, and the same argument works. For each fixed number of colours one can write such a proof. If $k$ is a variable, we have a bound for each colour below $k$ and need one bound for all. This is collection for the $\Pi^0_1$ formula "no number from $y$ on has the colour $i$". We used it in @ex:frag-pigeonhole, and it is not among the axioms of $\mathsf{RCA}_0$.
:::

::: solution exr:soar-arithmetical-sets
Use part 2 of @lem:soar-definable-sets with $M = \mathbb{N}$. A number is defined by a term, so parameters from $\mathbb{N}$ give no new sets. Hence the family of the lemma is the family of the arithmetical sets, and it is a model of $\mathsf{ACA}_0$. Now let $\mathcal{S}$ be some ω-model of $\mathsf{ACA}_0$, and let the formula $D(n)$ of $\mathcal{L}_A$ define a set. $D(n)$ is an arithmetical formula. So comprehension for it is true in $\mathcal{S}$, and the set is in $\mathcal{S}$.
:::

::: solution exr:soar-separation
We work in $\mathsf{WKL}_0$. Let $T$ be the set of all 0-1 sequences $\sigma$ such that for all $i$ and $n$ below the length of $\sigma$: if $f(i) = n$, then $\sigma(n) = 1$, and if $g(i) = n$, then $\sigma(n) = 0$. This is a bounded condition, and each initial segment of a node is a node. For each $k$ the set of all $n < k$ that are values of $f$ exists by @lem:soar-bounded-sets. The sequence of length $k$ that is 1 exactly on this set is a node, since no value of $g$ is in it. So $T$ is infinite and has a path $P$. Let $X = \{ n : P(n) = 1 \}$. If $n = f(i)$, look at an initial segment of $P$ that is longer than $i$ and $n$: it says $P(n) = 1$. In the same way $P(n) = 0$ for $n = g(i)$.

$\mathsf{RCA}_0$ does not prove it. The sets $A$ and $B$ in the proof of @thm:soar-kleene-tree are the sets of values of two computable functions, and no computable set separates them. So the statement is false in the model $\mathrm{REC}$.
:::

::: solution exr:soar-one-path
Let $P$ be the path. Suppose that the program knows the first $k$ digits $\sigma$ of $P$. One of $\sigma 0$ and $\sigma 1$ is on $P$. The other one has only finitely many extensions in $T$. If not, the lemma of König would give a path through it, and $T$ would have two paths. So the program lists the levels $k + 1, k + 2, \dots$ until on some level one of $\sigma 0$ and $\sigma 1$ has no extension. Then the other one gives the next digit.

In Kleene's tree both children can have infinitely many extensions. Then the program searches for ever.
:::

::: solution exr:soar-least-upper-bound
First we work in $\mathsf{ACA}_0$. Let $x_0, x_1, \dots$ be a sequence with an upper bound. The maximum of two real numbers is given by the maxima of their fractions. So by recursion there is the sequence of the numbers $y_k = \max(x_0, \dots, x_k)$. It rises and is bounded, and by @thm:soar-aca it has a limit $c$. Then $x_k \le y_k \le c$ for all $k$. If $d < c$, then some $y_k > d$, and $y_k$ is one of $x_0, \dots, x_k$. So $d$ is no upper bound, and $c$ is the least one.

Now we work in $\mathsf{RCA}_0$ with the statement on least upper bounds. Let $x_0 \le x_1 \le \dots$ be bounded, with the least upper bound $c$. For each $k$ the number $c - 2^{-k}$ is no upper bound, so $x_n > c - 2^{-k}$ for some $n$ and then for all larger ones. So $c$ is the limit. By @thm:soar-aca this gives $\mathsf{ACA}_0$.
:::

::: solution exr:soar-low-sets

1. Let $B$ be computably enumerable in $X$. By @thm:ahier-jump, $B \le_1 X'$, so $B \le_T X' \le_T \emptyset'$.
2. The set $\emptyset''$ is computably enumerable in $\emptyset'$ and not computable from $\emptyset'$, again by @thm:ahier-jump. If $\emptyset' \le_T X$ held, then $\emptyset''$ would be computably enumerable in $X$. By part 1 it would be computable from $\emptyset'$, a contradiction.
3. If $Y \le_T X$, then $X \oplus Y \le_T X$, and so $\emptyset' \le_T X$. This contradicts part 2.
:::

::: solution exr:soar-avoid
We argue about $\mathbb{N}$. Let $T_0 = T$. Suppose that the infinite computable tree $T_e$ is given. For each $n$ let $V_n$ be the set of all $\sigma$ such that program $e$ with the oracle $\sigma$ and the input $n$ does *not* halt within $|\sigma|$ steps with the output $C(n)$. Here $C(n)$ is 1 for $n \in C$ and 0 for $n \notin C$. As in @thm:soar-low-basis, initial segments of members of $V_n$ are members.

*Claim: for some $n$ the tree $T_e \cap V_n$ is infinite.* Suppose not. Then for each $n$ there is a level $m$ such that each node of $T_e$ on this level makes program $e$ halt on $n$ within $m$ steps with the output $C(n)$. For the other digit there is no such level: a node of $T_e$ above both levels would give two outputs. So a program finds $C(n)$: it goes through the levels $m$ until on one of them all nodes give the same digit. Then $C$ would be computable, a contradiction.

Let $T_{e + 1} = T_e \cap V_n$ for such an $n$. It is computable, since $C(n)$ is one digit. We need not know which one, and we do not claim that the sequence of the trees is computable. As in step 2 of the proof of @thm:soar-low-basis there is a common path $P$ of all $T_e$. If program $e$ computed $C$ from $P$, it would give $C(n)$ on the number $n$ of step $e$. A long initial segment of $P$ would show this and would not be in $V_n$. So $C \not\le_T P$.
:::

::: solution exr:soar-quarters
We work in $\mathsf{RCA}_0$ with the theorem of Heine and Borel. Let $T$ be a 0-1 tree without a path, and let $Q_\sigma$ be the closed interval of $\sigma$, of length $4^{-k}$ for $\sigma$ of length $k$.

*The intervals cover.* Let $x$ be a real number in $[0, 1]$. There is a set that tells for each rational $a$ whether $x \le a$. For if $x$ is equal to a rational number, we compare rational numbers. If it is not, then $x < a$ and $a < x$ are two $\Sigma^0_1$ formulas, and exactly one of them holds. (No program decides which case we have.) Now follow $x$. Let $x \in Q_\sigma$. If $\sigma$ is not in $T$, stop. All shorter initial segments of $\sigma$ are in $T$, so $\sigma$ has an interval in the cover, and it contains $x$. Now let $\sigma \in T$. If $x$ is in the closed first or last quarter, stop. The interval of this quarter contains $x$. If not, take the digit 0 if $x$ is at most the middle point, and 1 otherwise, and go on with the longer sequence. If this never ends, all these sequences are in $T$, and we get a path of $T$. But $T$ has no path. So we stop, and $x$ is covered.

*A finite part bounds $T$.* Finitely many intervals cover $[0, 1]$. Let $m$ be larger than the lengths of all their sequences. Suppose that $T$ has a node $\sigma$ of length $m$. We show that the middle point $z$ of $Q_\sigma$ is not covered. Take $k < m$, and let $\rho$ be the first $k$ digits of $\sigma$. Let the length of $Q_\rho$ be 1 for a moment, with the left end 0.

- The interval $Q_\sigma$ lies in the second or the third quarter of $Q_\rho$. If $m = k + 1$, then $z$ is $\frac{3}{8}$ or $\frac{5}{8}$. If $m > k + 1$, then $z$ is inside the middle half of this quarter. In both cases $\frac{5}{16} < z < \frac{11}{16}$. So $z$ is not in the first or the last quarter of $\rho$ with $\frac{1}{16}$ more.
- The other intervals of level $k$ come from sequences different from $\rho$. They lie outside of $Q_\rho$, and with what is added they reach at most $\frac{1}{4}$ into it. So they do not contain $z$. For the sequences outside $T$ this is the only case, since $\rho \in T$.

This is a contradiction. So $T$ has no node on level $m$.
:::

::: solution exr:soar-maximum

1. The maximum of finitely many real numbers is given by the maxima of their fractions, so the sequence of the $m_k$ exists. Each rational $b$ in $[0, 1]$ is at most $2^{-\mu(k)}$ away from some $i \cdot 2^{-\mu(k)}$. So $F(b) \le m_k + 2^{-k}$. In particular $m_j \le m_k + 2^{-k}$ for all $j$, and so $|m_j - m_k| \le 2^{-k}$ for $k \le j$. Let $M$ be the real number whose fraction number $k$ is the fraction number $k + 2$ of $m_{k + 2}$. Then $|M - m_k| \le 2^{-k}$. From $F(b) \le m_k + 2^{-k} \le M + 2 \cdot 2^{-k}$ for all $k$ we get $F(b) \le M$ for rational $b$. For a real number $y$ take rational $b$ near $y$.

2. The conditions on an initial segment of $\sigma$ are among the conditions on $\sigma$. So $T$ is a tree, and it exists since we compare fractions. For a given $n$, some rational $b = i \cdot 2^{-\mu(n)}$ has $F(b) = m_n \ge M - 2^{-n}$. Take $\sigma$ of length $n$ with $b \in I_\sigma$. Let $j \le n$ and $\mu(j) \le n$, and let $a = a_j$ be as in the condition, with the interval $I_\rho$. Both $a$ and $b$ are in $I_\rho$, so $|a - b| \le 2^{-\mu(j)}$. Hence $F(a) \ge F(b) - 2^{-j} \ge M - 2 \cdot 2^{-j}$. Each of the two fractions $F(a)_j$ and $M_j$ has an error of at most $2^{-j}$. So $F(a)_j \ge M_j - 4 \cdot 2^{-j}$, and $\sigma \in T$.

3. Let $P$ be a path, and let $x$ be the real number in all intervals $I_{P(0) \dots P(k - 1)}$. For each $j$ look at an initial segment of $P$ with a length of at least $j$ and $\mu(j)$. It gives a rational $a$ with $|x - a| \le 2^{-\mu(j)}$ and $F(a)_j \ge M_j - 4 \cdot 2^{-j}$. So $F(x) \ge F(a) - 2^{-j} \ge M - 7 \cdot 2^{-j}$. This holds for all $j$, and so $F(x) \ge M$. With part 1, $F(x) = M \ge F(y)$ for all $y$.

4. Let $t_i(x) = \max(0, \min(x - a_i, b_i - x))$. This is positive exactly inside of $(a_i, b_i)$, it is at most 1, since the intervals have at most the length $\frac{5}{3}$, and $|t_i(x) - t_i(y)| \le |x - y|$. So $G = \sum_i 2^{-i} t_i$ is a continuous function with $\mu(k) = k + 1$. By step 1 of the proof of @thm:soar-heine-borel from 2 to 1, the intervals cover $[0, 1]$, since $T$ has no path. So $G(x) > 0$ for each $x$. Let $-G$ have its maximum at $x$, and take $n$ with $G(x) > 2^{-n}$. Suppose that $T$ is infinite. Take a node $\sigma$ that is longer than all sequences from which the first $n + 1$ intervals come. By step 3 of that proof the left end $l$ of $J_\sigma$ is in none of these intervals. So $G(l) \le 2^{-n - 1} + 2^{-n - 2} + \dots = 2^{-n} < G(x)$, a contradiction. So $T$ is finite.
:::

::: solution exr:soar-register-tree
The levels 0 to 9 have one node each, and the levels 10, 11 and 12 have two. The nodes of level 12 are 110110111011 and 110110111111. The digit number 9 is free, because program 9 halts with the output 2.

All programs with a number from 10 to 21 halt within 3 steps, with output 0 or 1. So they fix their digits. Program 22 never halts, and its digit is free. Level 23 has the digits 0 to 22, so it has 4 nodes.
:::

::: solution exr:soar-lean-konig
On level $n$ there are the lists in `T` of length $n$. They are finitely many, and there is at least one. The projection from level $j$ to level $i$ is `take i`. The version of König's lemma for such sequences gives one list on each level, and they fit together. The digit number $n$ of `P` is the last digit of the list on level $n + 1$.

```lean
import Mathlib

theorem weak_konig (T : Set (List Bool)) (closed : ∀ l ∈ T, ∀ n, l.take n ∈ T)
    (level : ∀ n, ∃ l ∈ T, l.length = n) :
    ∃ P : ℕ → Bool, ∀ n, List.ofFn (fun i : Fin n => P i) ∈ T := by
  let Node (n : ℕ) := {l : List Bool // l ∈ T ∧ l.length = n}
  have (n : ℕ) : Nonempty (Node n) := by
    obtain ⟨l, hl, hn⟩ := level n
    exact ⟨⟨l, hl, hn⟩⟩
  have (n : ℕ) : Finite (Node n) :=
    Set.Finite.to_subtype (s := {l | l ∈ T ∧ l.length = n})
      ((List.finite_length_eq Bool n).subset fun _ h => h.2)
  obtain ⟨f, hf⟩ := exists_seq_forall_proj_of_forall_finite (α := Node)
    (fun {i _} hij l => ⟨l.1.take i, closed _ l.2.1 _, by simp [l.2.2, hij]⟩)
    (fun _ l => Subtype.ext (List.take_of_length_le l.2.2.le))
    (fun _ _ _ hij _ l => Subtype.ext (by simp [List.take_take, hij]))
    (fun _ _ => Set.toFinite _)
  refine ⟨fun n => (f (n + 1)).1.getD n false, fun n => ?_⟩
  convert (f n).2.1
  refine List.ext_getElem (by simp [(f n).2.2]) fun i hi hi' => ?_
  have hin : i + 1 ≤ n := by simpa using hi
  have h := congrArg (fun l => l.1.getD i false) (hf hin)
  simp only [List.getElem_ofFn]
  rw [← h]
  simp [List.getD_eq_getElem?_getD, hi']
```
:::
