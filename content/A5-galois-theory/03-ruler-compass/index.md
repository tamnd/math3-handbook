---
title: Constructions with ruler and compass
---

Greek geometers left three problems that no one could solve with ruler and compass: double a cube, trisect an angle, and square a circle (@fig:rcc-opening). For two thousand years people tried and failed. In 1837 Pierre Wantzel showed that the first two cannot be done, and his proof is a count of degrees of field extensions.

::: figure fig:rcc-opening {fig=a5-rcc-opening width=0.95}
The three problems. Left: a cube of edge 1 and a cube of volume 2, with edge $\sqrt[3]{2}$. Middle: an angle of $60^\circ$ and its third, $20^\circ$. Right: a circle of radius 1 and a square of the same area, with side $\sqrt\pi$.
:::

The idea fits in one line. Each step with ruler and compass solves an equation of degree 1 or 2. So every length that we can construct lies at the top of a tower of fields in which each step has degree 2, and its degree over $\mathbb{Q}$ is a power of 2. The number $\sqrt[3]{2}$ has degree 3, and 3 is not a power of 2.

S16, Chapter 11, stated the answers and left the proofs to this chapter. We prove that the constructible numbers form a field closed under square roots, and that they are exactly the numbers at the tops of towers of quadratic extensions. From this, the cube cannot be doubled and the angle of $60^\circ$ cannot be trisected. Lindemann's theorem that $\pi$ is transcendental settles the circle, and we state it without proof. The same count of degrees tells us which regular polygons can be constructed: the regular heptagon cannot, and the regular $n$-gon needs $n$ to be a power of 2 times distinct Fermat primes. The last section shows where counting degrees stops. Some numbers of degree 4 are not constructible, and only the Galois group of Chapter 6 can tell.

## Goals

After this chapter you can:

- describe the constructible numbers as the numbers at the tops of towers of quadratic extensions of $\mathbb{Q}$;
- prove that a constructible number has degree a power of 2, and use it to show that a length or an angle cannot be constructed;
- prove that the cube cannot be doubled and that the angle of $60^\circ$ cannot be trisected;
- construct the regular pentagon from $\cos 72^\circ = (\sqrt 5 - 1)/4$, and prove that the regular heptagon and the regular 9-gon cannot be constructed;
- state the condition on $n$ for the regular $n$-gon, and say which part of it this chapter proves.

## Prerequisites

From S16, Chapter 11, you need the rules of ruler and compass (@sec:cns-rules) and the [[constructible-length|constructible lengths]] (@thm:cns-field). From Chapter 1 you need the [[extension-degree|degree of an extension]], the [[algebraic-degree|degree of an algebraic element]], and the tower law with its corollary that degrees divide (@cor:fext-degree-divides). From A4, Chapter 6, you need the test for irreducible cubics (@thm:irrt-degree-three) and Eisenstein's criterion (@thm:irrt-eisenstein). From F1 you need [[euler-phi|Euler's phi function]].
