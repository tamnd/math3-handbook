---
title: Church's theorem
---

In 1928 Hilbert and Ackermann asked for a method that decides whether a sentence of first-order logic is valid, and called it the main problem of mathematical logic, the *Entscheidungsproblem*. F2 stated that no such method exists, as **Church's theorem** (@thm:henk-church), and left the proof to this volume. The proof writes the run of a machine as a sentence.

## The run as a sentence

Let $M$ be a one-way machine, with the cells $0, 1, 2, \dots$ and a move left at cell $0$ that keeps the head there. By @thm:turm-one-way, every machine has a one-way machine that halts on the same inputs. The language $\mathcal{L}_M$ has a constant $0$ and a unary function symbol $S$. For each state $q$ and each tape symbol $a$ it has binary relation symbols $\mathsf{Q}_q$ and $\mathsf{C}_a$. In the intended structure the universe is $\mathbb{N}$ and $S$ is $n \mapsto n + 1$. There $\mathsf{Q}_q(t, x)$ says "after $t$ steps the state is $q$ and the head is on cell $x$", and $\mathsf{C}_a(t, x)$ says "after $t$ steps the cell $x$ holds $a$". The numeral $\bar{n}$ is $S$ applied $n$ times to $0$, as in F2.

For an input $w = a_0 \cdots a_{n - 1}$, the sentence $\sigma_w$ is $(\alpha \wedge \iota \wedge \rho) \to \eta$, built from four parts.

1. $\alpha$ says that $S$ is injective and never $0$:
$$ \forall x \, \forall y \, (S(x) = S(y) \to x = y) \wedge \forall x \, \neg (S(x) = 0). $$
2. $\iota$ describes the start: $\mathsf{Q}_{q_0}(0, 0)$, the formulas $\mathsf{C}_{a_j}(0, \bar{j})$ for $j < n$, and
$$ \forall y \, (\neg (y = \bar{0}) \wedge \cdots \wedge \neg (y = \overline{n - 1}) \to \mathsf{C}_{\sqcup}(0, y)). $$
3. $\rho$ is the conjunction of one formula for each row of $M$. Let $F(t, x)$ say that every cell other than $x$ keeps its symbol:
$$ F(t, x) = \forall y \, \Bigl( \neg (y = x) \to \bigwedge_{c} \bigl( \mathsf{C}_c(t, y) \to \mathsf{C}_c(S(t), y) \bigr) \Bigr), $$
with $c$ over the tape symbols. A row $q, a \mapsto b, \mathrm{R}, p$ gives
$$ \forall t \, \forall x \, \bigl( \mathsf{Q}_q(t, x) \wedge \mathsf{C}_a(t, x) \to \mathsf{Q}_p(S(t), S(x)) \wedge \mathsf{C}_b(S(t), x) \wedge F(t, x) \bigr). $$
A row $q, a \mapsto b, \mathrm{L}, p$ gives
$$ \forall t \, \forall x \, \bigl( \mathsf{Q}_q(t, S(x)) \wedge \mathsf{C}_a(t, S(x)) \to \mathsf{Q}_p(S(t), x) \wedge \mathsf{C}_b(S(t), S(x)) \wedge F(t, S(x)) \bigr), $$
and a second formula for the head at cell $0$, where it stays:
$$ \forall t \, \bigl( \mathsf{Q}_q(t, 0) \wedge \mathsf{C}_a(t, 0) \to \mathsf{Q}_p(S(t), 0) \wedge \mathsf{C}_b(S(t), 0) \wedge F(t, 0) \bigr). $$
4. $\eta$ says that the machine halts at some time: it is $\exists t \, \exists x \, \bigvee (\mathsf{Q}_q(t, x) \wedge \mathsf{C}_a(t, x))$, over the pairs $q, a$ for which $M$ has no row.

The sentence $\sigma_w$ is computed from $M$ and $w$ by writing down these parts. @fig:rice-tableau shows the run that it describes, as a table with a row for each time.

::: figure fig:rice-tableau {fig=f5-rice-tableau width=1.0}
The run of the busy beaver with two states as a one-way machine, as a table: the row $t$ shows the cells after $t$ steps, with the state above the head. In the intended structure, $\mathsf{C}_a(t, x)$ holds when the cell in row $t$ and column $x$ holds $a$, and $\mathsf{Q}_q(t, x)$ when the head is there in the state $q$. As a one-way machine it halts after $4$ steps, not $6$, since its move left at cell $0$ keeps the head there. The arrows show what the formula of $\rho$ for the head at cell $0$ says about the step from $t = 2$ to $t = 3$. In row $4$, the state $H$ has no row, so $\eta$ holds.
:::

