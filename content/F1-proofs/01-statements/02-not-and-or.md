---
title: Not, and, or
---

A lamp hangs on a wire with two switches, $A$ and $B$. In the first circuit of @fig:stmt-switches the switches sit one after the other on the wire. The current reaches the lamp only when $A$ is closed and $B$ is closed. In the second circuit the wire splits into two branches, one through each switch. The current reaches the lamp when $A$ is closed or $B$ is closed, or both. Let $p$ be the statement "switch $A$ is closed" and $q$ the statement "switch $B$ is closed". The first lamp is on exactly when "$p$ and $q$" is true, the second exactly when "$p$ or $q$" is true. In each circuit, the state of the lamp depends only on the states of the two switches, and the four rows under each circuit list all the cases.

::: figure fig:stmt-switches {fig=f1-switches width=1}
Two switches and a lamp. (a) In series, the lamp is on only when both switches are closed: this is "and". (b) In parallel, the lamp is on when at least one switch is closed: this is "or". The rows under each circuit list the four states of the switches, with 1 for closed and on.
:::

The words "not", "and" and "or" work the same way on statements. From the statements "6 is even" and "6 is divisible by 4" we form "6 is even and 6 is divisible by 4". This new statement is false, and we know it from the truth values of its two parts (T and F) only, without a new look at the number 6.

::: definition def:connective (Connective)
A **connective** is a rule that makes a new statement from one or more given statements, such that the truth value of the new statement depends only on the truth values of the given ones. Let $p$ and $q$ be statements.

1. The **negation** of $p$ is the statement $\neg p$, read "not $p$". It is true when $p$ is false, and false when $p$ is true.
2. The **conjunction** of $p$ and $q$ is the statement $p \wedge q$, read "$p$ and $q$". It is true when both $p$ and $q$ are true, and false otherwise.
3. The **disjunction** of $p$ and $q$ is the statement $p \vee q$, read "$p$ or $q$". It is true when at least one of $p$ and $q$ is true, and false when both are false.
:::

::: lean def:connective
:::

A **truth table** lists the truth value of a statement for each choice of the truth values of its parts, one choice in each row. The tables of the three connectives are the clearest form of the definition:

| $p$ | $\neg p$ |
| --- | --- |
| T | F |
| F | T |

| $p$ | $q$ | $p \wedge q$ | $p \vee q$ |
| --- | --- | --- | --- |
| T | T | T | T |
| T | F | F | T |
| F | T | F | T |
| F | F | F | F |

The column of $p \wedge q$ is the series circuit of @fig:stmt-switches, and the column of $p \vee q$ is the parallel circuit, with T for 1 and F for 0. The symbol $\wedge$ looks like the letter A of "and" without its bar; the symbol $\vee$ comes from the Latin word *vel*, "or".

::: example ex:stmt-connectives-numbers (Connectives with numbers)
Let $p$ be "6 is even", $q$ be "6 is divisible by 4", and $r$ be "6 is divisible by 3". Their truth values are T, F, T.

1. $\neg q$ is "6 is not divisible by 4". It is true.
2. $p \wedge q$ is "6 is even and 6 is divisible by 4". It is false, from the row T, F of the table.
3. $p \wedge r$ is "6 is even and divisible by 3". It is true.
4. $q \vee r$ is "6 is divisible by 4 or by 3". It is true, from the row F, T.
5. $q \vee \neg p$ is "6 is divisible by 4 or 6 is odd". Both parts are false, so it is false.
:::

## Formulas and their truth tables

An expression such as $\neg p \vee (q \wedge r)$, built from letters with connectives and brackets, is a formula. It turns into a statement as soon as each letter stands for a statement, and its truth value then depends only on the truth values of the letters. To save brackets, $\neg$ applies to the smallest part that follows it: $\neg p \wedge q$ means $(\neg p) \wedge q$, and "not both" is written $\neg(p \wedge q)$. We always write the brackets in a formula with both $\wedge$ and $\vee$, because $p \wedge q \vee r$ could mean two different things.

A formula with $n$ letters has a truth table with $2^n$ rows. Each letter can be T or F, and each new letter doubles the number of choices, as the tree of @fig:stmt-truth-rows shows for three letters. We write the rows in a fixed order. The first letter is T in the first half of the rows and F in the second half. The next letter alternates in blocks half as long, and the last letter alternates in each row. Then each row comes exactly once, and two tables with the same letters have their rows in the same order.

::: figure fig:stmt-truth-rows {fig=f1-truth-rows width=1}
Why a formula with three letters has $2^3 = 8$ rows. Each level of the tree chooses T or F for one more letter, and each path from the top to the bottom is one row of the truth table. The path in the accent is the row $p$ = T, $q$ = F, $r$ = T.
:::

To fill in the table of a formula, give it one column for each part, from the inside out. Each new column comes from earlier columns by the table of one connective.

