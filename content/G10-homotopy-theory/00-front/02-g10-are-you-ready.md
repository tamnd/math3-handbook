---
title: Are you ready?
---

This test checks the skills that this book uses from G5, A10, F6 and G1. It takes about an hour. Write your answers on paper, and then compare them with the answers in @sec:g10-answers at the back of the book. Each answer names the section that teaches the skill. If you answer 12 or more of the 15 questions correctly, start with Chapter 1. If not, read the sections that the answers name for the questions that you missed. Not every chapter needs every question. Chapter 1 needs the questions on topology and Questions 1 to 5. Chapter 2 needs the five lemma (Question 6). Chapter 4 needs Tor and Ext (Question 9) and the Yoneda lemma (Question 10). Chapter 6 needs the spectral sequences (Question 8), and Chapter 7 needs the Bockstein sequence (Question 7). Chapter 9 needs the questions on adjunctions and colimits (Questions 11 and 12), and Chapter 1 uses one adjunction, the one between suspension and loops.

## Homotopy and homology

1. Let $n \ge 2$. Use the covering $S^n \to \mathbb{R}P^n$ to compute $\pi_1(\mathbb{R}P^n)$. Which loops in $\mathbb{R}P^n$ give the generator?
2. The antipodal map $a \colon S^n \to S^n$ sends $x$ to $-x$. What is its degree? Show that a map $f \colon S^n \to S^n$ with $f(x) \ne -x$ for all $x$ is homotopic to the identity.
3. Use cellular approximation to show that each map $S^1 \to S^2$ is homotopic to a constant map. Why does the same argument say nothing about maps $S^3 \to S^2$?
4. The Hopf map $h \colon S^3 \to S^2$ induces $0$ on all reduced homology groups. What is its Hopf invariant, and what does this say about the map $h$?
5. Show that a map $f \colon S^n \to X$ is homotopic to a constant map if and only if it extends to a map $D^{n+1} \to X$.

## Homological algebra

6. State the five lemma for a commutative diagram of abelian groups with exact rows. Which of the four outer maps must be isomorphisms, injective or surjective to get that the middle map is injective?
7. The cochain complex $C$ of $\mathbb{R}P^2$ with its cells is $\mathbb{Z} \xrightarrow{0} \mathbb{Z} \xrightarrow{2} \mathbb{Z}$, in degrees $0$, $1$ and $2$. Compute $H^*(C)$ and $H^*(C/2C)$. Then use the short exact sequence $0 \to C \xrightarrow{2} C \to C/2C \to 0$ to describe the connecting map $H^1(C/2C) \to H^2(C)$.
8. A cohomological spectral sequence converges to $H^*$. On its $E_2$ page the only nonzero groups are $E_2^{0,0}$, $E_2^{4,0}$, $E_2^{0,3}$ and $E_2^{4,3}$, and each of them is $\mathbb{Z}$. This is the pattern of the Hopf fibration $S^3 \to S^7 \to S^4$. Suppose that $H^3 = H^4 = 0$. What is $d_4 \colon E_4^{0,3} \to E_4^{4,0}$, and what is $H^7$?
9. Compute $\operatorname{Tor}_1(\mathbb{Z}/4, \mathbb{Z}/6)$, $\operatorname{Ext}^1(\mathbb{Z}/4, \mathbb{Z}/6)$ and $\operatorname{Ext}^1(\mathbb{Z}/n, \mathbb{Z})$.

## Categories

10. Let $X$ and $Y$ be objects of a locally small category $\mathcal{C}$. Describe all natural transformations $\operatorname{Hom}(-, X) \Rightarrow \operatorname{Hom}(-, Y)$.
11. Let $F$ be left adjoint to $G$. Show that $F$ sends a coproduct to a coproduct.
12. In the category of based sets, what are the coproduct and the product of two based sets $(S, s_0)$ and $(T, t_0)$?

## Topology

13. Show that the quotient $I^n / \partial I^n$ of the cube $I^n = [0, 1]^n$ is homeomorphic to $S^n$.
14. Let $Y$ and $Z$ be spaces. Give $C(I, Y)$ the compact-open topology. Show that a function $K \colon Z \times I \to Y$ is continuous if and only if the function $Z \to C(I, Y)$ that sends $z$ to $t \mapsto K(z, t)$ is continuous.
15. State and prove the tube lemma.
