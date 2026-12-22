---
title: Linear codes and syndrome decoding
---

A code for 200 bits of message has $2^{200}$ codewords, more than $10^{60}$ words. No memory holds such a list. This chapter keeps a matrix instead. The code of the figure has 16 codewords, and four of them, the rows of $G$, are enough to write down all the others (@fig:lcod-opening).

::: figure fig:lcod-opening {fig=d5-lcod-opening width=1}
The message $m = 1011$ times the matrix $G$ gives the codeword $0110011$ of the [7,4] Hamming code. The product adds the rows of $G$ where $m$ has a 1, here the rows 1, 3 and 4.
:::

The idea works because the codewords form a subspace, and a basis of 200 vectors describes $2^{200}$ of them. The same linear algebra gives a second matrix that tests whether a word lies in the code. Its value on a received word, the syndrome, depends only on the errors, and a table of syndromes replaces the search over all codewords.

## Goals

After this chapter you can:

- store a linear code as a generator matrix or a parity check matrix, and pass from one to the other;
- read the minimum distance from the weights of the codewords or from the columns of a check matrix;
- compute the dual of a code, and recognize self-dual codes;
- decode with syndromes and coset leaders, and prove that this gives a nearest codeword;
- count linear codes, and use a random one;
- explain how information set decoding works and why it is slow for many errors.

## Prerequisites

From Chapter 1 you need the Hamming distance and weight (@def:chan-weight), the minimum distance (@def:chan-min-distance), nearest codeword decoding (@def:chan-nearest), @thm:chan-correct-detect and the volume of a ball (@thm:chan-ball-volume). One exercise uses the binary symmetric channel (@prop:chan-ml-nearest). From A1 you need [[subspace|subspaces]], [[basis|bases]], [[dimension]], [[row-reduction|row reduction]], the [[null-space|null space]] and the [[rank-of-matrix|rank]] of a matrix, and the Hamming code (@eq:hamming-matrix, @alg:hamming). From A2 you need [[dual-space|dual spaces]] (@thm:dual-annihilator-dimension), nondegenerate forms (@def:form-nondegenerate) and [[quotient-space|quotient spaces]] (@thm:quo-dimension).

From A3 you need the partition into cosets (@prop:cos-cosets-partition) and the orbit-stabilizer theorem (@thm:act-orbit-stabilizer), and from A5 the field with $q$ elements (@thm:ffld-existence). From D1 you need finite probability, linearity of expectation (@thm:linearity-expectation-finite) and Markov's inequality (@prop:dp-markov). From D2 you need the [[gaussian-binomial|Gaussian binomial coefficients]] (@thm:qan-subspace-count) and the order of the general linear group (@thm:qan-gl-order).
