---
title: If-then and if-and-only-if
---

A friend makes you a promise: "If it rains tomorrow, I take my umbrella." Tomorrow comes, and one of four things happens, as in @fig:stmt-promise-cases. It rains and your friend takes the umbrella. It rains and your friend leaves the umbrella at home. It is dry and your friend takes the umbrella anyway. It is dry and the umbrella stays at home. In which cases did your friend break the promise?

::: figure fig:stmt-promise-cases {fig=f1-promise-cases width=1}
The four cases of the promise "if it rains, I take my umbrella". Only case (b), rain and no umbrella, breaks the promise. In cases (c) and (d) it does not rain, and the promise says nothing about dry days, so it is kept.
:::

Only in the second case. In the first case the promise was kept. In the last two cases it did not rain, and the promise made no claim about dry days: your friend may take an umbrella or not. A promise that was not broken counts as kept. Mathematics makes the same choice for the word "if".

::: definition def:implication (Implication)
Let $p$ and $q$ be statements. The **implication** $p \Rightarrow q$, read "if $p$, then $q$" or "$p$ implies $q$", is the statement that is false when $p$ is true and $q$ is false, and true in the other three cases. In $p \Rightarrow q$ the statement $p$ is the hypothesis and $q$ is the conclusion.
:::

::: lean def:implication
:::

| $p$ | $q$ | $p \Rightarrow q$ |
| --- | --- | --- |
| T | T | T |
| T | F | F |
| F | T | T |
| F | F | T |

The last two rows surprise most readers at first: when the hypothesis is false, the implication is true, whatever the conclusion. Here is the reason from mathematics. We want the statement "for each integer $n$, if $n > 2$, then $n^2 > 4$" to be true. It makes one implication for each integer $n$, and all of them must be true.

1. For $n = 3$ the implication is "if $3 > 2$, then $9 > 4$". Both parts are true: the first row.
2. For $n = 1$ it is "if $1 > 2$, then $1 > 4$". Both parts are false: the last row.
3. For $n = -3$ it is "if $-3 > 2$, then $9 > 4$". The hypothesis is false and the conclusion is true: the third row.

If the third or the last row gave F, the statement about all integers would be false, because of $n = -3$ or $n = 1$. But the statement is right: no integer greater than 2 has a square of 4 or less. So the rows with a false hypothesis must give T. An implication claims something only about the cases where its hypothesis holds.

::: example ex:stmt-implications (Implications and their truth values)
1. "If $2 + 2 = 4$, then 7 is prime" is true: the first row.
2. "If 7 is prime, then $7$ is even" is false: the second row.
3. "If $2 + 2 = 5$, then 7 is even" is true: the last row.
4. "If $2 + 2 = 4$, then the moon has no air" is true, by the first row, though the two parts have nothing to do with each other.
:::

The fourth example shows that $p \Rightarrow q$ does not say that $p$ causes $q$, or that $q$ follows from $p$ by a reason. It says only that the case "$p$ true and $q$ false" does not happen. In a proof we always give a reason for an implication, but the truth of the implication does not depend on the reason.

## Pictures of the connectives

A picture helps to remember the four tables. Think of all the situations that could happen, for example all the days of a year, as the points of a rectangle. The statement $p$ is true on some days, a region $P$ of the rectangle, and $q$ is true on the days of a region $Q$. Then each formula in $p$ and $q$ is true on some region, its truth set, which @fig:stmt-venn-connectives shades. The negation is true outside $P$. The conjunction is true where $P$ and $Q$ overlap, and the disjunction where at least one of them covers the point. The implication $p \Rightarrow q$ is false only on the part of $P$ outside $Q$, the days with rain and no umbrella, so it is true everywhere else.

::: figure fig:stmt-venn-connectives {fig=f1-venn-connectives width=1}
The truth sets of four formulas. In each panel the rectangle holds all situations, the left disc $P$ the situations where $p$ is true, and the right disc $Q$ those where $q$ is true. The shaded region is where the formula is true. (d) The implication $p \Rightarrow q$ fails only on the part of $P$ outside $Q$.
:::

