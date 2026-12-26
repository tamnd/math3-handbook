---
title: Lattices and learning with errors
---

Shor's algorithm, on a quantum computer of useful size, would break every public-key system of Part II. This chapter builds public-key cryptography on a different problem: to find a short vector in a lattice. A lattice is easy to describe by a basis, and @fig:latw-bases shows two bases of one lattice in the plane. With the good basis the short vectors are in plain view. With the bad basis they are hidden, and in dimension $500$ every known algorithm needs an enormous time to find them.

::: figure fig:latw-bases {fig=c9-latw-bases width=1.0}
The running lattice $y \equiv 3x \pmod{11}$ with the good basis $(1, 3)$, $(3, -2)$ and its cell (accent), and the bad basis $(23, 14)$, $(37, 23)$ and its cell (ink). Both cells have area $11$. The thin cell is long, and many lattice points lie close to it.
:::

The chapter turns this gap into cryptography. It measures short vectors with Minkowski's theorem and finds them, up to an exponential factor, with the LLL algorithm. It then defines two problems on random instances, short integer solutions and learning with errors, and builds Regev's encryption scheme on the second. The milestone of the volume is Regev's theorem: an algorithm that breaks the scheme gives a quantum algorithm for lattice problems on every lattice, not only on random ones. Gaussians on lattices are the tool of the proof.

## Goals

After this chapter you can:

- decide whether two bases span one lattice, compute its determinant and its dual, and bound its shortest vector by Minkowski's theorem;
- run the LLL algorithm and the nearest plane algorithm by hand in small dimensions, and prove their guarantees;
- recover the key of a signer whose nonces are too short, with a lattice and LLL;
- define SIS and LWE, prove that a hash function from SIS resists collisions, and prove that search and decision LWE are equivalent for a prime modulus;
- encrypt and decrypt with Regev's scheme, choose its parameters so that it always decrypts, and prove its security from decision LWE with the leftover hash lemma;
- compute Gaussian sums on a lattice, and use the smoothing parameter to show that a Gaussian modulo a lattice is nearly uniform;
- state Regev's worst-case theorem, follow the steps of its proof, and count the steps of its iteration for given parameters.

## Prerequisites

From Chapter 1 you need the advantage and the distinguisher (@def:secd-distinguisher, @prop:secd-tv-optimal), the hybrid argument (@thm:secd-hybrid), [[negligible-function|negligible functions]] (@def:secd-negligible) and reductions (@def:secd-reduction). From A1 you need the [[determinant|determinant]] as a volume (@thm:det-volume) and the [[gram-schmidt|Gram-Schmidt process]] (@alg:gram-schmidt, @thm:gram-schmidt). From A3 you need that an integer matrix with determinant $\pm 1$ has an integer inverse (@prop:fab-unimodular), and that the index of a subgroup of $\mathbb{Z}^n$ is a determinant (@prop:fab-index-det). From P1 you need the union bound (@thm:union-bound), Hoeffding's inequality (@thm:hoeffding), the [[total-variation-distance|total variation distance]] (@def:total-variation) and the [[normal-distribution|normal law]] (@def:normal-law). From N5 you need the [[theta-function|theta function]] (@def:gz-theta, @prop:gz-theta), and from T4 the signatures [[ecdsa|ECDSA]] (@def:eccr-ecdsa, @prop:eccr-nonce-reuse). The section on Gaussians states the Poisson summation formula, and two Link sections at the end point to its proof in N8 and to the geometry of numbers in T2. Neither is needed to read the chapter.
