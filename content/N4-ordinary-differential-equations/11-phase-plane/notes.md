---
title: Notes
---

## History

Henri Poincaré published his memoir on the curves defined by a differential equation in four parts from 1881 to 1886 [@poincare1881a]. He asked what can be said about the solutions of $\frac{dy}{dx} = \frac{Y(x, y)}{X(x, y)}$ without solving it. He found the singular points and named their types: the saddle (col), the node (nœud), the focus (foyer) and the center (centre). He also introduced the index of a closed curve as the number of turns of the field along it. With the index he proved that a closed curve that is an integral curve surrounds singular points whose indices add up to $1$, the statement of @thm:phpl-orbit-encloses. The memoir also introduced limit cycles, the subject of Chapter 12.

Ivar Bendixson took up Poincaré's questions in a long paper of 1901 [@bendixson1901]. Among its results is the criterion that bears his name: in a region where the divergence $\frac{\partial X}{\partial x} + \frac{\partial Y}{\partial y}$ keeps one sign, there is no closed integral curve. His proof is the one with Green's theorem given here for $B = 1$. In a short note of 1937 Henri Dulac multiplied the field by a function before taking the divergence [@dulac1937], which is @thm:phpl-dulac. The search for such a multiplier is an art, and @ex:phpl-dulac-lv shows that the integrating factor of a first integral is the natural first guess.

Alfred Lotka studied a host and a parasite in Chapter VIII of his book of 1925 on physical biology [@lotka1925]. He wrote the two equations of @def:phpl-lotka-volterra, found that the integral curves are closed, and computed the period of the small oscillations. Vito Volterra came to the same equations independently. His son-in-law, the biologist Umberto D'Ancona, had found that the share of predatory fish in the catches of Adriatic ports rose during the First World War, when there was little fishing. Volterra explained this by the model. His note in Nature of 1926 states three laws [@volterra1926]. The populations vary periodically. Their averages over a period do not depend on the initial values. Fishing that removes both species in proportion to their numbers raises the average of the prey and lowers that of the predators. @exr:phpl-volterra-paper works through them.

The theorem of turning tangents, @lem:phpl-hopf, is much older as a belief than as a proof. Heinz Hopf proved it in 1935 with the map that sends a pair of parameters to the direction of the secant [@hopf1935], the proof of @exr:phpl-hopf.

## Where it goes

Chapter 12 studies the limit sets of orbits in the plane. The theorem of Poincaré and Bendixson says that a bounded half orbit without equilibria in its limit set tends to a closed orbit. With trapping regions built from nullclines, as in @sec:phpl-nullclines, it proves that the equations of van der Pol and Liénard have limit cycles. The index and the criterion of Dulac of this chapter limit where these cycles can lie. The volumes G1 and G2 treat the index as the degree of a map from a circle to a circle. They prove the theorem of Poincaré and Hopf: the indices of a vector field on a closed surface add up to its Euler characteristic. The volume G3 proves the theorem of turning tangents for curves with corners. N10 studies flows in the plane in families, with the Hopf bifurcation, in which a focus loses its stability and a limit cycle is born, and the structural stability of portraits.

## Other books

[@strogatz2018, Chapters 6 and 7] treat the phase plane at the level of this chapter, with many models. Chapter 6 has the nullclines, conservative and reversible systems, the pendulum and the index of a curve, and Chapter 7 rules out closed orbits with gradient systems, Lyapunov functions and Dulac's criterion. [@hirsch2013, Chapters 9 and 11] give the nullclines, gradient and Hamiltonian systems, and then the predator and prey systems and competing species as applications in biology. [@teschl2012, Chapter 7] treats planar systems from ecology and from electrical engineering before the theorem of Poincaré and Bendixson.

Mathlib has no phase portraits, no index of a vector field and no criterion of Bendixson and Dulac. Its divergence theorem, `MeasureTheory.integral_divergence_of_hasFDerivWithinAt_off_countable`, holds on boxes, which is not enough for the inside of a closed orbit. The proof of @exr:phpl-lean uses `HasDerivAt.pow`, `HasDerivAt.cos` and `is_const_of_deriv_eq_zero` [@mathlib2026].
