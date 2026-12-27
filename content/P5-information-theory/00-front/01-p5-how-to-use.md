---
title: How to use this book
---

A line carries bits, one after another, and it turns each bit into the other one with probability 0.1. You want to send a page of 10,000 bits, and you want the whole page to arrive with probability at least 0.99. The first idea is to repeat. Send each bit three times, and let the receiver take the majority. Then a bit is wrong with probability 0.028, and about 280 bits of the page are still wrong. With 23 copies of each bit the page is safe enough, and with 21 copies it is not. The price is 230,000 uses of the line.

It looks as if a smaller error always costs more uses for each bit, without an end. In 1948 Claude Shannon proved that this is false. The line has a number, its capacity, which is 0.531 bits for each use. For each speed below the capacity there are codes whose error is as small as you like, if the page is long enough. For no speed above it can the error be small. For the page of 10,000 bits there is a code with 19,500 uses. Its receiver gets the whole page right with probability at least 0.99.

This is the channel coding theorem, and it is the milestone of the book. The proof does something new. It does not build a code. It takes a random code and shows that it is good on the average, so some code is good. The same paper answers a second question. How short can a text become if the reader must get back each letter? A word of 1000 tosses of a coin that shows a one with probability 0.1 needs about 469 bits on the average, and not 1000.

One quantity is behind both answers, the entropy of a random variable. It tells about how many questions with the answer yes or no you need, on the average, to find the value of the variable. Its difference before and after an observation says how much the observation tells. The book proves these statements, and then it goes on to noise with a normal law, to pictures that may lose a little, and to several senders on one line. @fig:p5-chapter-graph shows the way.

