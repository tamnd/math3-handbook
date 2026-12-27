---
title: Notes
---

## History

The proof of @ex:lp-euclid is close to the oldest proof in this book. Euclid's *Elements*, written about 300 BCE, proves in Book IX, Proposition 20, that "prime numbers are more than any assigned multitude of prime numbers" [@joyce1996b]. Euclid does not speak of an infinite set. He takes three primes, forms their product plus one, and shows that a prime divisor of this number is a new prime. The form with $n! + 1$ came later.

Advice on how to find and write proofs is also old, but the books that a reader can use are from the twentieth century. George Pólya's *How to Solve It* of 1945 gives a list of questions for each stage of work on a problem: understand the problem, devise a plan, carry out the plan, look back [@polya2014]. The four steps of @sec:reading-proofs follow the same idea from the side of the reader. Leslie Lamport proposed in 1995 that proofs be written as numbered steps, each with its own short proof, so that a reader can see the plan and check each step [@lamport1995]. His structured proofs are close to the tree of goals of @fig:proof-outline, and to the way a Lean proof is built.

The idea that a machine can check a proof goes back to Gottfried Wilhelm Leibniz, who dreamed of a language in which an argument could be settled by calculation. The first practical system was Automath, which Nicolaas de Bruijn started in 1967. In 1976 Kenneth Appel and Wolfgang Haken proved the four-color theorem with a long computer search, and many mathematicians were unhappy that no person could check it. Georges Gonthier and Benjamin Werner checked a full proof in the proof assistant Coq in 2005 [@gonthier2008]. Thomas Hales proved the Kepler conjecture on the packing of spheres in 1998, with long computations that the referees could not fully check. His Flyspeck project finished a formal proof in 2014 [@hales2017].

Leonardo de Moura started Lean in 2013, and the design of Lean 4 was published in 2021 [@demoura2021]. Mathlib began in 2017 as a library for Lean 3, and it moved to Lean 4 in 2023 [@mathlib2020]. At the end of 2020 Peter Scholze asked the Lean community to check a hard theorem of his work with Dustin Clausen, as the "Liquid Tensor Experiment". The community checked the main part in about six months, and the whole proof in 2022. Since then, formal proofs have been used to check new research, and some research groups now write their proofs in Lean from the start.

## Where it goes

Many later volumes of this handbook have Lean statements for their theorems, and many of these statements have Lean proofs. The Lean sections of F1 introduce the syntax that they use. The tactics of @sec:paper-to-lean are enough to read most of the short proofs. Longer proofs add tactics such as `linarith`, `positivity`, `field_simp` and `ext`, and each volume explains a new tactic where it first uses it.

The methods of the first half of this chapter apply to every proof in every volume. The faults of @sec:common-faults come back in new forms. In N1, division by zero becomes division by a function that can vanish, and quantifiers in the wrong order become the difference between continuity and uniform continuity.

## Other books

Pólya's book [@polya2014] is still the best short guide to the search for a proof. Velleman's *How to Prove It* [@velleman2019] is a longer course on the structure of proofs, with many exercises. Hammack's *Book of Proof* [@hammack2018] is free and has many worked proofs to read with the method of @sec:reading-proofs. Lamport's paper [@lamport1995] is short and worth reading after this chapter.

For Lean, Heather Macbeth's *The Mechanics of Proof* [@macbeth2023] is a first course in proofs with each proof in Lean beside the proof in words, at the level of this book. The Natural Number Game [@buzzard2023] proves the rules of @sec:nat-arithmetic in Lean, one level at a time, in a web browser. The Mathlib documentation [@mathlib2026] is the reference for names and statements.
