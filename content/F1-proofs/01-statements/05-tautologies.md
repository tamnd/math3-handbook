---
title: Tautologies and valid arguments
---

Some formulas are true in every row of their truth table, whatever their letters say. The simplest one is $p \vee \neg p$: "it rains or it does not rain". It gives no news about the weather, but it can never be false.

| $p$ | $\neg p$ | $p \vee \neg p$ | $p \wedge \neg p$ |
| --- | --- | --- | --- |
| T | F | T | F |
| F | T | T | F |

The last column shows the opposite case: $p \wedge \neg p$, "it rains and it does not rain", is false in every row.

::: definition def:tautology (Tautology)
A formula is a **tautology** when it is true in every row of its truth table. A formula is a **contradiction** when it is false in every row of its truth table.
:::

::: lean def:tautology
:::

So $p \vee \neg p$ is a tautology, and $p \wedge \neg p$ is a contradiction. Most formulas are neither: $p \Rightarrow q$ is true in three rows and false in one. A formula is a tautology exactly when its negation is a contradiction, because $\neg$ changes each T in the last column to F.

Tautologies and equivalences are two views of one idea. By the definition of $\Leftrightarrow$, the formula $A \Leftrightarrow B$ is true in a row exactly when $A$ and $B$ have the same value in that row. So $A \equiv B$ holds exactly when $A \Leftrightarrow B$ is a tautology. The Go program of @sec:not-and-or tests an equivalence in this way.

::: example ex:stmt-tautologies (Three tautologies)
1. The law of the excluded middle $p \vee \neg p$: each statement is true or false.
2. $(p \wedge q) \Rightarrow p$. Its hypothesis is true only in the first row, where $p$ is true too. In the other rows the hypothesis is false, so the implication is true.
3. $p \Rightarrow (p \vee q)$. In the rows where $p$ is true, $p \vee q$ is true too. In the other rows the hypothesis is false.
:::

## Valid arguments

An argument starts from some statements, its premises, and ends with a statement, its conclusion. Here is one about whole numbers:

> If $n$ is divisible by 6, then $n$ is even. The number $n$ is divisible by 6. So $n$ is even.

We trust this argument without knowing $n$. Its form is "$p \Rightarrow q$, and $p$, so $q$", and the form is all that matters. For any statements $p$ and $q$, if both premises are true, the conclusion is true too. The next definition makes this precise.

::: definition def:stmt-valid-argument (Valid argument)
An argument with premises $A_1, \dots, A_n$ and conclusion $B$ is a **valid argument** when $B$ is true in each row of the truth table where all of $A_1, \dots, A_n$ are true. In other words, the formula $(A_1 \wedge \dots \wedge A_n) \Rightarrow B$ is a tautology.
:::

::: lean def:stmt-valid-argument
:::

A valid argument does not promise a true conclusion. It promises a true conclusion only when the premises are true. "If 7 is even, then 49 is even; 7 is even; so 49 is even" is valid, and its conclusion is false, because its second premise is false. This split is the frame of every proof: the logic must be valid, and the facts we start from must be true.

To test an argument, write one table with columns for all the premises and the conclusion. Mark the rows where all premises are true. The argument is valid when the conclusion is true in each marked row. Here is the table for "$p \Rightarrow q$, and $p$, so $q$":

| $p$ | $q$ | premise $p \Rightarrow q$ | premise $p$ | conclusion $q$ |
| --- | --- | --- | --- | --- |
| T | T | T | T | T |
| T | F | F | T | F |
| F | T | T | F | T |
| F | F | T | F | F |

Both premises are true only in the first row, and there the conclusion is true. So the argument is valid.

::: proposition prop:stmt-argument-forms (Three valid forms)
Let $p$, $q$ and $r$ be statements. The following three argument forms are valid.

1. **Modus ponens**: from $p \Rightarrow q$ and $p$, conclude $q$.
2. **Modus tollens**: from $p \Rightarrow q$ and $\neg q$, conclude $\neg p$.
3. The chain rule: from $p \Rightarrow q$ and $q \Rightarrow r$, conclude $p \Rightarrow r$.
:::

::: proof
1. The table above proves it.
2. The premise $\neg q$ is true only in the rows where $q$ is F, the second and the fourth row of the table above. In the second row $p \Rightarrow q$ is F. So both premises are true only in the fourth row, where $p$ is F and the conclusion $\neg p$ is true.
3. Suppose that a row makes the conclusion $p \Rightarrow r$ false. Then $p$ is T and $r$ is F in that row. If $q$ is T in that row, the premise $q \Rightarrow r$ is F. If $q$ is F, the premise $p \Rightarrow q$ is F. So no row makes both premises true and the conclusion false, and the argument is valid.
:::

