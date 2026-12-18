---
title: Notes
---

## History

Hadamard studied the geodesics of surfaces of negative curvature in 1898 [@hadamard1898]. He cut such a surface into pieces and described a geodesic by the list of the pieces it passes through. Different geodesics have different lists, and the possible lists could be described by rules on neighbouring symbols. This is the first coding of a dynamical system by sequences.

Morse and Hedlund turned the method into a subject and gave it its name [@morse1938]. Their paper of 1938 studies sequences of symbols for their own sake: recurrent sequences, the sequence of Morse, and the number of blocks of length $n$ that a sequence contains. Hedlund's paper of 1969 [@hedlund1969] describes the continuous maps of $\Sigma_N$ that commute with the shift. Each of them is a sliding block code, which computes every symbol of the image from a bounded window of symbols. Parry found the measure of largest entropy on a subshift of finite type, the measure that is now named after him [@parry1964].

Artin and Mazur defined the zeta function of a map in 1965 [@artin1965]. They proved that for a dense set of diffeomorphisms of a compact manifold the numbers $N_n$ grow at most exponentially. So the series @eq:symb-zeta has a positive radius of convergence, and they asked when the function is rational. Bowen and Lanford proved that it is rational for subshifts of finite type and not for all subshifts [@bowen1970].

Adler and Weiss found the Markov partitions of the cat maps [@adler1970]. They used them to show that two such maps of the torus with the same entropy are isomorphic as measure-preserving maps. Sinai and Bowen then constructed Markov partitions for wide classes of hyperbolic maps, so that the subshifts of finite type became models for them. The book of Lind and Marcus [@lind1995] covers the theory of shifts and its use in the coding of data.

## Where it goes

Chapter 9 finds the two-sided shift inside the horseshoe map of Smale and the Hénon map, by a coding of the kind used in @sec:symb-logistic in two directions. Chapter 10 defines chaos by the properties of the shift proved in @thm:symb-shift, and it calls $\log \lambda$ of @thm:symb-growth the topological entropy. The kneading sequences of Chapter 7 are itineraries of the critical point of the logistic map, for $\mu \le 4$, where no point escapes.

## Other books

[@lind1995, Chapters 1 to 4] treats shift spaces, subshifts of finite type and their graphs, the theorem of Perron and Frobenius and the entropy at the level of this chapter. Its later chapters treat the classification of subshifts and the zeta function. [@devaney2003, Chapter 1] gives the shift, the coding of the quadratic family beyond $4$ and the subshifts of finite type, with many exercises.

Mathlib has a general theory of shifts [@mathlib2026]. In `SymbolicDynamics.FullShift`, a configuration is a map `G → A` from a monoid to an alphabet, and `shift g x` is the configuration `fun h => x (g + h)`. With `G = ℕ` this is $\sigma^g$ on the one-sided sequences, and with `G = ℤ` the two-sided shift. The set `cylinder U x` fixes the values on a finite set `U`, with `isOpen_cylinder` and `isClosed_cylinder` as in @prop:symb-cylinders. A `Subshift A G` is a closed set invariant under all the shifts. The set `forbidden F` holds the configurations that avoid a set of patterns. The constructor `Subshift.ofForbidden` gives the subshift $X_F$ of @def:symb-sft. `AddAction.IsTopologicallyTransitive` is the transitivity of @def:symb-transitive for an action. `cantorSet` is the middle thirds Cantor set, with `isClosed_cantorSet` and `isCompact_cantorSet`. @exr:symb-lean uses `Matrix.trace`.
