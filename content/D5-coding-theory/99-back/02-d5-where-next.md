---
title: Where to go next
---

You can now build a linear code, find its distance and decode it by syndromes, and you can say how close it comes to the bounds. You can treat a cyclic code as an ideal, and decode a Reed-Solomon code up to half its distance by finding the polynomial whose roots mark the errors. You can compute the weights of a dual code by the MacWilliams identity and find designs in the words of a code. You can decode an expander code in linear time. You have read the proof of the algorithm of Guruswami and Sudan, which goes beyond half the distance and returns a short list. These skills open several roads.

## P19 Modern Coding Theory

Chapter 1 proved that good codes exist for the binary symmetric channel, but its proof chose them at random. P19 builds codes that come close to the limit in practice. It treats the codes with sparse checks of Chapter 12 with a decoder that passes probabilities along the edges of the graph, called belief propagation. It takes up the folded Reed-Solomon codes that Section 13.8 named, and codes that can be read or tested from a few symbols. Its milestone is the theorem of Arıkan (2009) that polar codes reach the capacity of every binary symmetric memoryless channel. It needs P5 Information Theory as well.

## D16 Pseudorandomness

Chapter 12 used expander graphs, and Chapter 13 decoded to a list. D16 shows that expanders, list-decodable codes, randomness extractors and pseudorandom generators are one kind of object seen in four ways. It builds extractors from codes by Trevisan's construction, and explicit expanders by the zig-zag product. Its milestone is the theorem of Reingold (2008): two vertices of an undirected graph can be tested for connection with logarithmic memory and no random bits. It needs D14 Computational Complexity as well.

## D19 Designs and Decompositions

Chapter 11 found the Steiner system $S(5, 8, 24)$ in the Golay code. Such small designs from algebra are rare, and codes do not give a design for every choice of the parameters. D19 asks when a design exists, and answers with random choice and absorption. It treats finite geometries, difference sets, Latin squares and decompositions of graphs. Its milestone is the existence of designs, proved by Keevash in 2014: every large enough set whose size satisfies the divisibility conditions carries a Steiner system. It needs D7 Extremal Combinatorics as well.

## C38 Quantum Computation

Section 2.4 studied codes that lie inside their dual code. A quantum computer needs codes that correct errors without reading the data, and pairs of classical codes, each containing the dual of the other, give such codes. C38 treats qubits, the algorithms of Shor and Grover, and quantum error correction. Its milestone is the existence of good quantum codes with sparse checks, by Panteleev and Kalachev and by Leverrier and Zémor (2022). It needs C14 and D14 as well.

## D22 and D25

Two later volumes start from D16. D22 Spectral Graph Theory and Expanders returns to the eigenvalues of Section 12.6. It constructs graphs whose eigenvalues are as small as possible, and ends with the solution of the Kadison-Singer problem by Marcus, Spielman and Srivastava. D25 Probabilistically Checkable Proofs writes a proof as a word of a code, so that a verifier who reads a few symbols catches an error with good probability. It uses the Hadamard and Reed-Muller codes of Chapter 9. It needs D9 Boolean Functions as well.

## Alongside this book

P5 Information Theory treats entropy and channel capacity, and proves Shannon's theorem for every discrete channel without memory; Chapter 1 proved it for one channel. D4 Probabilistic Method proves the bound of Gilbert and Varshamov by deleting words from a random code, where Chapter 4 chose the words one at a time. G2 Classical Geometry treats finite projective planes, which Chapters 3 and 11 met as the seven triples of the Hamming code. T1 Elementary Number Theory proves the law of quadratic reciprocity. The law decides when a prime $q$ is a square modulo a prime $p$, and Section 6.6 answered this question for $q = 2$. A8 Representations of Finite Groups treats the characters of every finite group, and Chapter 10 used the characters of the additive group of a field.

## Books

MacWilliams and Sloane, The Theory of Error-Correcting Codes, is the standard reference for Chapters 3 to 11, with tables and long lists of results [@macwilliams1977]. Roth, Introduction to Coding Theory, is closest to this book in its treatment of Reed-Solomon codes, their decoders and list decoding [@roth2006]. Huffman and Pless, Fundamentals of Error-Correcting Codes, treats linear codes, self-dual codes and designs in full, with many exercises [@huffmanpless2003].
