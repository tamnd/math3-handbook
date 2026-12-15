---
title: Notes
---

## History

Fourier described the elimination of variables from linear inequalities in a short note of 1826 [@fourier1826]. Farkas published his lemma in 1902 [@farkas1902], after earlier papers on the inequalities of mechanics. Motzkin took up the method of Fourier again in his dissertation of 1936 at Basel [@motzkin1936], and since then the method carries both names. Linear programming made the lemma of Farkas central after the Second World War, and the simplex method, which `linarith` now uses by default to find its certificates, comes from that time.

Presburger proved in 1929 that the arithmetic of the natural numbers with addition, but without multiplication, is decidable [@presburger1929]. His method, the elimination of quantifiers, is the topic of F8. Pugh adapted the elimination of Fourier and Motzkin to the integers in 1991, with the dark and grey shadows, for the dependence analysis of compilers [@pugh1991]. Nelson and Oppen gave congruence closure in 1980 as a fast decision procedure for equality with function symbols [@nelson1980]. It is the base of the solvers for satisfiability modulo theories, and `grind` takes its design from them.

Aesop is the work of Limperg and From, who call it a white-box best-first search [@limperg2023aesop]: white-box because its users can add and change its rules. The tactics `ring`, `linarith`, `norm_num` and `positivity` were in Mathlib for Lean 3 [@mathlib2020], and they moved to Lean 4 with the rest of Mathlib. `omega` and `grind` are part of Lean 4 itself [@demoura2021].

## Where it goes

A1 solves systems of linear equations by elimination; Section 7.4 does the same for inequalities. The lemma of Farkas returns in C4, on optimization, where it gives the duality of linear programs. F8 proves that Presburger arithmetic is decidable by the elimination of quantifiers, and F5 proves that arithmetic with multiplication is not. Section 3.7 showed the kernel that checks every proof that these tactics produce. Chapter 9 uses the tactics in a larger proof, and Chapter 10 in projects with many authors.

## Other books

*Mathematics in Lean* [@avigad2020mil] introduces `ring`, `linarith`, `norm_num`, `positivity` and `gcongr` in its first chapters, with many exercises. The documentation of each tactic is in its docstring, which the editor shows on hover, and it is the reference for the options that this chapter does not cover.
