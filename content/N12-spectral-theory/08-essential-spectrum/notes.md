---
title: Notes
---

## History

Weyl [@weyl1909] proved that the limit points of the spectrum of a bounded quadratic form, together with its eigenvalues of infinite multiplicity, do not change when a completely continuous form is added. In the same paper he showed that every bounded self-adjoint operator becomes diagonal after a compact perturbation (@exr:essp-weyl-form). The criterion with sequences of @thm:essp-weyl-criterion carries his name. Floquet [@floquet1883] studied linear differential equations with periodic coefficients and their monodromy, and Bloch applied the idea to electrons in crystals in 1928. Kronig and Penney [@kronigpenney1931] solved a periodic model of barriers exactly and found the bands of @eq:essp-kronig-penney in the limit of thin barriers (@exr:essp-kronig-wells). Zhislin, van Winter and Hunziker located the essential spectrum of atoms with several electrons between 1960 and 1966. Simon [@simon1983] showed that $x^2 y^2$ gives compact resolvent although it does not tend to infinity.

## Where it goes

Chapter 9 counts the eigenvalues below $\inf \sigma_{ess}$ by the min-max principle, and Chapter 10 finds the eigenvalues of hydrogen that @thm:essp-schrodinger allows below $0$. Chapter 12 studies the continuous spectrum on $[0, \infty)$ with wave operators. Volume C14 uses the theorem of Hunziker, van Winter and Zhislin for atoms, and N47 studies the almost Mathieu operator and random potentials, whose spectra are not unions of finitely many bands. The Fredholm theory of @sec:essp-fredholm is in N7 Chapter 9.

## Other books

[@reedsimon1978, Sections XIII.4 and XIII.16] proves Weyl's theorem, the theorem of Hunziker, van Winter and Zhislin, and the band structure of periodic Schrödinger operators. [@teschl2014, Chapter 6] treats the essential spectrum and relatively compact perturbations for Schrödinger operators. [@hislopsigal1996, Chapters 7 and 14] gives Weyl's criterion and Weyl's theorem with many examples. [@kuchment2016] surveys periodic operators, Floquet-Bloch theory and the structure of the bands.

Mathlib has compact operators, `IsCompactOperator`, with `IsCompactOperator.add`, `IsCompactOperator.comp_clm` and `IsCompactOperator.clm_comp` for sums and products with bounded operators. It has no essential spectrum, no Weyl sequences and no unbounded self-adjoint operators with a spectral measure [@mathlib2026]. @exr:essp-lean-compact proves that a compact difference is a transitive relation.
