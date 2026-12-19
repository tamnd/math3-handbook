---
title: Notes
---

## History

Church introduced the λ-notation in 1932, in a system of logic [@church1932]. Kleene and Rosser proved it inconsistent in 1935 [@kleenerosser1935], and the pure calculus survived. Church and Rosser proved confluence in 1936 [@churchrosser1936], and Church used the λ-definable functions to give the first undecidable problem [@church1936a]. Kleene proved that they are the general recursive functions [@kleene1936a], and Turing that they are the functions his machines compute [@turing1937a]. Schönfinkel removed bound variables in 1924 [@schonfinkel1924], and Curry built combinatory logic from 1930 [@curry1930]. The proof by parallel reduction is due to Tait and Martin-Löf, and the triangle to Takahashi [@takahashi1995].

## Where it goes

Chapter 6 proves that the halting problem is undecidable, and so whether a term has a normal form (@exr:lcalc-undecidable). Chapter 8 proves Kleene's recursion theorem, the fixed point theorem of this chapter for programs. F7 develops the untyped calculus again, adds types to the terms, proves that typed terms normalize, and reads typed terms as proofs.

## Other books

[@barendregt1984] is the reference for the untyped calculus. [@hindley2008] treats λ-terms and combinators side by side. Mathlib has no untyped λ-calculus; its `Nat.Partrec` is the target of @thm:lcalc-equivalence [@mathlib2026].