The picture of $p \Rightarrow q$ gives a second way to see it: the implication is true in all situations exactly when $P$ lies inside $Q$. Chapter 4 turns this picture into the language of sets.

## Many ways to say "if"

Mathematics says $p \Rightarrow q$ in many ways. The six sentences below all mean the same thing.

1. If $p$, then $q$.
2. $q$ if $p$.
3. $p$ only if $q$.
4. $p$ is sufficient for $q$.
5. $q$ is necessary for $p$.
6. $q$ whenever $p$.

The third form is the one that readers misread most often. "A number is divisible by 4 only if it is even" says: if a number is divisible by 4, then it is even. It does not say that each even number is divisible by 4. The word "only" moves the claim to the other side: being even is necessary for being divisible by 4, since without it the divisibility cannot happen. The word "unless" is one more form: "$p$ unless $q$" means $\neg q \Rightarrow p$. "The program stops unless the input is a number" means: if the input is not a number, the program stops.

## The converse and the biconditional

Swap the two parts of $p \Rightarrow q$ and you get $q \Rightarrow p$, the **converse** of $p \Rightarrow q$. An implication and its converse can have different truth values. For an integer $n$, the implication "if $n$ is divisible by 4, then $n$ is even" is true for each $n$. Its converse "if $n$ is even, then $n$ is divisible by 4" is false for $n = 6$. When both an implication and its converse are true, we join them with one more connective.

::: definition def:stmt-biconditional (Biconditional)
Let $p$ and $q$ be statements. The **biconditional** $p \Leftrightarrow q$, read "$p$ if and only if $q$", is the statement that is true when $p$ and $q$ have the same truth value, and false when they have different truth values.
:::

::: lean def:stmt-biconditional
:::

| $p$ | $q$ | $p \Leftrightarrow q$ |
| --- | --- | --- |
| T | T | T |
| T | F | F |
| F | T | F |
| F | F | T |

The name says what it does. "$p$ if $q$" is $q \Rightarrow p$, and "$p$ only if $q$" is $p \Rightarrow q$. So "$p$ if and only if $q$" is the two implications together, and @sec:equivalence proves that the table above is the table of $(p \Rightarrow q) \wedge (q \Rightarrow p)$. Books shorten "if and only if" to "iff", and say "$p$ is necessary and sufficient for $q$" for the same statement. A definition often uses "if" where it means "if and only if". The sentence "an integer is even if it is twice an integer" defines the even integers, so the integers that are not twice an integer are not even.

::: example ex:stmt-iff (Biconditionals)
1. "A whole number is divisible by 10 if and only if its last digit is 0" is true for each whole number.
2. For a real number $x$, the statement "$x^2 = 1$ if and only if $x = 1$" is false for $x = -1$: the left side is true and the right side is false.
3. For an integer $n$, "$n$ is even if and only if $n^2$ is even" is true for each $n$. Chapter 3 proves it.
:::

::: pitfall pit:stmt-converse
The most common error in reading an implication is to read its converse. "If a function is differentiable, then it is continuous" is a theorem of calculus; "if a function is continuous, then it is differentiable" is false. Before you use an implication, find its hypothesis and its conclusion, and check that what you know is the hypothesis.
:::

::: pitfall pit:stmt-only-if
"$p$ only if $q$" is not "$q \Rightarrow p$". Test the form on a case you know: "you pass the exam only if you take it" is true, but "if you take the exam, you pass it" is not.
:::

::: check chk:stmt-if-then
1. Find the truth values of "if $3 < 2$, then $3 = 5$" and of "$3 < 2$ if and only if $3 = 5$".
2. Write "a triangle is equilateral only if it is isosceles" as "if ..., then ...". Write its converse. Which of the two is true?
3. For which truth values of $p$ and $q$ is $p \Rightarrow q$ true and $q \Rightarrow p$ false?
4. The promise "you get dessert only if you finish your plate" is made. You finish your plate and get no dessert. Was the promise broken?
:::
