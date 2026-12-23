---
title: Notes
---

## History

Paul Lévy found the modulus of continuity of Brownian motion with dyadic points [@levy1948]. Andrei Kolmogorov and Vladimir Tikhomirov counted the balls of a net for many classes of functions, and they called the logarithm of this number the $\varepsilon$-entropy [@kolmogorovtikhomirov1959]. Richard Dudley defined the entropy integral of a set in a Hilbert space and showed that a finite integral gives continuous Gaussian paths [@dudley1967]. Vladimir Sudakov connected the supremum of a Gaussian process with the entropy of its index set [@sudakov1969]. Dudley himself gave the credit for the bound @eq:chn-dudley to Sudakov.

Xavier Fernique proved that the integral is also a lower bound for stationary processes (@exr:chn-stationary) [@fernique1975]. In dimension $2$ the exact order in @prop:chn-higher-dimension comes from a theorem on matchings of random points [@ajtai1984]. David Pollard used chaining for empirical processes with the entropy of the class on the sample [@pollard1990].

## Where it goes

Chapter 11 uses entropy bounds for sparse vectors. Chapter 12 replaces the nets by sequences of partitions.

## Other books

Chapter 8 of Vershynin's book treats the same subjects [@vershynin2018]. Chapter 2 of Talagrand's book explains where the entropy integral loses [@talagrand2021]. Chapter 11 of the book of Ledoux and Talagrand has chaining for Orlicz norms, as in @exr:chn-psi1 [@ledouxtalagrand1991].

## Lean

Mathlib has covering numbers as `Metric.coveringNumber`, and the moment condition of Kolmogorov as `ProbabilityTheory.IsKolmogorovProcess` [@mathlib2026]. It has no separable versions and no entropy integral. One step of the chain is in @exr:chn-lean-link.
