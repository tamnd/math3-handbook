---
title: Notes
---

## History

Observability, its duality with controllability and the idea of a canonical realization all arose in the early 1960s. So say Sontag's notes in Section 6.9 [@sontag1998], and among the early works they name Kalman's paper of 1960 on optimal control [@kalman1960b]. By the same notes, Kalman's first paper on filtering [@kalman1960] already mentions a duality. It joins the linear quadratic problem of feedback and the estimate of the state. Chapter 7 returns to that filter.

Kalman's paper of 1963 on the description of linear systems [@kalman1963] has an abstract. It states that the inputs and outputs determine only the part that is completely controllable and completely observable. @thm:obsv-four-parts and @prop:obsv-external make this exact. The same abstract announces methods for irreducible realizations of a matrix of impulse responses. It also announces a procedure for the least number of state variables of a matrix of transfer functions. @thm:obsv-minimal is a result of this kind.

The construction of @thm:obsv-ho-kalman carries the names of Ho and Kalman, after their paper of 1966 [@hokalman1966]. Its title speaks of the effective construction of linear models with a state from functions of the input and the output.

By Sontag's notes in Section 6.9, one calls the eigenvalue condition for sampling the sampling theorem, or the theorem of Shannon. It is a basis of digital signal processing. The same notes warn about @sec:obsv-hankel: a small change of the Markov parameters gives, as a rule, a sequence that no system realizes. They also say that the realization procedures of that book are numerically unstable as stated, and that modified forms are stable.

## Where it goes

Chapter 4 builds an observer, a system whose state follows the state of the plant, and it exists exactly when the pair $(C, A)$ is detectable. Chapter 4 then joins it with a feedback of the state. Chapter 6 uses detectability to show that the optimal feedback of the regulator is stable. Chapter 8 works with realizations that are stabilizable and detectable, and with minimal realizations of rational matrices. Chapter 12 proves the observability inequality (@eq:obsv-inequality) for a string, in a space of infinite dimension, and deduces exact controllability from it.

## Other books

Chapter 6 of the book of Sontag [@sontag1998], with the title "Outputs", treats observability, also for nonlinear systems by linearization, and the theory of realizations, with partial and abstract realizations. Chapter 3 of the book of Trentelman, Stoorvogel and Hautus [@trentelmanstoorvogelhautus2001], "Systems with inputs and outputs", treats these questions with subspaces. Its Chapter 5, "Conditioned invariant subspaces", continues with subspaces that come from an output. The book of Hespanha [@hespanha2018] has the chapters "Observability" and "Minimal realizations", in the language of the state.

In Mathlib [@mathlib2026], `Matrix.rank_transpose` says that a matrix and its transpose have the same rank, the step from $\mathcal{C}(A, B)$ to $\mathcal{O}(B^{\mathsf T}, A^{\mathsf T})$ in @thm:obsv-duality. `Matrix.aeval_self_charpoly` is the theorem of Cayley and Hamilton, which turns the condition for all powers $A^k$ into one for $k < n$ in @thm:obsv-kalman.
