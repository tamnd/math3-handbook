---
title: Notes
---

## History

Hairer and Mattingly trace Harris's theorem back to Harris's work of 1956, and they gave the short proof of @sec:drmc-harris in a preprint of 2008, published in 2011 [@hairermattingly2011]. Rosenthal turned drift and minorization into explicit bounds for Markov chain Monte Carlo by a coupling [@rosenthal1995]. Mengersen and Tweedie found when the independence sampler and random walk Metropolis converge geometrically [@mengersentweedie1996]. Jarner and Tweedie showed that heavy tails exclude a geometric rate for all chains of random walk type [@jarnertweedie2003]. Brown [@brown1971b] and McLeish [@mcleish1974] proved central limit theorems for martingales under conditions on the conditional variances. Glynn and Meyn bounded the solution of the Poisson equation by the drift function and derived the central limit theorem from it [@glynnmeyn1996]. Jones surveyed the central limit theorem for chains [@jones2004], and Flegal and Jones proved the consistency of batch means [@flegaljones2010].

## Where it goes

Chapter 9 proves a contraction for the unadjusted Langevin algorithm by a synchronous coupling of two chains. The error bars of the later chapters rest on @thm:drmc-chain-clt and on batch means.

## Other books

The survey of Roberts and Rosenthal [@robertsrosenthal2004] covers drift, minorization, coupling and the central limit theorem for chains, with proofs. Durrett [@durrett2019, Section 8.2] proves the martingale central limit theorem by the Skorokhod embedding, with its functional form.

On 2026-12-31, Mathlib has the total variation distance `MeasureTheory.tvDist`, invariant measures of kernels `ProbabilityTheory.Kernel.Invariant` and martingales `MeasureTheory.Martingale`. It also has the characteristic function of a normal law `ProbabilityTheory.charFun_gaussianReal`, and the iterates of a Lipschitz map `LipschitzWith.iterate` [@mathlib2026]. It has no drift condition, no Harris theorem, no Poisson equation for kernels and no central limit theorem for martingales or chains.
