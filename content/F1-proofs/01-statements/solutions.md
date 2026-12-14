---
title: Solutions
---

## Check yourself

::: answer chk:stmt-statements
1. (a) A statement, false. (b) Not a statement: its truth depends on $x$. (c) Not a statement: a command. (d) A statement, false: there are infinitely many primes. (e) A statement, true: 10 is a multiple of 5.
2. For $x = 3$: $9 - 15 + 6 = 0$, a true statement. For $x = 4$: $16 - 20 + 6 = 2$, so the statement is false.
3. For example: "each even number greater than 2 is a sum of two primes", or "there are infinitely many primes $p$ such that $p + 2$ is also prime".
:::

::: answer chk:stmt-not-and-or
1. $p$ is F and $q$ is T. So $\neg p$ is T, $p \wedge q$ is F, $p \vee q$ is T, and $\neg p \wedge \neg q$ is F.
2. $2^4 = 16$ rows. The first three are T T T T, T T T F, T T F T, and the last one is F F F F (in the order $p, q, r, s$).
3. In the rows T T, T F, F T, F F the values are T, F, T, T.
4. "$1 \le x \le 2$" is $\neg(x < 1) \wedge \neg(x > 2)$. Its negation is $(x < 1) \vee (x > 2)$, by De Morgan's law of @sec:equivalence or by the table of $\wedge$.
:::

::: answer chk:stmt-if-then
1. "If $3 < 2$, then $3 = 5$" is true, because its hypothesis is false. "$3 < 2$ if and only if $3 = 5$" is true, because both parts are false.
2. "If a triangle is equilateral, then it is isosceles." This is true. The converse "if a triangle is isosceles, then it is equilateral" is false: the triangle with sides 2, 2, 3 is isosceles and not equilateral.
3. $p$ false and $q$ true.
4. No. The promise is "if you get dessert, then you finished your plate". Its hypothesis, "you get dessert", is false, so the promise was kept.
:::

::: answer chk:stmt-equivalence
1. $x \le 0$ or $y \le 0$.
2. Contrapositive: "if a whole number is not divisible by 5, then it does not end in 5". It is true, as the implication is. Converse: "if a whole number is divisible by 5, then it ends in 5". It is false: 10 is divisible by 5 and ends in 0.
3. $\neg(p \vee \neg q) \equiv \neg p \wedge \neg\neg q \equiv \neg p \wedge q$, by De Morgan's law and double negation.
4. No. In the row where $p$ is F and $q$ is T, $p \Rightarrow q$ is T and $\neg p \Rightarrow \neg q$ is F.
:::

::: answer chk:stmt-tautologies
1. A tautology. The first part $p \Rightarrow q$ is false only when $p$ is T and $q$ is F, and in that row the second part $q \Rightarrow p$ is true.
2. Valid. The premise $\neg p$ is true only when $p$ is F, and then $p \vee q$ is true only when $q$ is T.
3. Modus tollens.
4. The beer drinker (check the age) and the person of 16 (check the drink). The juice drinker and the person of 25 cannot break the rule.
:::

::: answer chk:stmt-lean
1. The name is `mp_example`. The hypotheses are `p q : Prop` (two statements), `hp : p` and `hpq : p → q`. The statement is `q`, and the proof is `hpq hp`.
2. For statements $p$ and $q$: if $p \wedge q$, then $p$. In symbols, $(p \wedge q) \Rightarrow p$.
3. Lean accepts the first line, because $3 + 4$ computes to 7. It rejects the second line.
:::

## Exercises

::: solution exr:stmt-which-statements
1. A statement, true: $2^{10} = 1024$.
2. Not a statement: a question.
3. A statement, false: $91 = 7 \cdot 13$.
4. A statement, true: $x^2 \ge 0$, so $x^2 + 1 \ge 1$.
5. Not a statement: an open sentence with the letter $x$.
6. Not a statement: a command.
7. A statement. It is Goldbach's conjecture, and nobody knows its truth value.
:::

