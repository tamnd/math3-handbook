---
title: Statements and their truth values
---

Here are five sentences of the kind that fill a book of mathematics.

1. 7 is a prime number.
2. $2 + 2 = 5$.
3. The square of each real number is at least 0.
4. Each even number greater than 2 is the sum of two prime numbers.
5. There is a prime number between 90 and 96.

Each one makes a claim, and each claim is either right or wrong. The first is right: the only divisors of 7 among the positive whole numbers are 1 and 7. The second is wrong. The third is right, because $x^2 = x \cdot x$ is a product of two numbers with the same sign, or is 0. The fifth is wrong: 91 is $7 \cdot 13$, 93 is $3 \cdot 31$, 95 is $5 \cdot 19$, and 90, 92, 94 and 96 are even. The fourth is the Goldbach conjecture of 1742. Computers have checked it for each even number up to $4 \cdot 10^{18}$ [@oliveiraesilva2014], but nobody has a proof, and nobody knows whether it is right. It is still a claim that is either right or wrong; we only do not know which.

::: definition def:statement (Statement)
A **statement** is a sentence that is either true or false, and not both. The **truth value** of a statement is T when the statement is true and F when it is false.
:::

::: lean def:statement
:::

So each of the five sentences is a statement. The truth values of sentences 1 to 5 are T, F, T, unknown to anyone today, and F. A false statement is still a statement: "$2 + 2 = 5$" makes a clear claim, and the claim is wrong.

::: example ex:stmt-not-statements (Sentences that are not statements)
None of these sentences is a statement.

1. "Is 7 a prime number?" A question makes no claim.
2. "Solve $x + 3 = 5$." A command makes no claim.
3. "$x + 1 = 3$." The truth depends on $x$: the sentence is true when $x = 2$ and false when $x = 5$. Until $x$ has a value, the sentence has no truth value.
4. "1000 is a large number." The word "large" has no exact meaning, so the sentence is not true or false until we fix one.
:::

The third sentence of the example deserves a name. A sentence with a letter such as $x$ in it, which becomes a statement as soon as the letter gets a value, is an open sentence. Chapter 2 studies open sentences, which it calls predicates, and the words "for all" and "there is" that turn them into statements. "For all real numbers $x$, $x^2 \ge 0$" is a statement, and it is true. "There is a real number $x$ with $x + 1 = 3$" is a statement too.

In this chapter we work with whole statements and do not look inside them. We name statements with small letters $p$, $q$, $r$, $s$, as we name numbers with $x$ and $y$ in algebra. For example, let $p$ be the statement "7 is a prime number" and $q$ the statement "$2 + 2 = 5$". Then $p$ has the truth value T and $q$ has the truth value F.

::: remark rem:stmt-liar (A sentence that cannot be a statement)
The sentence "This sentence is false" cannot be a statement. If it were true, then what it says would hold, so it would be false. If it were false, then what it says would fail, so it would be true. Each choice of a truth value leads to the other one. This is the liar paradox. Mathematics avoids it by never letting a statement speak about its own truth.
:::

Exact meanings matter. "1 is a prime number" is a false statement, because a prime is a whole number greater than 1 whose only positive divisors are 1 and itself, and 1 is not greater than 1. A reader with another definition of a prime would give the sentence another truth value. So every proof starts from definitions that the writer and the reader share, and Chapter 3 begins there.

::: pitfall pit:stmt-unknown-is-not-open
A statement whose truth value nobody knows, such as the Goldbach conjecture, is not an open sentence. It has no letter that waits for a value. It is true or false today, and a proof or a counterexample would tell us which. An open sentence such as $x + 1 = 3$ has no truth value at all until $x$ gets one.
:::

::: check chk:stmt-statements
1. Which of these sentences are statements? Give the truth value of each statement. (a) $3 > 5$. (b) $x^2 = 4$. (c) Close the door. (d) There is a largest prime number. (e) $10$ is a multiple of $4$ or of $5$.
2. Let $x = 3$. Is the open sentence $x^2 - 5x + 6 = 0$ now a true or a false statement? What about $x = 4$?
3. Give a statement about whole numbers whose truth value you do not know.
:::
