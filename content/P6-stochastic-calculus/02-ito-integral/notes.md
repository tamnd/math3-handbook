---
title: Notes
---

## History

Wiener built the measure on continuous paths in 1923 [@wiener1923]. Paley, Wiener and Zygmund defined $\int f \, dB$ for deterministic $f$ in 1933, by an integration by parts for smooth $f$ and a limit in $L^2$ [@paley1933b]; this is the Wiener integral of Section 2.6. Itô defined the integral of a random integrand that does not look into the future in 1944, with the left sums of Section 2.1 and the isometry of Section 2.2 [@ito1944]. Doob's book of 1953 extended the integral to square integrable martingales $M$ for which $\mathbb{E}[(M_t - M_s)^2 \mid \mathcal{F}_s]$ is deterministic [@doob1953]. Kunita and Watanabe treated all square integrable martingales in 1967: they studied the space of square integrable martingales as a Hilbert space, introduced the covariation and the inequality of @thm:qvs-kunita-watanabe, and characterized the integral by @eq:itoi-characterization [@kunitawatanabe1967]. The proof of @thm:itoi-integral by the theorem of Riesz and Fréchet follows their idea.

Wong and Zakai proved in 1965 that ordinary integrals and equations driven by polygonal approximations of $B$ converge to limits with a correction term [@wongzakai1965]. Stratonovich defined his symmetric integral in 1966 [@stratonovich1966]. With it the limits of Wong and Zakai need no correction term, and the chain rule is the ordinary one.

## Where it goes

Chapter 3 proves Itô's formula, the chain rule of the Itô integral, and with it the Stratonovich chain rule and the convergence $\int F'(B^n) \, dB^n \to \int F'(B) \circ dB$ of Section 2.7. Chapter 4 uses the bracket $\langle H \cdot M \rangle = \int H^2 \, d\langle M \rangle$ for Lévy's characterization and for the inequalities of Burkholder, Davis and Gundy. Chapter 5 gives a meaning to equations such as @eq:itoi-wong-zakai and solves them, and shows that the process of @ex:itoi-ou solves $dX = -X \, dt + dB$. Chapter 8 proves the converse of this chapter: every square integrable martingale of the Brownian filtration is a constant plus $\int H \, dB$ for some $H$. For N7, the integral is an example of an isometry between Hilbert spaces that is defined first on a dense subspace and then extended, and @prop:itoi-wiener-gaussian identifies $L^2([0, \infty))$ with the Gaussian space of $B$.

Chapter 9 integrates processes such as $\mathbf{1}_{\{B > 0\}}$ of @ex:itoi-sign in Tanaka's formula, and the correction between $\int \operatorname{sgn}(B) \, dB$ and $|B|$ becomes the local time of $B$ at $0$. Chapter 11 writes the gain of a trading strategy as an Itô integral, as in Section 2.1, and the choice of the left end is the rule that a trader does not see the future. The planned volume P11 Stochastic PDE integrates against a noise in space and time. Its rough paths give a meaning to $\int B \, dB$ path by path, once a second order term is chosen, and the two natural choices of that term give the Itô and the Stratonovich integrals of this chapter.

## Other books

[@karatzasshreve1991, Section 3.2] constructs the integral on $L^2(M)$ through simple processes and the isometry, and proves the characterization by covariations as a proposition. [@revuzyor1999, Chapter IV] takes the characterization of @thm:itoi-integral as the definition, as this chapter does. [@legall2016, Chapter 5] proves the same characterization and extends the integral to continuous semimartingales, in a shorter form.

Mathlib has Gaussian laws on $\mathbb{R}$ (`ProbabilityTheory.gaussianReal`), Gaussian processes (`ProbabilityTheory.IsGaussianProcess`) and the predictable σ-algebra of a filtration (`MeasureTheory.Filtration.predictable`), but no stochastic integral and no Itô isometry at the commit used for this volume [@mathlib2026]. Outside Mathlib, Degenne, Ledvinka, Marion and Pfaffelhuber build Brownian motion in Lean [@degenneledvinkamarionpfaffelhuber2025], and Coelho builds the Itô integral against Brownian motion on $[0, T]$ as an isometry, in a project on top of theirs [@coelho2026]. Both were preprints, not refereed, on 2026-12-24. @exr:itoi-discrete-ito proves the algebraic identity behind @eq:itoi-left-identity in Lean.