::: solution exr:stmt-truth-tables
We give the last column in the order of the rows of @sec:not-and-or.

1. F, T, F, F. Neither.
2. T, T, F, T. Neither.
3. T, T, T, T. A tautology: when $p$ is T, the inner implication $q \Rightarrow p$ is T.
4. F, F, F, F. A contradiction: the second part is true only in the row T F, where the first part is false.
5. With three letters, from T T T to F F F: T, F, F, F, T, F, T, T. Neither.
:::

::: solution exr:stmt-translate
1. $p \wedge q$.
2. $\neg p \vee \neg q$, which is equivalent to $\neg(p \wedge q)$.
3. $(p \wedge q) \Rightarrow r$.
4. $r \Rightarrow p$.
5. "$A$ unless $B$" means "if not $B$, then $A$". Here $B$ is $\neg r$, so the formula is $\neg\neg r \Rightarrow p$, that is, $r \Rightarrow p$. It says the same as item 4.
6. $(p \vee q) \wedge \neg(p \wedge q)$.
:::

::: solution exr:stmt-to-english
1. The train is not late, and I take the bus.
2. If the train is late, I take the bus.
3. If I do not take the bus, the train is not late.
4. If I take the bus, the train is late. (I take the bus only if the train is late.)
5. The train is not late, and I do not take the bus. (Neither is the train late nor do I take the bus.)
6. I take the bus if and only if the train is late.

Items 2 and 3 say the same thing: they are an implication and its contrapositive.
:::

::: solution exr:stmt-negate
1. 12 is not divisible by 3, or 12 is not divisible by 5. (This is true.)
2. $x > 0$ and $x < 1$, that is, $0 < x < 1$.
3. It rains, and the match is not cancelled.
4. The number is not prime, or it is even.
5. $n$ is even, and $n^2$ is odd.
:::

::: solution exr:stmt-converse-contrapositive
1. Converse: if $n > 3$, then $n > 5$. Contrapositive: if $n \le 3$, then $n \le 5$. The implication and the contrapositive are true. The converse fails for $n = 4$.
2. Converse: if $n$ is divisible by 5, then $n$ is divisible by 10. Contrapositive: if $n$ is not divisible by 5, then $n$ is not divisible by 10. The implication and the contrapositive are true. The converse fails for $n = 5$.
3. Converse: if $n = 2$, then $n^2 = 4$. Contrapositive: if $n \ne 2$, then $n^2 \ne 4$. The converse is true. The implication and the contrapositive both fail for $n = -2$, as @prop:contrapositive predicts.
:::

::: solution exr:stmt-lean-read
1. For `t1` the hypotheses are the statements `p` and `q` and the proofs `hp : p` and `hq : q`. The statement is $p \wedge q$: from $p$ and $q$ we get $p \wedge q$. For `t2` the hypotheses are the statements `p`, `q`, `r` and `h : p ∧ q ∧ r`. The statement is $r$: in symbols, $(p \wedge (q \wedge r)) \Rightarrow r$.
2. `h` proves `p ∧ (q ∧ r)`, so `h.2` proves the second part `q ∧ r`, and `h.2.2` proves its second part `r`.
3. Lean rejects the last line. The machine `hpq` turns a proof of `p` into a proof of `q`, but here it gets a proof of `q`, and the line claims `p`. The argument "$p \Rightarrow q$ and $q$, so $p$" is the error of @pit:stmt-affirm-consequent, and it is not valid, so no proof can work. The line `10 - 3 = 7` is accepted, because $10 - 3$ computes to 7.
:::

