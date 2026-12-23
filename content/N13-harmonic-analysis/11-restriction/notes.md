---
title: Notes
---

## History

Stein found in the 1960s that the Fourier transform of a function in $L^p$ can be restricted to a sphere for some $p > 1$. Fefferman's paper of 1970 contains this result and its use for Bochner-Riesz means [@fefferman1970]. Tomas proved the bound with the exponent $2$ on the sphere for all $p$ below the end point in 1975 [@tomas1975], and Stein proved the end point. In 1974 Zygmund treated both the circle in $\mathbb{R}^2$ and the integer points on a circle [@zygmund1974]. Strichartz studied quadratic surfaces in 1977 and derived space-time bounds for solutions of differential equations [@strichartz1977]. Keel and Tao proved the end point cases with different exponents in space and time [@keeltao1998].

In the plane Carleson and Sjölin proved the bounds for Bochner-Riesz means in 1972 [@carlesonsjolin1972]. In higher dimensions Bourgain went beyond the exponent of Stein and Tomas in 1991 [@bourgain1991]. His proof uses bounds for thin tubes in many directions. Decoupling [@bourgaindemeter2015] and polynomial partitioning [@guth2016] are later tools. Foschi found the best constants in @thm:hrs-strichartz for $n = 1$ and $n = 2$ [@foschi2007].

## Where it goes

Chapter 12 connects restriction with sets that contain a line segment in each direction, and it proves that the ball is not a multiplier on $L^p$ for $p \ne 2$. N22 uses the bounds of Section 11.5, with more exponents, for nonlinear dispersive equations. N36 treats decoupling.

## Other books

[@stein1993, Chapters VIII and IX] proves the Stein-Tomas theorem with an analytic family of operators and treats Bochner-Riesz means. [@mattila2015, Chapters 19 to 21] has the theorem for the sphere and the plane. [@demeter2020, Chapters 1 and 2] starts with restriction and leads to decoupling.

Mathlib has the Fourier transform on $L^1$, $L^2$ and $\mathcal{S}$, and the surface measure of the sphere [@mathlib2026]. It has no restriction theorem.
