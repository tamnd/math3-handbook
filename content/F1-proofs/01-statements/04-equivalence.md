---
title: Logical equivalence
---

Compare two sentences about a day: "it is not both cold and raining" and "it is not cold or it is not raining". With $p$ for "it is cold" and $q$ for "it is raining" they are $\neg(p \wedge q)$ and $\neg p \vee \neg q$. Here are their truth tables side by side:

| $p$ | $q$ | $p \wedge q$ | $\neg(p \wedge q)$ | $\neg p$ | $\neg q$ | $\neg p \vee \neg q$ |
| --- | --- | --- | --- | --- | --- | --- |
| T | T | T | F | F | F | F |
| T | F | F | T | F | T | T |
| F | T | F | T | T | F | T |
| F | F | F | T | T | T | T |

The fourth and the last column agree in every row. So whatever $p$ and $q$ say, and whatever their truth values are, the two formulas give the same truth value. They are two ways to write one statement.

::: definition def:logical-equivalence (Logical equivalence)
Two formulas $A$ and $B$ are **logically equivalent** when they have the same truth value in each row of the truth table of all the letters that occur in them. We then write $A \equiv B$.
:::

::: lean def:logical-equivalence
:::

The sign $\equiv$ is not a connective. $A \Leftrightarrow B$ is a formula, which is true in some rows and maybe false in others; $A \equiv B$ is a claim about the two formulas, which says that $A \Leftrightarrow B$ is true in every row. A logical equivalence is the logic version of an identity in algebra such as $(a + b)^2 = a^2 + 2ab + b^2$, which holds for all numbers $a$ and $b$.