::: solution exr:stmt-laws-proof
1. The table of $p \vee (p \wedge q)$ is T, T, F, F, the same as the column of $p$. For the chain, $q \vee \neg q$ is T in each row, so $p \wedge (q \vee \neg q)$ has the value of $p$ in each row, and $p \equiv p \wedge (q \vee \neg q)$. Then
$$ \begin{aligned} p \vee (p \wedge q) &\equiv (p \wedge (q \vee \neg q)) \vee (p \wedge q) \\ &\equiv ((p \wedge q) \vee (p \wedge \neg q)) \vee (p \wedge q) && \text{first distributive law} \\ &\equiv (p \wedge q) \vee (p \wedge \neg q) && \text{commutative, associative, idempotent laws} \\ &\equiv p \wedge (q \vee \neg q) \equiv p && \text{first distributive law.} \end{aligned} $$
2. Both sides have the table T, T, T, F. By @ex:stmt-negate-implication and the second distributive law, $\neg(p \Rightarrow q) \vee q \equiv (p \wedge \neg q) \vee q \equiv (p \vee q) \wedge (\neg q \vee q)$. As in item 1, $\neg q \vee q$ is T in each row, so this is equivalent to $p \vee q$.
3. Both sides are false exactly in the rows T T F, T F F and F T F, where $r$ is false and $p$ or $q$ is true. The chain: $(p \Rightarrow r) \wedge (q \Rightarrow r) \equiv (\neg p \vee r) \wedge (\neg q \vee r) \equiv (\neg p \wedge \neg q) \vee r \equiv \neg(p \vee q) \vee r \equiv (p \vee q) \Rightarrow r$, by @prop:implication-as-or, the second distributive law with the commutative law, De Morgan's law, and @prop:implication-as-or again.
4. Both sides are true exactly in the rows T T and F F. The chain: $\neg p \Leftrightarrow \neg q \equiv (\neg p \Rightarrow \neg q) \wedge (\neg q \Rightarrow \neg p) \equiv (q \Rightarrow p) \wedge (p \Rightarrow q) \equiv p \Leftrightarrow q$, by @prop:stmt-iff-two-implications, @prop:contrapositive twice, and the commutative law.
:::

::: solution exr:stmt-second-distributive
1. In the rows T T T to F F F, $q \wedge r$ is T, F, F, F, T, F, F, F. So $p \vee (q \wedge r)$ is T, T, T, T, T, F, F, F. The columns $p \vee q$ and $p \vee r$ are T, T, T, T, T, T, F, F and T, T, T, T, T, F, T, F, and their conjunction is T, T, T, T, T, F, F, F. The two columns agree.
2. By De Morgan's laws, $\neg(p \vee (q \wedge r)) \equiv \neg p \wedge (\neg q \vee \neg r)$ and $\neg((p \vee q) \wedge (p \vee r)) \equiv (\neg p \wedge \neg q) \vee (\neg p \wedge \neg r)$. These two are equivalent by the first distributive law with $\neg p$, $\neg q$, $\neg r$ in place of $p$, $q$, $r$. Two formulas whose negations agree in every row agree in every row, so the second law holds.
3. For $a = b = c = 1$: $a + bc = 2$ and $(a + b)(a + c) = 4$. In general $(a + b)(a + c) = a^2 + ab + ac + bc$, so equality holds exactly when $a^2 + ab + ac = a$, that is, $a(a + b + c - 1) = 0$: when $a = 0$ or $a + b + c = 1$.
:::

::: solution exr:stmt-xor
1. $p \oplus q$ is F, T, T, F and $p \Leftrightarrow q$ is T, F, F, T. Each value of one column is the negation of the other.
2. The formula $p \oplus q$ is T exactly when one of $p$, $q$ is T, and $\oplus\, r$ changes the value exactly when $r$ is T. So $(p \oplus q) \oplus r$ is T exactly when an odd number of the three letters is T. The same argument works for $p \oplus (q \oplus r)$. Both columns are T, F, F, T, F, T, T, F in the rows T T T to F F F.
3. $p \oplus p$ compares $p$ with itself, so it is F in both rows. Next, $p \oplus$ F has the value of $p$, and $p \oplus$ T has the value of $\neg p$. If $q$ is F, $(p \oplus q) \oplus q$ is $p$. If $q$ is T, it is $\neg\neg p$, which is $p$.
4. If $p$ is F, both sides are F. If $p$ is T, both sides have the value of $q \oplus r$. So $\wedge$ distributes over $\oplus$. The operation $\vee$ does not: in the row T T T, $p \vee (q \oplus r)$ is T and $(p \vee q) \oplus (p \vee r)$ is T $\oplus$ T, which is F.
:::

