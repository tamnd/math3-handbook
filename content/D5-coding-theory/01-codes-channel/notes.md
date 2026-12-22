---
title: Notes
---

## History

C. E. Shannon founded the subject in 1948 with "A mathematical theory of communication" [@shannon1948]. He defined the capacity of a noisy channel and proved that every rate below it can be reached with failure as small as we like, with a code chosen at random. The same paper gives, as an example, a code of 7 bits that corrects one error, and credits it to R. W. Hamming.

Hamming worked at Bell Telephone Laboratories. The relay computers built there checked themselves, and a failed check at night or on a weekend often stopped a computation. He looked for codes that also find the wrong bit. His paper of 1950 gives the code of length 7 with the check bits at the places 1, 2 and 4 [@hamming1950]. It also gives the view of codes in the cube, with the distance that now has his name, and the count of disjoint balls of @ex:chan-no-six.

M. J. E. Golay published a note of one page in 1949 [@golay1949]. It gives the binary code of length 23 with $2^{12}$ codewords that corrects three errors and the ternary code of length 11 with $3^6$ codewords that corrects two. Both meet the count of disjoint balls with equality, as $2^{12} \cdot V_2(23, 3) = 2^{23}$ shows. Chapter 3 builds them.

The form of the proof in @sec:chan-shannon follows the one in the book of van Lint [@vanlint1999], which also bounds the number of errors by Chebyshev's inequality.

## Where it goes

Chapter 2 makes the codes linear, so that a matrix describes them and the syndrome decodes them. Chapter 3 builds the Hamming and Golay codes and shows that their balls fill the space. Chapter 4 proves the bounds of the plane of rate and relative distance with the entropy estimate of @thm:chan-ball-entropy. Chapter 13 meets the function $h_q$ again: a list decoder can correct a fraction $\rho$ of errors at every rate below $1 - h_q(\rho)$, a twin of Shannon's $1 - h(p)$.

## Other books

[@vanlint1999, Chapter 2] proves Shannon's theorem for the binary symmetric channel with the same decoder. [@roth2006, Chapter 1] treats channels, block codes and maximum likelihood decoding. [@macwilliams1977] is the classical reference book of the subject, and its first chapter starts from the same examples.
