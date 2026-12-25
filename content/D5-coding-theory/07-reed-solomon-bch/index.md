---
title: Reed-Solomon and BCH codes
---

A smudge covers a corner of a QR code, and a phone still reads it. A scratch runs across a compact disc, and the music plays on. In both cases some letters of a codeword are wrong or lost. How can the rest give back the message?

::: figure fig:rsb-opening {fig=d5-rsb-opening width=0.62}
The 12 values of the polynomial $f = x^3 + 3x^2 + 1$ over $\mathbb{F}_{13}$ at $x = 1, \dots, 12$. Two of them were changed on the way. Hollow points are the values that were sent there.
:::

The message is a polynomial, and the codeword is a list of its values (@fig:rsb-opening). A polynomial of small degree has few zeros, so two such lists differ in many places. This one fact gives the Reed-Solomon codes. Their distance is the largest that the Singleton bound allows.

## Goals

After this chapter you can:

- encode with a Reed-Solomon code by values and by division, and prove that both ways give the same code;
- find the dual of a generalized Reed-Solomon code;
- prove the BCH bound, and build a BCH code with a promised distance;
- pass from a code over a large field to a code over a small one, and describe the dual by the trace;
- combine two codes by concatenation, and spread a burst of errors by interleaving.

## Prerequisites

From A4 you need the bound on the number of roots (@thm:pring-roots), and from A2 Lagrange interpolation (@prop:dual-lagrange). From Chapter 4 you need the Singleton bound and the MDS codes. From Chapter 5 you need the trace and the transform $V_j = v(\alpha^j)$ (@def:ffc-fourier), and from Chapter 6 the defining set of a cyclic code (@thm:cycc-zeros).