::: solution exr:stmt-implication-brackets
1. In the row F T F, $(p \Rightarrow q) \Rightarrow r$ is T $\Rightarrow$ F, which is F, while $p \Rightarrow (q \Rightarrow r)$ is T, because $p$ is F.
2. $p \Rightarrow (q \Rightarrow r) \equiv \neg p \vee (\neg q \vee r) \equiv (\neg p \vee \neg q) \vee r \equiv \neg(p \wedge q) \vee r \equiv (p \wedge q) \Rightarrow r$, by @prop:implication-as-or twice, the associative law, De Morgan's law, and @prop:implication-as-or.
3. $p \Rightarrow (q \wedge r) \equiv \neg p \vee (q \wedge r) \equiv (\neg p \vee q) \wedge (\neg p \vee r) \equiv (p \Rightarrow q) \wedge (p \Rightarrow r)$, by the second distributive law.
4. No. In the row T F F, $(p \vee q) \Rightarrow r$ is F, while $(p \Rightarrow r) \vee (q \Rightarrow r)$ is F $\vee$ T, which is T. In fact $(p \Rightarrow r) \vee (q \Rightarrow r) \equiv \neg p \vee \neg q \vee r \equiv (p \wedge q) \Rightarrow r$.
:::

::: solution exr:stmt-valid-or-not
1. Valid. The premise $\neg q$ holds only when $q$ is F, and then $p \vee q$ holds only when $p$ is T.
2. Valid. The chain rule gives $p \Rightarrow r$ from the first two premises, and modus tollens with $\neg r$ gives $\neg p$.
3. Valid. Suppose that a row makes $q$ false. Then $p \Rightarrow q$ is true only if $p$ is F, and $\neg p \Rightarrow q$ is true only if $\neg p$ is F, that is, $p$ is T. Both cannot hold, so in each row where both premises are true, $q$ is true.
4. Not valid. In the row where $p$ is F, $q$ is T and $r$ is F, both premises are true, because $p$ is false, and $q \Rightarrow r$ is false.
5. Not valid. It denies the hypothesis (@pit:stmt-deny-antecedent). The number 3 is not divisible by 9, but it is divisible by 3.
:::

::: solution exr:stmt-count-tables
1. Each of the four rows gets T or F, so there are $2^4 = 16$ last columns.
2. The table after this list gives a formula for each last column. The column lists the values in the rows T T, T F, F T, F F.
3. A table with $n$ letters has $2^n$ rows, and each row gets T or F, so there are $2^{2^n}$ last columns. For $n = 3$ there are $2^8 = 256$, and for $n = 5$ there are $2^{32} = 4\,294\,967\,296$.

| Column | Formula | Column | Formula |
| --- | --- | --- | --- |
| T T T T | $p \vee \neg p$ | F T T T | $\neg(p \wedge q)$ |
| T T T F | $p \vee q$ | F T T F | $p \oplus q$ |
| T T F T | $q \Rightarrow p$ | F T F T | $\neg q$ |
| T T F F | $p$ | F T F F | $p \wedge \neg q$ |
| T F T T | $p \Rightarrow q$ | F F T T | $\neg p$ |
| T F T F | $q$ | F F T F | $\neg p \wedge q$ |
| T F F T | $p \Leftrightarrow q$ | F F F T | $\neg p \wedge \neg q$ |
| T F F F | $p \wedge q$ | F F F F | $p \wedge \neg p$ |
:::

