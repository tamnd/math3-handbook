---
title: Notes
---

## History

The sum rule and the product rule are as old as counting itself, and nobody can name the first person who used them. Early texts in India, in the Middle East and in Europe used them for many counts. They counted the words that can be made from an alphabet, the tastes that can be mixed from a list, and the meters of a poem. These counts are the subject of Chapter 2, which tells part of that story.

The handshake count is older in print than most of graph theory. Euler wrote it in 1736 in his paper on the seven bridges of Konigsberg, published in 1741 [@euler1741]. He observed that the numbers of bridges at the four parts of the town add up to twice the number of bridges, since each bridge has two ends. The proof of @prop:handshake-count is his argument in other words. The formula $v - e + f = 2$ of @ex:cnt-soccer-ball is also his, from a later paper.

Double counting has many names. Some books call it the Fubini principle, after the theorem on the order of integration in a double integral, since @eq:cnt-double changes the order of a double sum in the same way. Others call it counting in two ways. [@aigner2018] has a chapter on it, with proofs that fit into a few lines.

The bijective proof became a method of its own in the twentieth century. [@stanley2012] asks in many exercises for a combinatorial proof, by a bijection or by a double count, and it rates each exercise by how hard it is. [@benjamin2003] proves more than two hundred identities, each by a count of one set in two ways.

The tables of 0s and 1s with given row and column sums of @exr:cnt-permutation-matrices have a long history in statistics, where they are tables with fixed totals. Anand, Dumir and Gupta found the count for sums 2 by generating functions in 1966 [@anand1966], and for general sums no closed formula is known.

## Where it goes

Chapter 2 uses the product rule to count arrangements and selections, and Chapter 3 shows that the number $s(n, k)$ of @ex:cnt-complement-bijection is the binomial coefficient. Chapter 4 turns the sum rule into the pigeonhole principle, and Chapter 5 repairs the sum rule for sets that overlap. The handshake count comes back in Chapter 9 as the first theorem on graphs. P1 Probability divides one count by another, and each probability on a finite set with equal chances is a count of this chapter. D2 Combinatorics makes the bijective proof its main tool.

## Other books

[@lovasz2003, Chapter 1] covers the same rules with many puzzles, and it is the closest book to this chapter. [@levin2019, Chapter 1] is free online and has many exercises with hints. [@stanley2012, Chapter 1] is harder and goes much further; its first section counts with bijections from the first page. [@benjamin2003] is a book of counting proofs that a reader of this chapter can start at once.
