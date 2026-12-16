---
title: Summary
---

- The real part of a holomorphic function is harmonic. On a simply connected region each harmonic function is the real part of a holomorphic function, so it has a harmonic conjugate (@thm:harm-real-part, @thm:harm-conjugate-exists).
- A harmonic function is the mean of its values on each circle in its region (@thm:harm-mean-value). So it has no interior maximum or minimum unless it is constant, and the Dirichlet problem on a bounded region has at most one solution (@thm:harm-maximum, @cor:harm-uniqueness).
- The Poisson kernel $P_r(t) = \frac{1 - r^2}{1 - 2r \cos t + r^2}$ is positive, has the mean $1$ and concentrates at $t = 0$ as $r \to 1$ (@prop:harm-kernel-properties).
- A harmonic function on a neighbourhood of the closed disc is the Poisson integral of its boundary values (@thm:harm-poisson-formula). For each continuous $g$ the Poisson integral solves the Dirichlet problem in the disc (@thm:harm-dirichlet-disc), and Schwarz's formula gives the holomorphic function with real part $g$ (@prop:harm-schwarz-formula).
- @alg:harm-poisson computes the Poisson integral with the trapezoid rule, and @alg:harm-relax solves the discrete problem by relaxation on a grid.
- Harnack's inequality bounds a positive harmonic function on a disc by its value at the centre (@thm:harm-harnack). It gives Liouville's theorem for harmonic functions and Harnack's principle for increasing sequences (@cor:harm-liouville, @thm:harm-harnack-principle).
- A continuous function with the mean value property is harmonic (@thm:harm-mean-value-converse). With this, a harmonic function that is $0$ on a segment of the real axis, and a holomorphic function that is real there, extend across it by reflection (@thm:harm-schwarz-reflection).
- Harmonic functions describe steady heat, electrostatics and ideal flow. A complex potential $\Phi$ gives the velocity $\overline{\Phi'}$ (@def:harm-complex-potential), and the Dirichlet problem in the half plane has the Poisson kernel $Q_y$ (@prop:harm-half-plane).
