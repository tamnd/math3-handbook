---
title: Notes
---

## History

Aleksandr Lyapunov defended his doctoral thesis on the general problem of the stability of motion in 1892, in Russian. A French version appeared in 1907, and an English translation by A. T. Fuller of the French version appeared in 1992 [@lyapunov1992]. Lyapunov studies a given motion of a mechanical system and the perturbed motions that start near it, in the deviations $x_1, \dots, x_n$ from the given motion. He gives two methods. The first expands the solutions in series and is close to the linearization of Chapter 9. The second, the subject of this chapter, uses a function $V$ of the deviations and the sign of its derivative along the equations. It proves stability without solving the equations. Lyapunov proves theorems on stability, on asymptotic stability and on instability with such functions, and he shows that a linear system whose characteristic roots have negative real parts has a quadratic function of this kind. @exr:lyap-lyapunov-paper reads these results.

The idea behind the second method is older. A minimum of the potential energy of a mechanical system without friction is a stable equilibrium, because the energy is conserved. This is the case of @prop:lyap-hamiltonian with the energy as $H$. Lyapunov replaced the energy by any function with the right signs.

The theorem of Section 10.7 carries the name of Nikolai Chetaev, who replaced Lyapunov's condition near the whole equilibrium by a condition on a region $G$. @cor:lyap-lasalle-asymptotic is often named after Evgenii Barbashin and Nikolai Krasovskii. Krasovskii also found the function $\lVert \mathbf{f} \rVert^2$ of @exr:lyap-krasovskii.

Joseph LaSalle published the invariance principle in 1960 [@lasalle1960]. He proved that a bounded solution along which $V$ does not increase tends to the largest invariant set in the set where $\dot V$ vanishes, and he used this to estimate regions of attraction. The principle removed the need for a strict Lyapunov function in many problems of mechanics and of engineering, where friction acts on some variables only, as in the damped pendulum. @exr:lyap-lasalle-paper reads his paper.

## Where it goes

Chapter 11 draws the phase portraits of systems in the plane and uses the functions of this chapter to find where orbits go. Chapter 12 studies the limit points of @lem:lyap-limit-set in the plane, and it proves the theorem of Poincaré and Bendixson: a bounded orbit without equilibria in its limit set tends to a periodic orbit. The circle of @ex:lyap-lasalle-circle and the edge of the basin in @exr:lyap-compute are such orbits.

N10 treats dynamical systems in general. It proves in full the theorem of Hartman and Grobman that @sec:lzn-hartman-grobman states, and its stable manifolds describe the edges of basins, such as the $x_2$ axis in @ex:lyap-gradient-two-wells. C24 uses Lyapunov functions and LaSalle's principle to design feedback that makes an equilibrium stable, and its linear quadratic regulator solves a Riccati equation, a relative of the Lyapunov equation. P4 uses functions that decrease on average along a Markov chain, in the spirit of this chapter, to prove that the chain returns to a finite set.

## Other books

[@hirsch2013, Chapter 9] treats stability of equilibria with Lyapunov functions, gradient systems and Hamiltonian systems in the plane, with many pictures and the damped pendulum. [@teschl2012, Chapter 6] treats the stability of fixed points of a flow, Lyapunov's method and the limit sets of orbits for systems in $\mathbb{R}^n$.

Mathlib has no theory of stability of equilibria and no Lyapunov functions. It has positive definite matrices, `Matrix.PosDef`, the setting of @thm:lyap-equation. The solution of @exr:lyap-lean uses `HasDerivAt.pow`, `HasDerivAt.add` and `antitone_of_hasDerivAt_nonpos` [@mathlib2026].