::: proposition prop:rice-tableau-sentence (Valid exactly when the machine halts) {lean="none: the proof needs a first order sentence that describes the runs of a machine, and it is long"}
$\sigma_w$ is valid exactly when the run of $M$ on $w$ halts.
:::

::: proof
Let the run halt after $T$ steps. Let $q_t$, $\tau_t$ and $i_t$ be the state, the tape and the head after $t$ steps. Let $\mathfrak{A}$ be a structure for $\mathcal{L}_M$ that satisfies $\alpha$, $\iota$ and $\rho$. By $\alpha$, $\bar{m}$ and $\bar{n}$ have different values in $\mathfrak{A}$ when $m \ne n$, by induction on the smaller of the two. We show by induction on $t \le T$ that
$$ \mathfrak{A} \models \mathsf{Q}_{q_t}(\bar{t}, \bar{i_t}) \quad \text{and} \quad \mathfrak{A} \models \mathsf{C}_{\tau_t(x)}(\bar{t}, \bar{x}) \text{ for every cell } x. $$
For $t = 0$ this is $\iota$, since the value of $\bar{x}$ for $x \ge n$ differs from those of $\bar{0}, \dots, \overline{n - 1}$. For the step from $t$ to $t + 1$, apply the formula of $\rho$ for the row that $M$ uses, with $\bar{t}$ for $t$ and the numeral of the head position. It gives the new state and head, the new symbol at the head, and, through $F$ and the distinct values of the numerals, the old symbol at every other cell. At $t = T$ the pair $q_T, \tau_T(i_T)$ has no row, so $\eta$ holds with $\bar{T}$ and $\bar{i_T}$. So every structure satisfies $\sigma_w$.

Let the run not halt. Take the intended structure with universe $\mathbb{N}$ and with $\mathsf{Q}_q$ and $\mathsf{C}_a$ read off the run, which goes on for every $t$. It satisfies $\alpha$ and $\iota$. It satisfies each formula of $\rho$: if $\mathsf{Q}_q(t, x)$ and $\mathsf{C}_a(t, x)$ hold, then after $t$ steps the machine is in $q$ on cell $x$, reading $a$, and the row for $q, a$ describes step $t + 1$. It does not satisfy $\eta$, since at no time does the machine meet a pair without a row. So $\sigma_w$ is false in it, and not valid.
:::

::: theorem thm:rice-church (Church, Turing) {lean="none: the statement uses a numbering of first order sentences, which Mathlib does not have"}
There is a finite language $\mathcal{L}$ such that the set of valid sentences of $\mathcal{L}$ is not decidable, and $K$ is m-reducible to it. This proves @thm:henk-church.
:::

::: proof
Let $M$ be a one-way machine that halts on $1^e$ exactly when $e \in K$, from the machine $M_K$ of @thm:rice-pcp and @thm:turm-one-way. The map $e \mapsto \sigma_{1^e}$, with sentences coded by numbers, is computable, and by @prop:rice-tableau-sentence it reduces $K$ to the valid sentences of the finite language $\mathcal{L}_M$.
:::

The language needs only binary relation symbols, one unary function symbol and a constant. Church's own proof in 1936 went through the lambda calculus, and Turing's in the same year through his machines.

## Proofs and their search

Church's theorem does not make proofs hard to check. By @prop:henk-listable a program lists the valid sentences, by running a checker on every string. Checking a given proof is decidable, and a proof assistant such as Lean does exactly this. Finding a proof is the hard part. A program that searches for a proof of $\sigma$ halts when $\sigma$ is valid, but when it has not halted yet, it cannot know whether $\sigma$ is invalid or the proof is long. With @prop:henk-listable, the theorem shows that the sentences that are not valid cannot be listed. Chapter 8 names these two kinds of sets.

::: check chk:rice-church
1. Why does $\alpha$ need $\neg (S(x) = 0)$? Give a structure with one element that satisfies the rest of $\alpha$.
2. Write the formula of $\rho$ for the row $A, \sqcup \mapsto 1, \mathrm{R}, B$ of the busy beaver.
3. Without $F$, would $\sigma_w$ still be valid for a machine that halts? Would it still fail to be valid for one that does not?
:::
