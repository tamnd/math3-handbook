---
title: Statements and connectives
---

Four cards lie on a table, as in @fig:stmt-cards. Each card has a letter on one side and a whole number on the other side. Someone tells you a rule: if a card has a vowel on one side, then it has an even number on the other side. You may turn over some of the cards to test whether the rule holds for these four. Which cards must you turn over, and which ones can you leave? Decide before you read on, and write your answer down.

::: figure fig:stmt-cards {fig=f1-statements-opening width=0.9}
The four cards of the puzzle. Each card has a letter on one side and a number on the other. The rule to test is "if a card has a vowel on one side, then it has an even number on the other side."
:::

In 1968 the psychologist Peter Wason reported how people solve puzzles of this kind [@wason1968]. Most of them chose the card E, or the cards E and 4. Few chose the right pair, which this chapter finds in @sec:tautologies. The puzzle is hard because the word "if" is hard. In daily speech we use "if", "and", "or" and "not" loosely, and the listener fills in what we mean. A proof cannot work like that. Each step of a proof must follow from the steps before it, and a reader must be able to check this without guessing what the writer meant.

So this chapter fixes the meaning of the small words. A statement is a sentence that is true or false. The words "not", "and", "or", "if ... then" and "if and only if" build new statements from old ones, and the truth of the new statement depends only on the truth of the parts. A table of all cases, the truth table, records each word. With the tables we can decide when two sentences say the same thing, and when an argument is valid. At the end of the chapter we see how the program Lean writes a statement and checks a proof of it.

## Goals

After this chapter you can:

- decide whether a sentence is a statement, and find the truth value of a statement built with connectives;
- write the truth table of a formula with up to four letters;
- translate sentences of English into formulas and back, and read "only if", "unless" and "necessary" correctly;
- prove that two formulas are logically equivalent, by a truth table and by a chain of laws;
- form the negation, the converse and the contrapositive of an implication, and say which of them are equivalent to it;
- decide whether an argument is valid, and name the forms modus ponens and modus tollens;
- read a line of Lean of the form `theorem name : statement := proof`.

## Prerequisites

You need school algebra: equations and inequalities, and the meaning of words such as even, odd and prime for whole numbers. No earlier chapter is needed. The examples use the integers $\mathbb{Z}$, the whole numbers $\dots, -2, -1, 0, 1, 2, \dots$, and the real numbers $\mathbb{R}$ of the school number line.
