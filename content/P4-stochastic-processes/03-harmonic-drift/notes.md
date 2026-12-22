---
title: Notes
---

## History

George Pólya asked in 1921 whether a random walk on a lattice returns to its start, and he found the change between two and three dimensions [@polya1921]. Joseph Doob's book of 1953 made the convergence theorems for martingales and supermartingales a standard tool [@doob1953]. In the same year F. G. Foster published the paper on the matrices of queuing processes for which the criterion of this chapter is named [@foster1953]. The second name of the criterion refers to Aleksandr Lyapunov, whose functions for differential equations are the subject of the Link section. Sean Meyn and Richard Tweedie extended drift conditions to chains on general state spaces, and their book is the standard reference [@meyn2009].

## Where it goes

The next chapter, on mixing times, asks how fast a chain comes close to its stationary law, and drift conditions control the time before a coupling can start. The chapter on continuous time chains needs drift conditions for a new question, whether a chain can make infinitely many jumps in a finite time. The later chapters on Brownian motion replace $Pf - f$ by half the Laplacian of $f$, and the functions $\log |x|$ and $|x|^{2 - d}$ decide recurrence and transience there.

## Further reading

James Norris (1997) treats hitting probabilities as minimal nonnegative solutions, and recurrence and transience by the same tools [@norris1997]. Rick Durrett (2019) has the martingale convergence theorems and chains in one book [@durrett2019]. Sean Meyn and Richard Tweedie (2009) develop the drift conditions for stability in full, for general state spaces [@meyn2009].

## Lean

Mathlib has `MeasureTheory.Supermartingale` and the convergence theorem for submartingales, `MeasureTheory.Submartingale.exists_ae_tendsto_of_bdd`. @exr:drift-lean-supermartingale derives the case of @lem:drift-supermartingale from it. The process stopped at a random time is `MeasureTheory.stoppedProcess`. Mathlib has no harmonic functions of a transition matrix, no recurrence criterion by drift and no Foster-Lyapunov criterion [@mathlib2026].
