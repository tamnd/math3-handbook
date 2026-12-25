---
title: Where to go next
---

You can now measure information, compress a source to its entropy, and prove how fast a channel can carry it. You also know a few codes that reach the bound. These skills open several roads.

## Modern Coding Theory

Section 9.7 builds the codes of Arıkan for the erasure channel. The volume P19 on modern coding theory proves the full theorem, for each symmetric channel with two inputs, and this is its milestone. It also has the codes on sparse graphs that are in telephones and disks, and the Reed-Muller codes. It returns to the question of Section 9.4: how near to capacity can a code with 1000 letters be? P19 needs D5 as well.

## Additive Combinatorics

Section 3.8 has the inequality of Ruzsa for entropy. The volume D8 on additive combinatorics studies sets $A$ in a group for which the set of sums $A + A$ is small. Its milestone is the theorem of Gowers, Green, Manners and Tao that Section 3.8 states: over the field with two elements, such a set is covered by few cosets of a small subgroup. The proof replaces the set by a random variable and works with entropy from the start to the end. D8 needs D7, N8, N16 and A3 as well.

## D5 Coding Theory

This book proves that good codes exist, and a random code has no fast decoder. D5 has codes with structure from algebra, such as those of Reed and Solomon, and it decodes them fast. It asks how many errors a code corrects always, and not almost always. Its milestone is the algorithm of Guruswami and Sudan. D5 needs D2 Combinatorics and A5 Galois Theory, and not this book.

## P3 Probability Theory

Here a random variable has finitely many values, or a density. P3 has the general theory with measures, and with it the strong law, martingales and large deviations. The theorem of Sanov in P3 is the general form of the count of types in Section 4.5. P3 needs N6 Measure.

## P8 High-Dimensional Probability

The entropy of a positive random variable is a tool against large deviations. P8 uses it to show that a function of many independent variables is almost constant, if no single variable has much influence. There the inequality of Pinsker of Section 2.7 comes from another proof. The milestone of P8 is Talagrand's majorizing measure theorem. P8 needs P3 and N7 Functional Analysis.

## N16 Ergodic Theory

Section 4.8 states the theorem of Shannon, McMillan and Breiman. N16 proves it for each ergodic system. There entropy belongs to a map, and it shows that two shifts made from coins with different entropies are not isomorphic. The milestone of N16 is Furstenberg's multiple recurrence theorem, which gives long arithmetic progressions in large sets of integers. N16 needs N10, N7 and P3.

## Mathematical Statistics

Section 8.7 proves that no estimator can be better than a bound, and the proof is the inequality of Fano. The volume P7 on mathematical statistics has sharper bounds of this kind. Its milestone is the theorem of Hájek and Le Cam for models that look like a normal one when the sample is large. P7 needs P2 Statistics and P3.

## C9 Cryptography

A cipher must hide a message, so the secret text must tell nothing about it. In the language of this book, a mutual information must be 0. Shannon proved that a perfect cipher needs a key as long as the message. C9 starts there, and then it asks for ciphers with short keys that only an enemy with too much time can break. C9 needs T4 and P1.

## Quantum Computation

A quantum system has an entropy too. It comes from a matrix and not from a list of probabilities, and the entropy of a part can be larger than that of the whole. The volume C38 on quantum computation treats such matrices, their channels and codes for quantum bits. It needs C14, D5 and D14.

## F5 Computability

Chapter 6 compresses a text without its law. One can also ask for the shortest program that prints the text. F5 proves that no algorithm finds its length, and that most words have no short program. F5 needs F2 Logic.

## Other books

Four books cover much of the ground of this one, each with its own order and taste.

- T. Cover and J. Thomas, *Elements of Information Theory*, is the friendly standard, with hundreds of exercises and chapters on betting and on the stock market.
- Y. Polyanskiy and Y. Wu, *Information Theory: From Coding to Learning*, is modern and more general, and it is strong on short codes and on statistics.
- I. Csiszár and J. Körner, *Information Theory: Coding Theorems for Discrete Memoryless Systems*, does almost everything with types, and its bounds hold for each length.
- A. El Gamal and Y.-H. Kim, *Network Information Theory*, starts where Chapter 12 ends, and it is the place to look for what is known on a network.

Reread your own notes with one question in mind. For each coding theorem, which words are typical, and how many of them are there? A reader who can answer this can find most of the rates of this book again without a formula.
