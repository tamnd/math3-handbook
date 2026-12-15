---
title: Notes
---

## History

Fermat knew which small primes divide numbers of the form $x^2 + 1$ and $x^2 - 2$, and Euler spent many years on the question of which primes divide $x^2 - a$. He found the criterion of @thm:qres-euler-criterion in the 1740s and proved it in a paper written in 1755 and printed in 1761 [@euler1761]. In the same work he studied the residues of higher powers, the subject of @thm:ord-power-residue.

Adrien-Marie Legendre introduced the symbol $\left(\frac{a}{p}\right)$ in his *Essai sur la théorie des nombres* of 1798 [@legendre1798]. With it he stated quadratic reciprocity in the form that Chapter 4 proves, but his proof had gaps. Gauss devoted Section 4 of the *Disquisitiones Arithmeticae* of 1801 to quadratic residues [@gauss1801]. He found the cases $-1$, $\pm 2$, $\pm 3$, $\pm 5$ and $\pm 7$ one by one, and then gave the first complete proof of reciprocity. The lemma of @thm:qres-gauss-lemma comes from his third proof, published in 1808.

Alberto Tonelli published his square root algorithm in 1891 [@tonelli1891], and Michele Cipolla gave his method in 1903. Daniel Shanks found the method of @alg:qres-sqrt again and described it in 1973 [@shanks1973]. Since then it has been the standard method for prime moduli.

The least nonresidue has a long history of its own. Ivan Vinogradov proved in 1919 that $n_p < p^{c}$ for each $c > 1/(2\sqrt{e})$ and large $p$. David Burgess improved the exponent to $1/(4\sqrt{e})$ in 1957 [@burgess1957], with a new bound for sums of Legendre symbols over short intervals. Eric Bach proved the bound $n_p < 2 (\ln p)^2$ under the generalized Riemann hypothesis in 1990 [@bach1990]. With it, the Tonelli-Shanks algorithm becomes deterministic, under that hypothesis.

## Where it goes

Chapter 4 proves quadratic reciprocity, which computes $\left(\frac{q}{p}\right)$ from $\left(\frac{p}{q}\right)$, and extends the symbol to odd moduli as the Jacobi symbol. Chapter 6 starts from a square root of $-1$ modulo a prime $p \equiv 1 \pmod 4$, found as in @sec:qres-minus-one-two, and writes $p$ as a sum of two squares. Chapter 11 turns Euler's criterion into the Solovay-Strassen test for primes. Outside this volume, the counts of @sec:qres-sums are the first cases of counting points on curves over finite fields, a subject of T2.

## Other books

[@irelandrosen1990, Chapter 5] treats residues, Gauss's lemma and reciprocity in a few pages, with more algebra. [@nivenzuckerman1991, Section 3.1] has the material of this chapter with many exercises, including congruences modulo $2^k$.
