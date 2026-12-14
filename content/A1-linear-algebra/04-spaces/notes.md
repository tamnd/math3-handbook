---
title: Notes
---

## History

Hermann Grassmann worked with sums and multiples of abstract quantities in the 1840s, but his books were hard to read and found few readers. Giuseppe Peano read them, and in 1888 he gave the first list of axioms for what he called a linear system [@peano2000]. A linear system is a set with an addition and a multiplication by real numbers that obey the rules of @def:vector-space. He gave the functions on a set and the polynomials as examples, as @sec:examples does. Few mathematicians used Peano's axioms for decades. Salvatore Pincherle used them around 1900 for spaces of functions, and Hermann Weyl in 1918 and Stefan Banach in 1922 made them part of the standard language. Gregory Moore traces this slow path from Peano to the definition of the textbooks [@moore1995].

Fields other than the real numbers came from algebra and number theory in the nineteenth century, and the finite field $\mathbb{F}_2$ entered engineering with the computer. In 1950 Richard Hamming, at Bell Laboratories, was tired of a relay computer that stopped its work at each error over the weekend. He designed the code of @sec:other-fields, with check bits at the places 1, 2 and 4 so that the syndrome spells the place of the error in base two [@hamming1950]. Codes of this kind still protect the memory of computers today.

## Where it goes

Chapter 5 asks how many vectors a subspace needs for a spanning list. The answer, the dimension, gives the sizes of the subspaces of this chapter: a line has dimension 1, the null space of $A$ has dimension $n - \operatorname{rank} A$, and $\dim(U + W) = \dim U + \dim W - \dim(U \cap W)$. Chapter 6 turns the column space and the null space of a matrix into the image and the kernel of a linear map between any two vector spaces. Chapter 10 adds lengths and angles to a vector space, which the axioms of this chapter leave out on purpose. The vector spaces over $\mathbb{C}$ come back with the eigenvalues of Chapter 8. A2 treats vector spaces over any field, with quotients, dual spaces and infinite bases.

## Other books

[@axler2024, Chapter 1] defines vector spaces over $\mathbb{R}$ and $\mathbb{C}$ at the same time and treats sums and direct sums of many subspaces with care. [@hefferon2020, Chapter Two] gives many examples of spaces and subspaces, and returns to the sequences of @exr:fibonacci-space in a topic on linear recurrences. [@strang2023, Chapter 3] stays with $\mathbb{R}^n$ and puts the column space and the null space first, as the center of the subject. [@roman2008, Chapter 1] works over any field from the start, for a reader who wants the general theory.
