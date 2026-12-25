---
title: Expander codes and linear-time decoding
---

To check a codeword is cheap when each check reads only a few letters. To correct a wrong word looks much harder. The decoders of the last chapters solve equations or multiply polynomials, and their work grows faster than the length. Can a decoder be as cheap as the check itself?

::: figure fig:expc-opening {fig=d5-expc-opening width=0.62}
The $[7, 4]$ Hamming code as a graph. The seven positions are on the left and the three checks are on the right. A word is a codeword exactly when at each check the letters of the joined positions have the sum 0.
:::

In this chapter a code is a graph (@fig:expc-opening), and the decoder flips one bit at a time. Each step looks at a few checks near one position. For the right graphs these small steps correct a fixed fraction of errors, and all steps together take time proportional to the length.

## Goals

After this chapter you can:

- draw the Tanner graph of a check matrix, and bound the rate of its code by the degrees;
- say what a bipartite expander is, and prove that random graphs are expanders;
- find the minimum distance of a code from the expansion of its graph;
- decode by flipping bits, and prove that this corrects a fixed fraction of errors in linear time;
- bound the distance of a code on the edges of a graph by the eigenvalues of the graph.

## Prerequisites

From Chapter 2 you need check matrices, and from Chapter 4 asymptotically good families (@def:cbd-asymptotically-good). From D1 you need bipartite graphs, degrees and the expected value of a sum. Section 12.6 uses the spectral theorem of A1 (@thm:spectral-real).
