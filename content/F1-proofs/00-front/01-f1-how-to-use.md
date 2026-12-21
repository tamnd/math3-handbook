---
title: How to use this book
---

Four cards lie on a table and show E, K, 4 and 7. Each card has a letter on one side and a whole number on the other. Which cards must you turn over to test the rule "if a card has a vowel on one side, then it has an even number on the other side"? In 1968 the psychologist Peter Wason found that few people turn over the card 7, and the card 7 is one of the two that you must turn. The number $n^2 + n + 41$ is prime for each $n$ from 0 to 39, and for $n = 40$ it is $1681 = 41 \cdot 41$. So forty checks do not prove a claim about all $n$. There are 25 primes up to 100 and 1229 up to 10000. Euclid proved about 2300 years ago that the list never ends, with a proof of a few lines. Bob publishes the numbers 3233 and 17. Alice turns her message 65 into $65^{17} \bmod 3233 = 2790$ and sends it in the open. Bob, who knows that $3233 = 61 \cdot 53$, can turn 2790 back into 65, and for large numbers only he can. A hotel with one room for each natural number is full, and still it takes a new guest. The rational numbers can be put in one list, but no list holds all the real numbers. This book explains each of these facts. It teaches the language of mathematics, which is statements, quantifiers, sets, functions and relations, and the common forms of proof. Then it uses them on the integers, the primes and infinite sets. Its milestone is a pair of theorems on the size of sets. Cantor's theorem (@thm:cantor-power-set) says that no function from a set $A$ to its power set $P(A)$ is surjective, so there is no largest infinity. The Schröder-Bernstein theorem (@thm:schroeder-bernstein) says that two sets have the same size when each one has an injective function into the other. Chapter 10 proves both theorems in words, and Section 10.9 reads them in Lean, a program that checks proofs. In Chapter 12 you write short Lean proofs of your own. @fig:f1-chapter-graph shows the four parts of the book and how they depend on each other.

::: figure fig:f1-chapter-graph {fig=f1-front-chapter-graph width=0.95}
The twelve chapters of this book in four parts, with short titles. Every part uses Part I, so Part I is drawn as a band under the others. Part IV uses every part before it, so it is drawn as a band over Parts II and III. An arrow from one part to another says that a chapter of the second part uses a chapter of the first.
:::

## Why read it

In school you met proofs of some facts, such as the theorem of Pythagoras and the proof that $\sqrt2$ is irrational. Most rules were given to you, and you used them in computations. In the later books of mathematics, every page states a theorem and proves it. This book is the step between the two. It teaches you to read a proof, to check each step, and to write a proof that another person can check.

The first part of the book makes the words of a proof exact. "If", "and", "or", "not", "for all" and "there exists" each get one fixed meaning, and you learn to negate a statement and to find its contrapositive. Then come the common forms of proof: the direct proof, proof by contrapositive, proof by contradiction, proof by cases, and the counterexample that shows a claim to be false. The second part gives the objects that every later book uses: sets, functions, relations, equivalence classes and orders. The third part proves facts about the integers that you have used since school. Every integer larger than 1 has exactly one factorization into primes, Euclid's algorithm finds the greatest common divisor, and congruences make the RSA code work. The last part compares the sizes of infinite sets, and builds the integers and the rationals from the natural numbers. Then it returns to proofs themselves: how to read them, how to write them, and how to check them in Lean.

When you finish the book, you can:

- write the truth table of a statement, decide whether two statements are equivalent, and test whether an argument is valid;
- negate a statement with nested quantifiers, and explain why the order of the quantifiers matters;
- choose a direct proof, a proof by contrapositive, by contradiction or by cases, and write it out in full;
- prove that two sets are equal, and work with unions, intersections, complements, power sets and products;
- prove that a function is injective, surjective or bijective, and find its inverse, images and preimages;
- prove that a relation is an equivalence relation or a partial order, and work with equivalence classes and quotient sets;
- prove a statement by induction, by strong induction or by the well-ordering principle, and define a sequence by recursion;
- run Euclid's algorithm and its extended form, solve linear congruences, and use the Chinese remainder theorem and the theorems of Fermat and Euler;
- prove that a set is countable or uncountable, and prove the theorems of Cantor and of Schröder and Bernstein;
- build the integers and the rationals as quotient sets of pairs, and say why the rationals have gaps;
- find the common faults in a proof, and turn a short proof on paper into a Lean proof.

## Who this book is for