::: lean prop:stmt-argument-forms
:::

The proof of part 3 does not look at all eight rows. It looks for a row that would show that the argument is not valid, and it shows that no such row exists. Chapter 3 uses this idea for proofs about numbers. @fig:stmt-argument-forms draws the first two forms.

::: figure fig:stmt-argument-forms {fig=f1-argument-forms width=1}
Modus ponens (a) and modus tollens (b). In both, the arrow is the premise $p \Rightarrow q$. In (a) we know the start of the arrow and get its end. In (b) we know that the end fails, and so the start fails too.
:::

The names are Latin. Modus ponens is "the way that puts": we put $p$, and we get $q$. Modus tollens is "the way that takes away": we take away $q$, and $p$ goes too. Modus tollens is modus ponens for the contrapositive $\neg q \Rightarrow \neg p$ of @prop:contrapositive.

::: example ex:stmt-valid-numbers (Arguments about numbers)
1. "If $x > 3$, then $x^2 > 9$. We know $x^2 \le 9$. So $x \le 3$." This is modus tollens, with $p$ "$x > 3$" and $q$ "$x^2 > 9$". It is valid.
2. "If $n$ is divisible by 4, then $n$ is divisible by 2. If $n$ is divisible by 2, then $n^2$ is divisible by 4. So if $n$ is divisible by 4, then $n^2$ is divisible by 4." This is the chain rule. It is valid.
:::

Two arguments look like these forms but are not valid. A row of the table where all premises are true and the conclusion is false shows that an argument is not valid.

::: pitfall pit:stmt-affirm-consequent (Affirming the conclusion)
"If $n$ is divisible by 6, then $n$ is even. The number $n$ is even. So $n$ is divisible by 6." The form is "$p \Rightarrow q$, and $q$, so $p$", and it is not valid. In the row where $p$ is F and $q$ is T, both premises are true and the conclusion is false. The number $n = 4$ is such a case. The error confuses the implication with its converse.
:::

::: pitfall pit:stmt-deny-antecedent (Denying the hypothesis)
"If $n$ is divisible by 6, then $n$ is even. The number $n$ is not divisible by 6. So $n$ is not even." The form is "$p \Rightarrow q$, and $\neg p$, so $\neg q$", and the same row, $p$ F and $q$ T, shows that it is not valid. Again $n = 4$ is a case. The error confuses the implication with its inverse.
:::

## The answer to the card puzzle

Now we can solve the puzzle that opened the chapter. For each card, let $p$ be "the card has a vowel on one side" and $q$ be "the card has an even number on the other side". The rule claims $p \Rightarrow q$ for each card, and it fails for a card exactly when that card has $p$ true and $q$ false: a vowel with an odd number.

1. The card E shows a vowel, so $p$ is true. If its hidden number is odd, the rule fails. You must turn it over.
2. The card K shows a consonant, so $p$ is false, and $p \Rightarrow q$ is true whatever the hidden number is. You can leave it.
3. The card 4 shows an even number, so $q$ is true, and $p \Rightarrow q$ is true whatever the hidden letter is. You can leave it. Turning it over is the error of @pit:stmt-affirm-consequent.
4. The card 7 shows an odd number, so $q$ is false. If its hidden letter is a vowel, the rule fails. You must turn it over. This is modus tollens: if the rule holds, the card 7 has no vowel.

So the answer is the cards E and 7. Wason found that few people turned over the card 7 [@wason1968]. They checked that the rule works where it speaks, but they did not look for the one case that could break it. In mathematics this second habit matters most: to test a claim "if $p$, then $q$", look for a case with $p$ true and $q$ false.

::: check chk:stmt-tautologies
1. Is $(p \Rightarrow q) \vee (q \Rightarrow p)$ a tautology, a contradiction or neither?
2. Is the argument "$p \vee q$, and $\neg p$, so $q$" valid?
3. "If the function is a polynomial, then it is continuous. The function is not continuous. So it is not a polynomial." Name the form of this argument.
4. A rule says "if a person drinks beer, the person is at least 18 years old". At a table you see four people: one drinks beer, one drinks juice, one is 25, and one is 16. Whose drink or age must you check?
:::