::: solution exr:stmt-go-laws
1. Each call such as `Equivalent("~(p & q)", "~p | ~q")` returns `true`. The package tests do the same for the laws of @prop:stmt-laws.
2. A loop over the nine pairs builds the two strings, for example `"p -> (q | r)"` and `"(p -> q) | r"`, and calls `Equivalent`. Three pairs pass: $(\wedge, \wedge)$ and $(\vee, \vee)$, which are the associative laws, and $(\Rightarrow, \vee)$. The last one holds because $p \Rightarrow (q \vee r) \equiv \neg p \vee (q \vee r) \equiv (\neg p \vee q) \vee r \equiv (p \Rightarrow q) \vee r$.
:::

::: solution exr:stmt-lean-change
```lean
example (p q : Prop) (h : p ∧ q) : p := h.1

example (p q r : Prop) (hpq : p → q) (hqr : q → r) (hp : p) : r := hqr (hpq hp)

example (p q r : Prop) (hpq : p → q) (hpr : p → r) : p → q ∧ r :=
  fun hp => ⟨hpq hp, hpr hp⟩
```

In the first line, `h.1` is the first part of the pair `h`, a proof of `p`. In the second line, `hpq hp` is a proof of `q`, and the machine `hqr` turns it into a proof of `r`. In the third line, the statement is an implication, so the proof is a machine. Given a proof `hp` of `p`, it returns the pair of `hpq hp`, a proof of `q`, and `hpr hp`, a proof of `r`.
:::

::: hint exr:stmt-dnf
For each row of the table with a T, form the "and" of the letters that are T in that row and the negations of the letters that are F. This term is true in that row only. The "or" of these terms has the given table. For a table with no T, use $p \wedge \neg p$. For part 2, the formula $(p \wedge q) \vee (p \wedge r) \vee (q \wedge r)$ is shorter than the one the method gives.
:::

::: hint exr:stmt-complete-sets
Replace each $\vee$ in a disjunctive normal form by $A \vee B \equiv \neg(\neg A \wedge \neg B)$, and each $\wedge$ by $A \wedge B \equiv \neg(\neg A \vee \neg B)$. For $\{\neg, \Rightarrow\}$ use $A \vee B \equiv \neg A \Rightarrow B$. For part 3, build formulas step by step: a letter is T in the row of all T, and $\wedge$ and $\vee$ of two parts that are T give T. So no formula with only $\wedge$ and $\vee$ has the table of $\neg p$. The same argument settles part 4, because T $\Rightarrow$ T is T.
:::

::: hint exr:stmt-nand
$\neg p \equiv p \uparrow p$, $p \wedge q \equiv (p \uparrow q) \uparrow (p \uparrow q)$ and $p \vee q \equiv (p \uparrow p) \uparrow (q \uparrow q)$. For part 3, a complete connective $c$ must give F in the row T T, or else, as in @exr:stmt-complete-sets, every formula is T in the row of all T. In the same way it must give T in the row F F. That leaves four tables: two are $\uparrow$ and $\downarrow$, and the other two are $\neg p$ and $\neg q$, which build only formulas in one letter.
:::

::: hint exr:stmt-knights-knaves
In each puzzle, try $a$ true and $a$ false, and find the value of $b$ that makes $a \Leftrightarrow S$ true. The answers are: (1) A is a knight and B is a knave; (2) A is a knave and B is a knight; (3) both are knights. For part 4, let $k$ be "you are a knight" and $\ell$ be "the left road leads to the village", and ask "is $k \Leftrightarrow \ell$ true?". A knight answers yes when the question is true, and a knave answers yes when it is false. So the answer is yes exactly when $k \Leftrightarrow (k \Leftrightarrow \ell)$ is true, and this formula is equivalent to $\ell$.
:::