The book is for students in the first year of university who have finished school mathematics, and for strong students at the end of school. It is also for programmers, engineers and scientists who use mathematics and want to read the proofs in books and papers. Seven later books start from this one. F2 Logic, F3 Set Theory, T1 Elementary Number Theory, N1 Calculus and D1 Discrete Mathematics need only this book. F4 Formal Mathematics and A3 Groups need this book and A1 Linear Algebra. All seven of these books are written. Many students read A1 Linear Algebra in the same year as this book. A1 writes full proofs from its first chapter, and it uses Chapters 4, 5 and 7 of this book, with Section 2.5 on unique existence and Section 3.4 on proof by contradiction.

You need S24 Precalculus, and through it the school books before it. The book uses some of them most. From S3, S4 and S10 it uses division with a remainder, primes and the factorization into primes, the greatest common divisor, and the rules of fractions. From S11 and S15 it uses the rules of algebra, even and odd numbers written with letters, and linear and quadratic equations. From S12 it uses the theorem of Pythagoras and square roots. From S17 it uses functions, their graphs, their composition and their inverses, and intervals and absolute values. From S20 it uses sums with $\sum$, and from S6 and S20 decimals that repeat. Take the test @sec:f1-are-you-ready first. It takes about 40 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

The book needs no calculus and no linear algebra. A few examples use the real numbers and the intervals of the number line, as school uses them. N1 Calculus starts from the gaps that Section 11.5 finds in the rationals, and adds the least upper bounds that fill them.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves, such as the four cards of Chapter 1 and the hotel of Chapter 10.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of the school books that the chapter uses.
4. The sections. Each section starts with an example with small numbers that you can check by hand. Then it gives definitions, theorems with full proofs, and worked examples. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Nine methods are written as numbered steps, such as the truth table of a formula, Euclid's algorithm, square and multiply, and the Cantor pairing. Chapters 1 and 7 to 11 also have programs in the language Go, for most of these methods and for a few more. The programs are in the folder `examples/F1` of the source of the book, in the module `github.com/tamnd/math3-handbook/examples`. The packages are `truthtable`, `recursion`, `euclid`, `base`, `sieve`, `modpow`, `crt`, `rsa`, `pairing`, `calkinwilf` and `decimals`, in the order in which the chapters first use them. Each package has tests that check the programs against answers that you can find by hand. The programs use only the standard library of Go, so you need nothing else to run them.
6. Boxes with the name "In Lean", in Chapters 1 to 11. The box gives the name of a theorem in Lean and its statement as Lean reads it. Sections 1.6, 2.6, 3.7, 5.7, 7.7, 10.9 and 11.7 teach you to read these statements and short proofs. Chapter 12 puts the pieces together, so that you can write such proofs.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics and in software, and other books.
9. A summary, with a table of the symbols of the chapter.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and many of them have a hint. Four stars (★★★★) are harder problems, some of them from classic books. Exercises marked (Compute) ask you to run a program of the chapter, change it, and explain what you see. Exercises marked (Lean) give a Lean statement with the word `sorry` in place of the proof, and ask you to finish the proof. The book has 212 exercises, and every one has a solution or a hint at the end of its chapter.
11. "Talk about it": questions to discuss with a friend or a group, an idea to explain to someone who has not read the chapter, and a small project to show others.

## How to read

Try the problem before you read on. The four cards of Chapter 1 and the hotel of Chapter 10 are there to be tried, and the chapter means more when you have a guess of your own. Write the guess down, and check it when the chapter gives the answer.

Read each proof with a pencil. Before you read a proof, cover it and try to find the idea for a few minutes. Ask what the statement says, which form of proof fits it, and what you may assume. While you read the proof, check each step, and test it on an example with small numbers. After you read it, close the book and write the proof again in your own words. Section 12.1 makes this method precise, but you can use it from the first page. If you cannot write the proof again, you have found the step that you did not understand. Most proofs in this book are short once you see the idea. A few are longer, such as the proof of the fundamental theorem of arithmetic in Section 9.3 and the proof of the Schröder-Bernstein theorem in Section 10.7. On a first reading, follow the plan of such a proof, and come back to its details later.

Write your own proofs out in full sentences. A proof is a text for a reader, and a list of symbols is not yet a proof. Say what you assume, say what you want to show, and give the reason for each step. Then read your proof as a stranger would. Section 12.3 lists five common faults: the converse in place of the statement, a missing case, quantifiers in the wrong order, a division by zero, and circular reasoning. Learn to look for them in your own proofs from Chapter 3 on.