::: example ex:stmt-xor-table (Or, but not both)
The formula $(p \vee q) \wedge \neg(p \wedge q)$ says "$p$ or $q$, but not both". Its table has a column for $p \vee q$, one for $p \wedge q$, one for $\neg(p \wedge q)$, and the last one for the whole formula:

| $p$ | $q$ | $p \vee q$ | $p \wedge q$ | $\neg(p \wedge q)$ | $(p \vee q) \wedge \neg(p \wedge q)$ |
| --- | --- | --- | --- | --- | --- |
| T | T | T | T | F | F |
| T | F | T | F | T | T |
| F | T | T | F | T | T |
| F | F | F | F | T | F |

The formula is true exactly when $p$ and $q$ have different truth values. This connective has its own name, the exclusive or, and @exr:stmt-xor studies it.
:::

The method of the example is mechanical, so a program can carry it out. The program needs the letters of the formula and a way to find the truth value of the formula in one row.

::: algorithm alg:truth-table (Truth table of a formula)
1. let $p_1, \dots, p_n$ be the letters of the formula $A$, in order
2. for $r = 0, 1, \dots, 2^n - 1$
3. | for $i = 1, \dots, n$: give $p_i$ the value T if bit $i$ of $r$, counted from the left among $n$ bits, is 0, and F if it is 1
4. | compute the truth value of $A$ from the values of the letters, from the inside out
5. | print the row
:::

The Go function of the examples of this volume makes the rows of step 3 in the order of the book. Bit 0 stands for T, so the first row $r = 0$ has all letters true.

```go file=examples/F1/truthtable/truthtable.go region=rows
n := len(letters)
v := make(map[string]bool, n)
for r := 0; r < 1<<n; r++ { // the rows 0, 1, ..., 2^n - 1
    for i, name := range letters {
        bit := (r >> (n - 1 - i)) & 1 // bit i of r, from the left
        v[name] = bit == 0            // 0 stands for T, 1 for F
    }
    visit(v)
}
```

The truth value of a formula in one row comes from the tables of the connectives, applied to its parts. The program stores a formula as a tree, with a connective at each branch and a letter at each leaf, and it reads the tree from the leaves up:

```go file=examples/F1/truthtable/truthtable.go region=eval
switch f.Op {
case "var":
    return v[f.Name]
case "~":
    return !f.Left.Eval(v)
case "&":
    return f.Left.Eval(v) && f.Right.Eval(v)
case "|":
    return f.Left.Eval(v) || f.Right.Eval(v)
case "->":
    return !f.Left.Eval(v) || f.Right.Eval(v) // false only for T -> F
default: // "<->"
    return f.Left.Eval(v) == f.Right.Eval(v)
}
```

The package also reads a formula from text, such as `(p | q) & ~(p & q)`, and prints its table. Its tests check the tables and the laws of this chapter.

## Words of English and their symbols

English has many words for the three connectives. "But", "although" and "while" mean "and" in mathematics: they add a feeling of contrast, and the contrast has no effect on the truth value. "Neither $p$ nor $q$" means $\neg p \wedge \neg q$.

::: example ex:stmt-translate (From English to symbols)
Let $p$ be "it is cold" and $q$ be "it is raining".

1. "It is cold but not raining" is $p \wedge \neg q$.
2. "It is neither cold nor raining" is $\neg p \wedge \neg q$.
3. "It is not both cold and raining" is $\neg(p \wedge q)$.
4. "It is cold or raining, but not both" is the formula of @ex:stmt-xor-table.

The second and the third sentence differ. On a cold and dry day the third one is true and the second one is false.
:::

::: pitfall pit:stmt-inclusive-or
In daily speech "or" often means "one of the two, but not both": "you can have tea or coffee". In mathematics "or" always includes the case of both. The statement "$6$ is even or $6$ is divisible by 3" is true, and it is true because both parts are true. A writer who means the exclusive or adds the words "but not both".
:::

::: pitfall pit:stmt-negate-inequality
The negation of "$a > b$" is "$a \le b$", not "$a < b$". For two real numbers exactly one of $a < b$, $a = b$, $a > b$ is true, and the negation must cover both of the other two cases. In the same way, the negation of "$n$ is positive" for an integer $n$ is "$n$ is 0 or negative", not "$n$ is negative".
:::

::: check chk:stmt-not-and-or
1. Let $p$ be "$5 < 3$" and $q$ be "$5$ is odd". Find the truth values of $\neg p$, $p \wedge q$, $p \vee q$ and $\neg p \wedge \neg q$.
2. How many rows has the truth table of a formula with the letters $p$, $q$, $r$, $s$? Write its first three rows and its last row.
3. Write the table of $\neg p \vee q$.
4. For a real number $x$, write "$1 \le x \le 2$" with connectives and the two statements $x < 1$ and $x > 2$. Then write its negation in the same way.
:::
