---
title: Exercises
---

::: exercise exr:stmt-which-statements {level=1}
Which of these sentences are statements? Give the truth value of each statement.

1. $2^{10} > 1000$.
2. Is 91 a prime number?
3. 91 is a prime number.
4. $x^2 + 1 > 0$ for each real number $x$.
5. $x^2 + 1 = 0$.
6. Add 5 to both sides.
7. Each even number greater than 2 is a sum of two primes.
:::

::: exercise exr:stmt-truth-tables {level=1}
Write the truth table of each formula. Say which formulas are tautologies and which are contradictions.

1. $p \wedge \neg q$.
2. $\neg(p \vee q) \vee p$.
3. $p \Rightarrow (q \Rightarrow p)$.
4. $(p \Rightarrow q) \wedge (p \wedge \neg q)$.
5. $(p \Rightarrow q) \wedge (q \Rightarrow r)$.
:::

::: exercise exr:stmt-translate {level=1}
Let $p$ be "$x > 0$", $q$ be "$y > 0$" and $r$ be "$xy > 0$", for real numbers $x$ and $y$. Write each sentence as a formula.

1. $x$ and $y$ are both positive.
2. At least one of $x$ and $y$ is not positive.
3. If $x$ and $y$ are positive, then $xy$ is positive.
4. $xy$ is positive only if $x$ is positive.
5. $x$ is positive unless $xy$ is not positive.
6. $x$ is positive or $y$ is positive, but not both.
:::

::: exercise exr:stmt-to-english {level=1}
Let $p$ be "the train is late" and $q$ be "I take the bus". Write each formula as a sentence of plain English.

1. $\neg p \wedge q$.
2. $p \Rightarrow q$.
3. $\neg q \Rightarrow \neg p$.
4. $q \Rightarrow p$.
5. $\neg(p \vee q)$.
6. $p \Leftrightarrow q$.

Which of these formulas say the same thing?
:::

::: exercise exr:stmt-negate {level=1}
Write the negation of each statement without the words "it is not true that". Use De Morgan's laws and @ex:stmt-negate-implication.

1. 12 is divisible by 3 and by 5.
2. $x \le 0$ or $x \ge 1$.
3. If it rains, the match is cancelled.
4. The number is prime and odd.
5. If $n$ is even, then $n^2$ is even.
:::

::: exercise exr:stmt-converse-contrapositive {level=1}
For each implication about an integer $n$, write the converse and the contrapositive. Decide which of the three statements are true for each integer $n$, and give a value of $n$ that shows each false one.

1. If $n > 5$, then $n > 3$.
2. If $n$ is divisible by 10, then $n$ is divisible by 5.
3. If $n^2 = 4$, then $n = 2$.
:::

::: exercise exr:stmt-lean-read {level=1 lean=true}
Here are four lines of Lean.

```lean
theorem t1 (p q : Prop) (hp : p) (hq : q) : p ∧ q := ⟨hp, hq⟩
theorem t2 (p q r : Prop) (h : p ∧ q ∧ r) : r := h.2.2
example : 10 - 3 = 7 := rfl
example (p q : Prop) (hq : q) (hpq : p → q) : p := hpq hq
```

1. For `t1` and `t2`, name the hypotheses and write the statement in the symbols of this book.
2. Lean reads `p ∧ q ∧ r` as `p ∧ (q ∧ r)`. Explain why `h.2.2` is a proof of `r`.
3. Lean rejects one of the four lines. Which one, and why? Which error of @sec:tautologies does it make?
:::

::: exercise exr:stmt-laws-proof {level=2}
Prove each equivalence twice: once by a truth table, and once by a chain of laws from @sec:equivalence.

1. $p \vee (p \wedge q) \equiv p$. (For the chain, first show $p \equiv p \wedge (q \vee \neg q)$.)
2. $\neg(p \Rightarrow q) \vee q \equiv p \vee q$.
3. $(p \Rightarrow r) \wedge (q \Rightarrow r) \equiv (p \vee q) \Rightarrow r$.
4. $p \Leftrightarrow q \equiv \neg p \Leftrightarrow \neg q$.
:::

::: exercise exr:stmt-second-distributive {level=2}
1. Write the truth table with eight rows that proves the second distributive law $p \vee (q \wedge r) \equiv (p \vee q) \wedge (p \vee r)$.
2. Derive the second law from the first by De Morgan's laws: negate both sides, and replace each letter by its negation.
3. Find real numbers $a$, $b$, $c$ with $a + bc \ne (a + b)(a + c)$, and find the condition on $a$, $b$, $c$ for equality.
:::

::: exercise exr:stmt-xor {level=2}
Write $p \oplus q$ for the exclusive or of @ex:stmt-xor-table, which is true when exactly one of $p$ and $q$ is true.

1. Prove that $p \oplus q \equiv \neg(p \Leftrightarrow q)$.
2. Prove that $(p \oplus q) \oplus r \equiv p \oplus (q \oplus r)$. When is this formula true?
3. Show that $p \oplus p$ is a contradiction and that $(p \oplus q) \oplus q \equiv p$.
4. Show that $\wedge$ distributes over $\oplus$: $p \wedge (q \oplus r) \equiv (p \wedge q) \oplus (p \wedge r)$. Does $\vee$ distribute over $\oplus$?
:::

::: exercise exr:stmt-implication-brackets {level=2}
1. Show that $(p \Rightarrow q) \Rightarrow r$ and $p \Rightarrow (q \Rightarrow r)$ are not logically equivalent. So the brackets in a chain of arrows matter.
2. Prove that $p \Rightarrow (q \Rightarrow r) \equiv (p \wedge q) \Rightarrow r$.
3. Prove that $p \Rightarrow (q \wedge r) \equiv (p \Rightarrow q) \wedge (p \Rightarrow r)$.
4. Is $(p \vee q) \Rightarrow r$ equivalent to $(p \Rightarrow r) \vee (q \Rightarrow r)$?
:::

