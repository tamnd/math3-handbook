---
title: Notes
---

## History

LaSalle published his invariance principle in 1960 [@lasalle1960]. Sontag proves what he calls a weak version of what is often called the LaSalle invariance principle [@sontag1998, Section 5.7, p. 226]. Massera proved the converse theorem for asymptotic stability in 1956 [@massera1956], with a smooth $V$, and a radially unbounded $V$ when the stability is global. Kurzweil extended it to continuous fields [@kurzweil1963]. Sontag reports both results in the notes to his Chapter 5 [@sontag1998, Section 5.10, pp. 258-259]. Barbalat's lemma goes back to a paper of Barbălat of 1959, and Farkas and Wegner give it, with that reference, as the first theorem of their survey [@farkaswegner2016, Theorem 1].

Sontag and Wang proved in 1995 that each input-to-state stable system has a smooth ISS Lyapunov function [@sontagwang1995], and the survey of Sontag states this result [@sontag2008, Theorem 3.4, p. 179]. Artstein proved in 1983 that a control Lyapunov function gives a stabilizing law [@artstein1983]. Sontag found the universal formula of Section 5.5 in 1989 [@sontag1989]. His notes credit the result on control Lyapunov functions to Artstein [@sontag1998, Section 5.10, p. 260]. The same page says that Brockett first stated the necessary condition of Section 5.7 [@brockett1983]. It also reports a result of Coron of 1992: for a large class of systems there are smooth stabilizing laws that depend on the time. The title of his paper names the controllable systems without drift. When such a system satisfies the hypotheses of @cor:lyct-driftless, no locally Lipschitz law that depends only on the state stabilizes it. On p. 259 Sontag notes that the book of Krstić, Kanellakopoulos and Kokotović treats backstepping systematically. The swing-up by energy is the subject of a paper of Åström and Furuta [@astromfuruta2000].

The study of invariant sets goes back to Nagumo, who gave in 1942 necessary and sufficient conditions for the invariance of a set. We know this paper only through the survey of Ames and his coauthors [@ames2019, Section I.A]. Control barrier functions and the quadratic program that filters a nominal law are from the paper of Ames, Xu, Grizzle and Tabuada of 2017 [@ames2017].

## Where it goes

Chapter 6 finds a gain from a Riccati equation, and the solution of that equation gives a quadratic Lyapunov function for the closed loop. Chapter 8 uses Lyapunov functions again for loops with a nonlinear element. Section 11.7 builds laws that depend on the time for the unicycle of @ex:lyct-unicycle, and it proves their effect with part 3 of @thm:lyct-global. The safety filter of Section 5.8 is a projection on a half space, the simplest case of the quadratic programs of C4.

## Other books

Chapter 5 of the book of Sontag [@sontag1998] treats Lyapunov functions, control Lyapunov functions, the universal formula and Brockett's condition, close to Sections 5.2, 5.5 and 5.7. The survey of Sontag [@sontag2008] treats input-to-state stability in depth. Coron's book [@coron2007] treats stabilization by laws that depend on the time and the obstructions to continuous laws.

In Mathlib [@mathlib2026], `omegaLimit` is the $\omega$-limit set of a set of starts under a map of the time and the state, with a filter on the time. For the filter of $t \to \infty$ and a single start it is the set of limit points of @lem:lyap-limit-set. `Metric.infDist` is the distance from a point to a set, in which LaSalle's theorem states its conclusion. `norm_le_gronwallBound_of_norm_deriv_right_le` is a form of Grönwall's inequality, with a derivative from the right; step 4 of the proof of @thm:lyct-nagumo uses the integral form @lem:fbck-gronwall instead. `Real.sqrt_pos` and `Real.sq_sqrt` are the facts on square roots that the Lean exercise needs. Mathlib has no Lyapunov functions and no control systems, so the theorems of this chapter have no Lean tie.