Run the Go programs of Chapters 1 and 7 to 11 on the examples of the book, and then on examples of your own. A program can test a claim on a million cases, and Section 3.6 shows why that is still not a proof. But a program finds a counterexample fast when there is one, and it gives you numbers on which to test a proof.

Use Lean as a second reader. Lean accepts a proof only when every step is correct, and it shows you which goal is left at each point. You need no installation: Section 1.6 uses the web editor at live.lean-lang.org. When Lean rejects a step, find out why, and the reason often shows a gap in the proof on paper as well. Lean does not check that a statement says what you meant, so Section 12.6 teaches you to read the statement with care.

Proofs are good to study with others. Explain a proof to a friend, and you find the step that you skipped. Ask a friend to read your proof, and you find where it is not clear. The questions of "Talk about it" at the end of each chapter are written for this.

## Notation

The book writes $\mathbb{N}$ for the natural numbers $0, 1, 2, \dots$, with 0 included, as Lean does. $\mathbb{Z}$, $\mathbb{Q}$ and $\mathbb{R}$ are the integers, the rationals and the reals, and $\mathbb{Z}^*$ is $\mathbb{Z}$ without 0. The arrows $\Rightarrow$ and $\Leftrightarrow$ stand for "if, then" and "if and only if". F2 Logic writes $\to$ for "if, then" in its formulas, and says so.

Some symbols have two uses. The sign $\equiv$ means logical equivalence in Chapter 1, and congruence modulo $n$ from Chapter 6 on. The sign $\preceq$ is a partial order in Chapter 6, and "at most as large as" for sets in Chapter 10. $f^{-1}(T)$ is the preimage of a set $T$, which exists for every function. $f^{-1}$ by itself is the inverse function, which exists only for a bijection.

The composite $g \circ f$ applies $f$ first and then $g$. $P(A)$ is the power set of $A$, $A^c$ is the complement of $A$, and $A \subsetneq B$ says that $A$ is a subset of $B$ and not equal to it. The summary of each chapter lists its symbols, with the section where each one starts.

A reference such as "Section 9.3" points to a section of this book, and "S10, Section 8.4" to a section of S10.

## The four parts

Part I, Chapters 1 to 3, is logic and proof: statements and connectives, quantifiers, and the forms of proof. Part II, Chapters 4 to 6, gives sets, functions and relations, with equivalence relations, quotient sets and orders. Part III, Chapters 7 to 9, is about numbers: induction and recursion, the integers with division and the greatest common divisor, and primes with congruences and RSA. Part IV, Chapters 10 to 12, gives cardinality with the milestone, builds the integers and the rationals from the natural numbers, and ends with reading and writing proofs, with Lean.

Part IV uses every part before it. Chapter 10 uses the functions of Chapter 5 and the induction of Chapter 7, and Section 10.4 uses the primes of Sections 9.2 and 9.3. Chapter 11 uses the quotient sets of Chapter 6, the induction of Chapter 7, the greatest common divisor of Chapter 8, and the pigeonhole principle of Section 10.2. Chapter 12 uses Chapters 1 to 3 and 7, and its examples come from Chapters 4, 5, 8 and 11.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books. All the books named here are written.

- The core, for every reader: Chapters 1 to 7 and 10. Section 10.4 uses the primes of Sections 9.2 and 9.3 in one proof, which you can take on trust.
- A course of one semester: Chapters 1 to 10, with Chapter 12 on reading and writing proofs if time allows.
- The path to N1 Calculus: Chapters 1 to 8, 10 and 11. Chapter 1 of N1 uses the least upper bounds of Section 6.7, the countable sets of Chapter 10 and the gaps in the rationals of Section 11.5.
- The path to D1 Discrete Mathematics: Chapters 1 to 10. D1 counts with the functions of Chapter 5, the induction and the binomial theorem of Chapter 7, and the pigeonhole principle of Section 10.2. It uses the primes and Euler's function of Chapter 9 for inclusion and exclusion.
- The path to T1 Elementary Number Theory and A3 Groups: Chapters 1 to 9, with Sections 10.1 and 10.2 on the pigeonhole principle for T1. A3 asks for all of this book, and it uses Chapters 5 to 9 most. It needs A1 Linear Algebra as well.
- The path to F2 Logic and F3 Set Theory: all twelve chapters. F2 uses Chapters 1, 2, 7, 10 and 11 most. F3 uses Chapters 4 to 7, 10 and 11 most, and its Lean sections use Chapter 12.
- The path to F4 Formal Mathematics: all twelve chapters, with Chapter 12 most of all. F4 needs A1 Linear Algebra as well.