::: figure fig:p5-chapter-graph {fig=p5-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the four parts. The shaded Chapters 1, 2, 4, 7, 8 and 9 lead to the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter can also use chapters from which a path of arrows reaches it. Only the arrows that no other path of arrows gives are drawn. Often only a few sections of the earlier chapter are needed. For example, the milestone needs three sections of Chapter 4.
:::

## Why read it

Telephones, disks and pictures on a screen are built with codes, and each engineer of a code compares it with a bound from this book. If a code is near the bound, there is no reason to look for a much better one. If it is far away, there is. A theorem of this kind saves years of work, because it says what nobody can do.

The ideas are useful far from any line. A statistician proves with them that no method can estimate a number well from few data. A combinatorialist counts the independent sets of a graph with the entropy of a random one. In 2023 Gowers, Green, Manners and Tao proved a conjecture on sums of sets, and the main tool was the entropy of a sum.

When you finish the book, you can:

- compute the entropy of a law, split it with the chain rule, and say what a bit measures;
- prove that processing data cannot create information, and use this for a lower bound on an error;
- count independent sets, matchings and copies of a graph with Shearer's inequality;
- say which words of a source are typical, how many there are, and how fast the count settles;
- write a Huffman code and an arithmetic coder with integers of 32 bits, and prove how long the output is;
- compress a source whose law is not known, and prove that the Lempel-Ziv algorithm reaches the entropy rate;
- compute the capacity of a channel by hand if it has symmetry, and by the Blahut-Arimoto algorithm if not;
- prove the channel coding theorem and its converse, for each discrete memoryless channel;
- build a polar code for the erasure channel, and prove that it reaches capacity;
- derive the formula $\frac12 \log(1 + P/N)$, and share a power budget between parallel channels;
- say how many bits a picture needs if a given error is allowed;
- draw the capacity region for two senders, and for one sender with a strong and a weak receiver.

## Who this book is for

The book is for students in the first year of a graduate program who have finished P1 Probability and N3 Real Analysis. It is also for adults who learn on their own. Two later volumes use it directly, one on additive combinatorics and one on modern coding theory.

You do not need measure theory, algebra beyond a finite sum, or any knowledge of codes. The letters of a source are a finite set, so a probability is almost always a finite sum. You need these parts of earlier books.

- From P1: Chapters 1 to 4 on probability, random variables and expectation, with the inequalities of Sections 4.6 and 4.7. Also Sections 7.1 to 7.4 on joint laws, Sections 8.1 and 8.3 on conditional laws, and Chapter 10 on the laws of large numbers.
- Also from P1: Section 5.1 on the binomial law, and Sections 11.5 and 11.7 on the central limit theorem. For Markov chains you need Sections 12.1 to 12.3 and 12.6 to 12.8. Section 6.3 on the normal law is needed only from Chapter 10 on.
- From N3: Sections 4.2 and 4.5 on compact sets, and Sections 5.4 and 5.5 on continuous functions on them.
- From N1: Section 2.6 on standard limits, Chapter 4 on series, Chapter 9 on Taylor's theorem, and Section 12.4 on improper integrals. Also Sections 8.4, 8.6 and 8.7 on the sign of the derivative, L'Hôpital's rule and convex functions.
- From D1: Section 2.4 on multinomial coefficients. For Chapter 3 you also need Chapter 9 on graphs, and Sections 12.1 and 13.1 on matchings and independent sets.

The closure of this book also holds F1 and school volumes. Take the test @sec:p5-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a question that the chapter answers, on an example with numbers.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. They have the definitions, the theorems with full proofs, and worked examples with numbers. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter has programs in the language Go. Examples are an arithmetic coder, the Lempel-Ziv algorithm, the Blahut-Arimoto algorithm and a decoder for polar codes. The programs are in the folder `examples/P5` of the source of the book, with tests that check the numbers of the text.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has the binary entropy function, the divergence of two measures, and the inequality of Kraft and McMillan. We found no entropy of a random variable in it, no mutual information, no channel and no capacity. So most theorems of this book still wait for a proof in Mathlib. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, many of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

Some theorems are stated without proof, because their proofs need tools that this book does not have. Two of them are the theorem of Shannon, McMillan and Breiman for all ergodic sources, and the entropy power inequality. The text marks each of them with the word "stated" and names its source. No result with a full proof rests on such a theorem. A few results do rest on one, for example the rate of a frequency band in Chapter 10. Each of them names the stated theorem in its first words.

When the text says that a question is open, it gives a date. In 2026 several preprints claimed proofs of questions that this book calls open. A preprint that no referee has read is named with its date, and no proof of the book uses it.

Three sections show where a chapter meets another volume. Their titles name the other volume, and they are at the ends of Chapters 3 and 6. No later section uses them.

## How to read

A formula with logarithms can look like a rule of a game. Do not read it so. Ask three questions.

1. What is the number for a small example? Take a law with three letters, or a table with six cells, and compute it. Then read the formula again.
2. Which of three facts does the proof use? Almost every inequality of the book comes from $\ln t \le t - 1$, from the chain rule, or from the convexity of $t \log t$.
3. Is the statement about each code, about one good code, or about the average over random codes? A converse is about each code. A coding theorem says that one good code exists, and its proof looks at the average.

Some objects come back in many chapters. Test each new definition on them.

- The coin that shows a one with probability 0.1. Its entropy is 0.469 bits for each toss.
- The binary symmetric channel, the line of the first page. It flips each bit with probability 0.1, and its capacity is 0.531.
- The erasure channel. It never lies, but it loses a letter with a fixed probability, and the receiver sees which one. Most questions are easier for it.
- A table of two variables with two rows and three columns, from Chapter 1. All the quantities of Chapters 1 and 2 can be read from it.
- The typical set, a small part of all words that holds almost all of the probability. Most coding theorems of the book are a count of typical words.

## Notation

All logarithms are to the base 2, and the unit is the bit. The natural logarithm is $\ln$. The convention is $0 \log 0 = 0$, because $t \log t$ tends to 0 as $t$ falls to 0.

Random variables are $X$, $Y$, $Z$ and $U$. They take values in finite sets, the alphabets, unless the text says otherwise. Densities occur in Chapters 10 and 11 and in Sections 12.5 and 12.9. The entropy of $X$ is $H(X)$, and $h(p)$ with a number $p$ is the entropy of a coin with the chance $p$. In Chapters 10 and 11 the letter $h$ also stands before a variable with a density, as in $h(X)$. The two do not meet, since the argument shows which one is meant. The mutual information of $X$ and $Y$ is $I(X; Y)$, and the divergence of two laws is $D(p \,\Vert\, q)$.

A channel is a matrix $W$, and $W(y \mid x)$ is the probability of the output $y$ for the input $x$. The capacity is $C$, a rate is $R$, a code has $M$ words of length $n$, and $m$ is a message. A word $x_1 x_2 \cdots x_n$ is written $x^n$. A power of a number is written only where no word can be meant.

Four words have a simple meaning here, and it is enough for all proofs. A random variable is a rule that gives each outcome a letter of a finite set. A process is stationary if a window of $k$ letters has the same law at each place. It is ergodic if the part of the places at which a given word starts tends to the probability of this word, with probability one. A density is a piecewise continuous function, as in P1. A reference such as "P1, Section 4.7" points to a section of P1.

## The four parts

Part I, Chapters 1 to 3, is on entropy. Chapter 1 defines it with a game of questions, and it proves that no other formula has the same simple properties. Chapter 2 compares two laws and two variables. Its main theorem says that no processing of data can create information. Chapter 3 looks at many variables together, and it counts triangles, independent sets and matchings of a graph.

Part II, Chapters 4 to 6, is on sources, which produce letters. In Chapter 4 the law of large numbers shows that a long word almost always has a probability near $2^{-nH}$. Chapter 5 turns this into codes, from Huffman's tree to arithmetic coding. In Chapter 6 the law of the source is not known, and the code learns it from the text.

Part III, Chapters 7 to 9, is on channels, which make errors. Chapter 7 defines the capacity and computes it. Chapter 8 proves that no code can be faster. Chapter 9 proves that good codes exist at each speed below the capacity, and it builds one family of them for the erasure channel. For channels with finite alphabets the theory is then complete.

Part IV, Chapters 10 to 12, leaves the finite world and the single line. In Chapter 10 the signal is a real number with a limit on its power, and the noise is normal. In Chapter 11 the receiver accepts a copy that is almost right, so fewer bits are enough. In Chapter 12 two senders share one channel, or one sender speaks to two receivers. The last chapter ends at questions that are open.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that the definitions and proofs of its sections use, and the program of @fig:p5-chapter-graph checks this section by section. Some sections also state a result from outside the path, or name one to compare. The statement is enough there. The first section of each chapter is its opening question, and it is short, so read it as well.

- The milestone: Sections 1.2 to 1.5, 1.7, 2.2 to 2.5, 4.2, 4.3 and 4.6. Then read Sections 7.2 to 7.4, 7.7, 8.2 to 8.4, 9.2, 9.3 and 9.8.
- Compression: Sections 1.2 to 1.5, 2.2, 4.2, 4.6 to 4.8, 5.2 to 5.8, 6.2, 6.3, 6.5 and 6.6.
- Counting with entropy: Sections 1.2 to 1.5 and 3.2 to 3.8.
- Statistics: Sections 1.2 to 1.5, 2.2 to 2.5, 2.7 to 2.9, 7.2 to 7.4, 7.8, 8.2 and 8.7.
- The Gaussian channel: Sections 1.2 to 1.5, 2.2 to 2.4, 7.2 to 7.4, 8.3, 8.6, 9.4 and 10.2 to 10.7.
- Storing with errors: Sections 1.2 to 1.5, 1.7, 2.2 to 2.5, 4.2, 4.3, 7.2 to 7.4 and 7.7. Then read Sections 8.2 to 8.4, 9.2, 9.3, 10.2, 10.3, 10.8, 11.2, 11.4 to 11.6 and 11.9.
- Networks: Sections 1.2 to 1.5, 2.2 to 2.5, 4.2, 4.3, 7.2 to 7.5, 8.2, 8.3, 8.6, 9.2 and 9.4. Then read Sections 10.2 to 10.6 and 12.2 to 12.9.
- The path to modern coding theory: Sections 1.2 to 1.5, 1.7, 2.2 to 2.5, 4.2, 4.3, 7.2 to 7.5 and 7.7. Then read Sections 8.2 to 8.4, 8.6, 9.2 to 9.7 and 10.2 to 10.6.
- The path to additive combinatorics: Sections 1.2 to 1.5, 2.2, 2.3, 2.5, 3.2, 3.4, 3.8 and 3.9.
- A course of one semester: Sections 1.2 to 1.5, 1.7, 2.2 to 2.5, 2.7, 3.4, 4.2, 4.3, 4.6 and 4.7. Then read Sections 5.2 to 5.7, 6.2, 6.3, 7.2 to 7.7, 8.2 to 8.4, 9.2, 9.3, 9.8 and 10.2 to 10.4.
