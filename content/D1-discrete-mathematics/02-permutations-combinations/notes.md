---
title: Notes
---

## History

Counts of selections are among the oldest results of combinatorics. Writers in India counted the ways to mix flavours, perfumes and the long and short syllables of a verse many centuries before Europe did. In the twelfth century Bhaskara II gave the rules for arrangements and selections that this chapter proves. In 1321 Levi ben Gerson proved the formulas for $n!$, $n^{\underline{k}}$ and $\binom{n}{k}$ by an argument close to induction. [@knuth2011, Section 7.2.1.7] tells this history in detail.

The rule of @alg:next-permutation for the next permutation in lexicographic order goes back to Narayana Pandita in fourteenth century India, and it was found again many times [@knuth2011, Section 7.2.1.2]. B. R. Heap published his method in 1963 [@heap1963], for programs that needed all permutations with as little work as possible between one and the next.

The table of balls and boxes in Section 6 is due to G.-C. Rota, in lectures of the 1960s, and [@stanley2012, Section 1.9] made it known under the name "twelvefold way". The table is a map of the first half of enumerative combinatorics: each cell leads to a theory.

The formula of @exr:sel-burnside is called Burnside's lemma after the book of W. Burnside from 1897 [@burnside1897]. Burnside credited it to G. Frobenius, and A. Cauchy knew it earlier. Its proof in the exercise is a double count of pairs, as in Chapter 1. The lemma counts objects up to any group of symmetries, not only turns, and Polya's theory of counting builds on it.

## Where it goes

Chapter 3 compares the two meanings of $\binom{n}{k}$ and proves identities by counting, many of them with the lattice paths of Section 2. Chapter 5 counts surjections and fills a cell of the twelvefold way, and Chapter 8 fills the cells with Stirling numbers and partitions. Chapter 7 finds stars and bars again as the coefficients of $1/(1 - x)^n$. P1 Probability uses the counts of this chapter in each problem with cards, dice or committees. D2 Combinatorics extends the division rule of Section 5 to Polya's theory of counting under symmetry, and A2 studies the permutations of a set as a group.

## Other books

[@lovasz2003, Chapters 1 and 3] covers the same counts at the same pace, with puzzles. [@levin2019, Chapter 1] is free online and has many exercises on stars and bars and on lattice paths. [@graham1994, Chapter 5] treats binomial and multinomial coefficients with the falling factorial notation of this chapter. [@stanley2012, Chapter 1] covers the twelvefold way in full. [@knuth2011, Section 7.2.1] is the reference for programs that list permutations and combinations.