::: exercise exr:stmt-valid-or-not {level=2}
Decide whether each argument is valid. For a valid argument, name a form of @prop:stmt-argument-forms that it uses or give a table. For an argument that is not valid, give a row of the table that shows it.

1. $p \vee q$ and $\neg q$, so $p$.
2. $p \Rightarrow q$, $q \Rightarrow r$ and $\neg r$, so $\neg p$.
3. $p \Rightarrow q$ and $\neg p \Rightarrow q$, so $q$.
4. $p \Rightarrow q$ and $p \Rightarrow r$, so $q \Rightarrow r$.
5. If the number is divisible by 9, then it is divisible by 3. The number is not divisible by 9. So it is not divisible by 3.
:::

::: exercise exr:stmt-count-tables {level=2}
1. The last column of a truth table with the letters $p$ and $q$ is a list of four values T or F. How many different last columns are there?
2. For each possible last column, give a formula with this table. (Several of them are in this chapter.)
3. How many different last columns does a truth table with $n$ letters have? Compute the number for $n = 3$ and $n = 5$.
:::

::: exercise exr:stmt-go-laws {level=2 compute=true}
Use the Go package `truthtable` of @sec:not-and-or. Its function `Equivalent` tests whether two formulas, written with `~ & | -> <->`, are logically equivalent.

1. Test the laws of @prop:stmt-laws and @exr:stmt-laws-proof with it.
2. Let $c_1$ and $c_2$ be connectives among $\wedge$, $\vee$, $\Rightarrow$. Write a program that tests, for each of the nine pairs, whether $p \mathbin{c_1} (q \mathbin{c_2} r) \equiv (p \mathbin{c_1} q) \mathbin{c_2} r$. Explain each pair that passes with the laws of this chapter.
:::

::: exercise exr:stmt-lean-change {level=2 lean=true}
Write a line of Lean for each statement, in the style of @sec:lean. Use `h.1`, `h.2`, angle brackets, and machines that take a proof as input.

1. For statements $p$ and $q$: if $p \wedge q$, then $p$.
2. The chain rule: from `hpq : p → q`, `hqr : q → r` and `hp : p`, a proof of `r`.
3. From `hpq : p → q` and `hpr : p → r`, a proof of `p → q ∧ r`. (Use `fun hp => ...`.)
4. Explain in words why each of your lines is a correct proof.
:::

::: exercise exr:stmt-dnf {level=3}
A formula is in disjunctive normal form when it is an "or" of terms, and each term is an "and" of letters and negated letters, such as $(p \wedge \neg q) \vee (\neg p \wedge q \wedge r)$.

1. Write $p \Leftrightarrow q$ and $p \oplus q$ in disjunctive normal form.
2. Find a formula in disjunctive normal form for the table with three letters that is T exactly in the rows where at least two of the letters are T.
3. Prove that each truth table, with any number of letters, is the table of a formula in disjunctive normal form. What do you do with a table that has no T in its last column?
:::

::: exercise exr:stmt-complete-sets {level=3}
A set of connectives is complete when each truth table is the table of a formula that uses only these connectives.

1. Use @exr:stmt-dnf and De Morgan's laws to prove that $\{\neg, \wedge\}$ is complete, and that $\{\neg, \vee\}$ is complete.
2. Prove that $\{\neg, \Rightarrow\}$ is complete.
3. Prove that $\{\wedge, \vee\}$ is not complete. Show that each formula with only $\wedge$ and $\vee$ is true in the row where all letters are T.
4. Is $\{\wedge, \vee, \Rightarrow\}$ complete?
:::

::: exercise exr:stmt-nand {level=3}
Write $p \uparrow q$ for $\neg(p \wedge q)$, "not both", and $p \downarrow q$ for $\neg(p \vee q)$, "neither ... nor".

1. Express $\neg p$, $p \wedge q$ and $p \vee q$ with $\uparrow$ only.
2. Deduce from @exr:stmt-complete-sets that $\{\uparrow\}$ is complete. Prove the same for $\{\downarrow\}$.
3. Show that no other connective with two letters is complete on its own. (Look at the rows where all letters are T and where all letters are F.)
:::

::: exercise exr:stmt-knights-knaves {level=4 source=smullyan1978}
On an island each person is a knight, who always tells the truth, or a knave, who always lies. Let $a$ be the statement "A is a knight". A sentence $S$ said by A gives the equivalence $a \Leftrightarrow S$, which must be true.

1. A says: "At least one of us two is a knave." What are A and B?
2. A says: "We are both knaves." What are A and B?
3. A says: "I am a knave or B is a knight." What are A and B?
4. You stand at a fork of the road with one islander, and you do not know whether the islander is a knight or a knave. One road leads to the village. Find one question with the answer yes or no that tells you the road. Prove with a truth table that your question works.

Smullyan builds a whole book of puzzles from this island [@smullyan1978, Chapter 3].
:::

## Talk about it

- Explain to a friend why "if pigs can fly, then $1 = 2$" is a true statement. Use the promise of @fig:stmt-promise-cases.
- Find three sentences in a newspaper, a law or an advertisement that use "if", "only if" or "unless". Write each as a formula, and discuss whether the writer meant the converse too.
- Discuss with a partner the difference between "logically equivalent" and "equal". Is $p \wedge q$ the same formula as $q \wedge p$?
- Try the card puzzle of the opening on a friend who has not read this chapter, and then the version with the drinking age. Which one is easier for them, and why?
- Type the lines of @sec:lean into the Lean web editor, change one symbol in each, and look at the messages that Lean gives.