::: proposition prop:de-morgan-logic (De Morgan's laws)
Let $p$ and $q$ be statements. Then
$$ \neg(p \wedge q) \equiv \neg p \vee \neg q \qquad\text{and}\qquad \neg(p \vee q) \equiv \neg p \wedge \neg q . $$
:::

::: proof
The table at the start of this section proves the first law. For the second law:

| $p$ | $q$ | $p \vee q$ | $\neg(p \vee q)$ | $\neg p$ | $\neg q$ | $\neg p \wedge \neg q$ |
| --- | --- | --- | --- | --- | --- | --- |
| T | T | T | F | F | F | F |
| T | F | T | F | F | T | F |
| F | T | T | F | T | F | F |
| F | F | F | T | T | T | T |

The fourth and the last column agree in every row.
:::

::: lean prop:de-morgan-logic
:::

In words: to negate an "and", negate both parts and change "and" to "or"; to negate an "or", negate both parts and change "or" to "and". The negation of "$x \ge 1$ and $x \le 2$" is "$x < 1$ or $x > 2$". The negation of "the number is even or prime" is "the number is odd and not prime".

## The laws of logic

De Morgan's laws are two of a short list of equivalences that we use all the time. Each one can be checked with a table, in the same way.

::: proposition prop:stmt-laws (Laws of logic)
Let $p$, $q$ and $r$ be statements.

1. Double negation: $\neg\neg p \equiv p$.
2. Commutative laws: $p \wedge q \equiv q \wedge p$ and $p \vee q \equiv q \vee p$.
3. Associative laws: $(p \wedge q) \wedge r \equiv p \wedge (q \wedge r)$ and $(p \vee q) \vee r \equiv p \vee (q \vee r)$.
4. Distributive laws: $p \wedge (q \vee r) \equiv (p \wedge q) \vee (p \wedge r)$ and $p \vee (q \wedge r) \equiv (p \vee q) \wedge (p \vee r)$.
5. Idempotent laws: $p \wedge p \equiv p$ and $p \vee p \equiv p$.
:::

::: proof
1. When $p$ is T, $\neg p$ is F and $\neg\neg p$ is T. When $p$ is F, $\neg p$ is T and $\neg\neg p$ is F. In both rows $\neg\neg p$ has the value of $p$.
2. The definitions of $\wedge$ and $\vee$ treat their two parts in the same way: "both are true" and "at least one is true" do not depend on the order.
3. Each side of the first law is true exactly when all three of $p$, $q$, $r$ are true. Each side of the second law is false exactly when all three are false.

For the idempotent laws (part 5), $p \wedge p$ is true when both parts are true, that is, when $p$ is true. $p \vee p$ is true when at least one part is true, that is, when $p$ is true.

For the distributive laws (part 4), the first law has this table, with eight rows for the three letters:

| $p$ | $q$ | $r$ | $q \vee r$ | $p \wedge (q \vee r)$ | $p \wedge q$ | $p \wedge r$ | $(p \wedge q) \vee (p \wedge r)$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T | T | T | T | T | T | T | T |
| T | T | F | T | T | T | F | T |
| T | F | T | T | T | F | T | T |
| T | F | F | F | F | F | F | F |
| F | T | T | T | F | F | F | F |
| F | T | F | T | F | F | F | F |
| F | F | T | T | F | F | F | F |
| F | F | F | F | F | F | F | F |

The fifth and the last column agree. The second law has a table of the same size, which @exr:stmt-second-distributive asks you to write.
:::

::: lean prop:stmt-laws
:::

The distributive laws look like the law $a(b + c) = ab + ac$ of numbers, with $\wedge$ for the product and $\vee$ for the sum. But logic has two of them, while numbers have only one: $a + bc = (a + b)(a + c)$ is false for most numbers.

Two rules let us use the laws inside larger formulas. Both hold because a law is true in every row, whatever the truth values of its letters are.

::: remark rem:stmt-substitution (Using a law inside a formula)
1. In a logical equivalence, we may replace a letter by any formula, the same formula at each place where the letter occurs. For example, the first law of De Morgan with $\neg r$ in place of $q$ gives $\neg(p \wedge \neg r) \equiv \neg p \vee \neg\neg r$.
2. If $A \equiv B$, and $A$ is a part of a larger formula, then we may replace that part by $B$, and the new formula is equivalent to the old one. For example, $\neg\neg r \equiv r$, so $\neg p \vee \neg\neg r \equiv \neg p \vee r$.
3. If $A \equiv B$ and $B \equiv C$, then $A \equiv C$. So we can write a chain $A \equiv B \equiv C \equiv \dots$ and read off the first and the last formula.
:::

## Implications in other forms

The implication has two forms without the arrow. Both are the source of many proofs in Chapter 3.

::: proposition prop:implication-as-or (An implication as an or)
Let $p$ and $q$ be statements. Then $p \Rightarrow q \equiv \neg p \vee q$.
:::

::: proof
| $p$ | $q$ | $p \Rightarrow q$ | $\neg p$ | $\neg p \vee q$ |
| --- | --- | --- | --- | --- |
| T | T | T | F | T |
| T | F | F | F | F |
| F | T | T | T | T |
| F | F | T | T | T |

The third and the last column agree in every row.
:::

::: lean prop:implication-as-or
:::

The proposition says what the promise of @sec:if-then claims: "it does not rain, or I take my umbrella". From it and the laws we get the negation of an implication. We write the steps as a chain, with the reason for each step on the right. The first step uses @prop:implication-as-or.

::: example ex:stmt-negate-implication (The negation of an implication)
$$ \begin{aligned} \neg(p \Rightarrow q) &\equiv \neg(\neg p \vee q) && \text{implication as an or} \\ &\equiv \neg\neg p \wedge \neg q && \text{De Morgan's law} \\ &\equiv p \wedge \neg q && \text{double negation.} \end{aligned} $$
So the negation of "if it rains, I take my umbrella" is "it rains and I do not take my umbrella", the one case of @fig:stmt-promise-cases that breaks the promise. The negation of an implication is not an implication.
:::

Now swap the two parts of $p \Rightarrow q$ and negate both. The result is the **contrapositive** $\neg q \Rightarrow \neg p$ of the implication $p \Rightarrow q$. The contrapositive of "if it rains, I take my umbrella" is "if I do not take my umbrella, it does not rain". It says the same thing in other words: whenever the umbrella stays at home, it was not raining, since rain with no umbrella cannot happen.

::: proposition prop:contrapositive (An implication and its contrapositive)
Let $p$ and $q$ be statements. Then $p \Rightarrow q \equiv \neg q \Rightarrow \neg p$.
:::

::: proof
We prove it by a chain of laws, which @fig:stmt-equivalence-chain draws. Here "implication as an or" names @prop:implication-as-or:
$$ \begin{aligned} p \Rightarrow q &\equiv \neg p \vee q && \text{implication as an or} \\ &\equiv q \vee \neg p && \text{commutative law} \\ &\equiv \neg\neg q \vee \neg p && \text{double negation} \\ &\equiv \neg q \Rightarrow \neg p && \text{implication as an or.} \end{aligned} $$
The last step uses @prop:implication-as-or from right to left, with $\neg q$ in place of $p$ and $\neg p$ in place of $q$ (@rem:stmt-substitution).
:::

::: lean prop:contrapositive
:::

::: figure fig:stmt-equivalence-chain {fig=f1-equivalence-chain width=1}
The proof of @prop:contrapositive as a chain. Each arrow is one law, and each formula is equivalent to the one before it, so the first formula is equivalent to the last.
:::

A proof by a chain of laws needs no table, and it shows why the two formulas agree. A table checks every row and needs no idea. Both are complete proofs. For a formula with many letters the chain is shorter: a table with five letters has 32 rows.

::: proposition prop:stmt-iff-two-implications (A biconditional as two implications)
Let $p$ and $q$ be statements. Then $p \Leftrightarrow q \equiv (p \Rightarrow q) \wedge (q \Rightarrow p)$.
:::

::: proof
| $p$ | $q$ | $p \Rightarrow q$ | $q \Rightarrow p$ | $(p \Rightarrow q) \wedge (q \Rightarrow p)$ | $p \Leftrightarrow q$ |
| --- | --- | --- | --- | --- | --- |
| T | T | T | T | T | T |
| T | F | F | T | F | F |
| F | T | T | F | F | F |
| F | F | T | T | T | T |

The last two columns agree in every row.
:::

::: lean prop:stmt-iff-two-implications
:::

This is how we prove a statement "$p$ if and only if $q$" in Chapter 3: we prove $p \Rightarrow q$, and then we prove $q \Rightarrow p$.

::: pitfall pit:stmt-four-implications
An implication $p \Rightarrow q$ has three relatives: the converse $q \Rightarrow p$, the contrapositive $\neg q \Rightarrow \neg p$, and the inverse $\neg p \Rightarrow \neg q$. Only the contrapositive is equivalent to the implication. The inverse is the contrapositive of the converse, so it is equivalent to the converse. For the integers: "if $n$ is divisible by 4, then $n$ is even" is true, and so is its contrapositive "if $n$ is odd, then $n$ is not divisible by 4". Its converse "if $n$ is even, then $n$ is divisible by 4" and its inverse "if $n$ is not divisible by 4, then $n$ is odd" both fail for $n = 6$.
:::

::: pitfall pit:stmt-negate-and-carelessly
The negation of "$p$ and $q$" is not "not $p$ and not $q$". The negation of "the number is even and greater than 10" is "the number is odd or at most 10". The number 4 makes the original statement false, but it is not odd.
:::

::: check chk:stmt-equivalence
1. Negate "$x > 0$ and $y > 0$" for real numbers $x$ and $y$, without the word "not".
2. Write the contrapositive and the converse of "if a whole number ends in 5, then it is divisible by 5". Which of the two is true?
3. Prove by a chain of laws that $\neg(p \vee \neg q) \equiv \neg p \wedge q$.
4. Is $p \Rightarrow q$ equivalent to $\neg p \Rightarrow \neg q$? Give a row of the truth table that decides.
:::
