---
title: Turing's analysis
---

Turing did not start from a machine. He started from a person who computes with paper and pencil by a fixed rule, and he asked which parts of that work are essential. This section follows his argument, step by step. Each step removes a freedom that a rule cannot use, and what remains at the end is the machine of @sec:turm-machine.

## A person who computes

In 1936 the word "computer" meant a person who computes. Turing considered such a person carrying out a fixed method, for instance long division or the search for a derivation in a formal system [@turing1937, Section 9]. The person writes symbols on paper, looks at them, and decides what to write next. Nothing is left to insight: at each moment the rule and the paper fix the next action. This is the requirement of @sec:rgm-algorithms that each step be fixed by the instructions and the current data.

The paper is divided into squares, as in a child's arithmetic book, with one symbol in each square. Turing then argued for five restrictions, each of which holds of any person who computes.

1. *Finitely many symbols.* A person can tell apart only finitely many symbols. If there were infinitely many, some would differ by arbitrarily little, and the person could not be sure which one a square holds. A long number such as $17\,325$ is not one symbol: the person reads it digit by digit.
2. *Finitely many states of mind.* What the person does next depends on what they see and on their state of mind. The state of mind records which step of the method they are at and what they have noticed. Turing argued that only finitely many states of mind need be taken into account, for the same reason as the symbols. Anything more that the person needs to remember can be written down on the paper.
3. *A bounded view.* At one moment the person observes only a bounded number of squares. To read more, they must move.
4. *One change at a time.* An action changes the symbol in one observed square, or moves the attention to other squares. A larger change is a sequence of such actions.
5. *Bounded moves.* A move of the attention takes it to a square within a bounded distance of a square observed before. A person who "looks up the place marked by the star" can be modelled by a search for the star, square by square.

## From the person to the machine

The five restrictions leave a process with finitely many symbols and finitely many states, which at each step reads a bounded region and changes it a little. Turing then simplified it further, without losing anything that it can compute.

A view of a bounded number of squares can be replaced by a view of one square. Reading $k$ squares is the same as reading them one at a time and remembering what was read in the state. There are finitely many such memories, so finitely many states still suffice. A move of bounded distance is a bounded number of moves of one square. A two-dimensional sheet of paper can be replaced by one row of squares. A sheet is a list of its rows, and the rows can be written one after another with a marker between them. The row must have no end, because no bound on the paper is fixed in advance.

What is left is a machine with a finite set of states and a tape of squares in a row, with a head over one square. At each step the machine reads the symbol under the head, writes a symbol there, moves the head one square left or right, and enters a new state, all as fixed by a finite table. @fig:turm-machine draws it. In the same year Post described a worker who moves along a row of boxes and marks or erases them, a model close to Turing's [@post1936].

::: figure fig:turm-machine {fig=f5-turm-machine width=0.9}
A Turing machine. The tape is a row of cells without end in either direction. All but finitely many cells hold the blank, here left empty. The head is over one cell, framed. The finite control holds the state and the table of transitions. In a step it reads the symbol under the head, writes a symbol, moves the head one cell and changes the state.
:::

## What the argument shows

Turing's argument is not a theorem. Its premise, a person who computes by rule, is not a mathematical object, and no proof can connect an informal notion to a formal one. What the argument does is make the restrictions visible. Anyone who doubts that the machine computes all that can be computed must name a step of the analysis that fails for some method of calculation. Gödel, who had doubted the earlier definitions, accepted this one.

The claim that the Turing machine computes exactly the functions that some algorithm computes is the Church-Turing thesis. Chapter 4 states it and collects the evidence. The strongest evidence is that every exact definition of an algorithm ever proposed gives the same functions. This chapter proves the first case of that agreement: Turing machines and register machines compute the same partial functions (@thm:turm-equivalence).

::: check chk:turm-analysis
1. A person adds two numbers of $20$ digits by the school method. Which states of mind does the method need, at least? What must be written down rather than remembered?
2. Why may a person not use infinitely many symbols, by Turing's argument? Why is a numeral of $20$ digits not a single symbol?
3. A method asks the person to compare the first and the last symbol of a long word. How does a person with a bounded view carry out this step?
:::
