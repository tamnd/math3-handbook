---
title: Notes
---

## History

In 1848 Stokes found that the smooth solutions for a sound wave end after a finite time, and he considered a jump [@stokes1848]. Riemann studied two gases that are separated by a jump, and followed the waves that start from it [@riemann1860]. The conditions at a jump carry the names of Rankine and Hugoniot, who worked with the thermodynamics of gases [@rankine1870; @hugoniot1887].

Burgers studied the equation with viscosity as a model of turbulence [@burgers1948]. Hopf [@hopf1950] and Cole [@cole1951] solved it, and Hopf let the viscosity tend to $0$. Lax [@lax1957] and Oleinik [@oleinik1957] treated general convex fluxes. In the same years the model of traffic appeared [@lighthillwhitham1955; @richards1956], and Godunov published his scheme [@godunov1959]. Kruzkov found the inequalities that work for every flux, in any number of space variables [@kruzkov1970].

## Where it goes

N22 treats systems of conservation laws, such as the equations of a gas. N17 has the theory of viscosity solutions, which plays the part of Kruzkov's theory for Hamilton-Jacobi equations. N11 defines weak solutions of elliptic equations, where the test functions are the same and no selection is needed. Chapter 11 returns to linear equations.

## Other books

[@evans2010, Sections 3.4 and 4.4] has the Lax-Oleinik formula, the Riemann problem, long times and the Cole-Hopf transformation. [@dafermos2016] is the large work on the theory, for one equation and for systems. [@leveque1992] is a short book on theory and numerical methods, and [@leveque2002] continues it.

Mathlib has no theory of conservation laws [@mathlib2026]. The tools of our proofs are there, among them dominated convergence, Lebesgue points and Rademacher's theorem.
