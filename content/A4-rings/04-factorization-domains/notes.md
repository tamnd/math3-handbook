---
title: Notes
---

## History

Euclid proved the lemma that carries his name, and with it the uniqueness of factorization in $\mathbb{Z}$, although he did not state the fundamental theorem in its modern form. Euler computed with numbers $a + b\sqrt{-2}$ and $a + b\sqrt{-3}$ in his algebra of 1770 [@euler1770]. He solved $x^2 + 2 = y^3$ by factoring the left side as $(x + \sqrt{-2})(x - \sqrt{-2})$, and he treated these numbers as if they factored uniquely. For $\mathbb{Z}[\sqrt{-2}]$ this is true (@exr:ufd-sqrt-minus-two), but for $\mathbb{Z}[\sqrt{-3}]$ it is false (@sec:ufd-failure).

Gauss introduced the ring $\mathbb{Z}[i]$ in 1832, in his second memoir on biquadratic residues. He proved that it has unique factorization, found its primes, and stated the law of biquadratic reciprocity in terms of them. Eisenstein used $\mathbb{Z}[\omega]$ in the same way for cubic reciprocity [@lemmermeyer2000].

In 1847 Lamé announced a proof of Fermat's last theorem that used unique factorization for the cyclotomic integers, and Liouville doubted the step at once [@kleiner1998]. Kummer had already seen that the step fails, and in the same year he published his theory of ideal numbers [@kummer1847]. Dedekind turned the ideal numbers into ideals, sets of ordinary numbers, and proved unique factorization of ideals in all rings of algebraic integers [@dedekind1996]. His memoir of 1877 is a good first reading in the theory.

The abstract classes of Euclidean domains, PIDs and UFDs come from the algebra of the 1920s and 1930s. Motzkin found in 1949 a property that every Euclidean domain has and that $\mathbb{Z}[\tfrac{1 + \sqrt{-19}}{2}]$ lacks [@motzkin1949]. Campoli gave a short proof that this ring is a PID [@campoli1988].

## Where it goes

Chapter 5 proves Gauss's lemma and shows that $R[x]$ is a UFD when $R$ is one. So $\mathbb{Z}[x]$ and $F[x_1, \dots, x_n]$ are UFDs, and they are not PIDs. Chapter 6 uses unique factorization in $F[x]$ to test polynomials for irreducibility. Chapter 9 classifies the finitely generated modules over a PID. In that chapter the factorization of this chapter becomes the decomposition of a module into cyclic parts. Chapter 11 studies the rings in which every ascending chain of ideals stops, as @lem:ufd-ascending-principal does for a PID.

T2 Algebraic Number Theory studies the rings of integers of number fields. Each such ring has unique factorization of ideals, as @ex:ufd-ideal-factorization shows for $\mathbb{Z}[\sqrt{-5}]$. The class group measures how far the ring is from a PID. A prime $p$ of $\mathbb{Z}$ splits, stays inert or ramifies in the larger ring, as in @thm:ufd-gaussian-primes. The sums of two squares become one case of the theory of binary quadratic forms.

## Other books

[@dummitfoote2004, Chapter 8] treats Euclidean domains, PIDs and UFDs in the same order as this chapter. It proves that $\mathbb{Z}[\tfrac{1 + \sqrt{-19}}{2}]$ is a PID and not Euclidean, and it finds the primes of $\mathbb{Z}[i]$. [@irelandrosen1990, Chapter 1] proves unique factorization in $\mathbb{Z}$, $F[x]$, $\mathbb{Z}[i]$ and $\mathbb{Z}[\omega]$ by the same Euclidean argument. Its Chapter 9 uses $\mathbb{Z}[\omega]$ for cubic reciprocity, and its Chapter 17 tells the story of Fermat's last theorem for $n = 3$.
