---
title: Notes
---

## History

Church introduced the λ-notation in 1932, in a system of logic [@church1932]. Kleene and Rosser proved in 1935 that the system was inconsistent [@kleenerosser1935], and the pure calculus of this chapter is what survived. Church and Rosser proved confluence in 1936 [@churchrosser1936], and Church used the λ-definable functions to give the first undecidable problem [@church1936a]. Kleene proved that they are the general recursive functions [@kleene1936a], and Turing that they are the functions his machines compute [@turing1937a]. Church's monograph of 1941 collects the theory, for the λI-calculus [@church1941]. Schönfinkel removed bound variables in 1924 [@schonfinkel1924], and Curry built combinatory logic from 1930 [@curry1930]. The proof by parallel reduction is due to Tait and Martin-Löf, and the triangle to Takahashi [@takahashi1995].

## Where it goes

Chapter 6 proves that the halting problem is undecidable, and so whether a term has a normal form (@exr:lcalc-undecidable). Chapter 8 proves Kleene's recursion theorem, the fixed point theorem of this chapter for programs. F7 adds types to the terms, proves that typed terms normalize, and reads typed terms as proofs.

## Other books

[@barendregt1984] is the reference for the untyped calculus, with standardization, Böhm trees and models. [@hindley2008] treats λ-terms and combinators side by side, at the level of this chapter. Mathlib has no untyped λ-calculus; its `Nat.Partrec` is the target of @thm:lcalc-equivalence [@mathlib2026].
