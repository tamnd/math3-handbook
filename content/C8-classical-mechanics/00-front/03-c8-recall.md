---
title: What C8 recalls from N4 and G4
---

This book does not define again what N4, G4 and the rest of its closure have defined. This page lists what it recalls, one short paragraph for each group of ideas, in the order in which the chapters first use them. Each paragraph names the labels of the earlier volumes, so you can open the definition or the theorem itself. The page ends with the systems that run through the book. A short Python program checked every number of this page.

## Used from Chapter 1 on

**Flows and first integrals.** N4 proved that $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ has one solution for each initial value when $\mathbf{f}$ is locally Lipschitz (@thm:exu-picard-lindelof). The solutions form the flow $\varphi_t$ (@def:exu-flow, @thm:exu-flow), whose curves are the orbits (@def:exu-orbit). An equilibrium is a zero of $\mathbf{f}$ (@def:foe-equilibrium). A first integral is a function $H$ with $\nabla H \cdot \mathbf{f} = 0$, so it is constant along each solution (@def:exu-first-integral). Every chapter uses these words.

**Mass, speed and period.** The school volumes measure mass (S4), the angular speed of a turning point (@def:rad-angular-speed) and the period of a periodic function (@def:wav-periodic). Chapter 1 uses them for the motion of points.

**Center of mass and moment of inertia.** N2 defined the center of mass of a body with a density and its moment of inertia about an axis (@def:centre-of-mass, @def:moment-of-inertia). Chapter 1 uses the center of mass of a system of points, and Chapter 6 builds the inertia tensor from the moments.

**Conservative fields.** A field $\mathbf{F}$ is conservative when $\mathbf{F} = \nabla f$ for a function $f$, its potential (@def:conservative-field). Its line integrals depend only on the end points (@thm:conservative-iff-path-independent). Chapter 1 takes the force as $-\nabla U$ and proves that the total energy is constant.

**Conservative systems in the plane.** N4 studied $x'' = -V'(x)$ with its potential energy $V$ (@def:phpl-conservative). The energy is a first integral (@thm:phpl-energy). A closed orbit has a period given by an integral (@prop:phpl-period), and a minimum of $V$ is a center (@cor:phpl-minimum). The phase portrait shows the orbits of a planar system (@sec:lsys-planar). A separatrix is an orbit that tends to a saddle (@sec:phpl-portraits). Chapters 1, 7 and 10 use the pendulum in this form.

**The cross product.** A1 defined $\mathbf{u} \times \mathbf{v}$ in $\mathbb{R}^3$ (@def:cross-product). Chapter 1 builds the angular momentum $M = m \, \mathbf{x} \times \mathbf{x}'$ with it, and Chapter 6 the angular velocity of a rigid body.

**Conics.** S24 defined the ellipse by its two foci (@def:con-ellipse), the eccentricity by a focus and a directrix (@def:fdx-conic), and the polar equation $r = ep/(1 - e \cos\theta)$ of a conic with a focus at the pole (@thm:plr-conic). Chapter 1 finds the Kepler orbit in this form. Chapter 3 uses the cycloid (@def:pmc-cycloid) and parametric curves (@def:pmc-curve).

**The Runge-Kutta method.** N4 gave the classical method of order 4 (@alg:foe-rk4, @prop:dep-rk4-order). The programs of Chapters 1, 2 and 4 use it, and Chapter 8 compares it with symplectic methods.

## Used from Chapter 2 on

**Submanifolds and level sets.** A regular value $c$ of $F$ is a value at which $dF$ is onto at each point of $F^{-1}(c)$ (@def:sie-regular-value). Then $F^{-1}(c)$ is an embedded submanifold (@def:sie-embedded-submanifold, @thm:sie-regular-level-set). A point where $dF$ is not onto is a critical point of the smooth map (@def:sie-critical-point). Chapter 2 makes the positions of a constrained system a level set, and Chapter 10 makes the level sets of the integrals tori.

**Lagrange multipliers.** N2 defined the Lagrange multipliers and the Lagrange function of a constrained problem (@def:lagrange-multiplier) and proved the multiplier rule for several constraints (@thm:lagrange-several-constraints). The Lagrange function is not the Lagrangian of Chapter 2. Chapter 2 reads the multipliers as the forces of the constraints, and Chapter 3 uses them for constrained variational problems.

**Tangent and cotangent bundles.** The tangent bundle $TM$ holds the velocities at all points of $M$ (@def:tgt-tangent-bundle). The cotangent space $T_p^*M$ is the dual of $T_pM$, and its elements are the covectors (@def:tgt-cotangent-space). They form the cotangent bundle $T^*M$ (@def:tgt-cotangent-bundle). The Lagrangian lives on $TQ$ in Chapter 2, and the Hamiltonian function on $T^*Q$ in Chapter 7.

**Metrics and Killing fields.** A Riemannian metric is a smooth inner product on each tangent space (@def:tlie-riemannian-metric). The Lie derivative measures the change of a tensor along a flow (@def:tlie-lie-derivative), and a Killing field keeps the metric (@def:tlie-killing). The kinetic energy of Chapter 2 is a metric on $Q$. Chapter 3 uses its lengths, and Chapter 5 its Killing fields.

**The Frobenius theorem.** A distribution is involutive when the bracket of two of its fields lies in it again (@def:frb-involutive). The Frobenius theorem says that this holds exactly when the distribution is integrable (@def:frb-integrable, @thm:frb-frobenius). Chapter 2 uses it to tell constraints on velocities from constraints on positions, and Chapter 10 uses it again.

## Used from Chapter 3 on

**Critical points and convex functions.** N2 defined critical points in $\mathbb{R}^n$ (@def:critical-point) and convex functions (@def:convex-function-rn), and gave the second derivative test (@thm:second-derivative-test-rn). Chapter 3 asks when a critical point of the action is a minimum. Chapter 7 uses convexity for the Legendre map, and Chapter 10 the torus of N2 (@sec:surf-parametrized).

## Used from Chapter 4 on

**Linearization.** The linearization at an equilibrium $\mathbf{p}$ is $\mathbf{y}' = D\mathbf{f}(\mathbf{p}) \mathbf{y}$ (@def:lzn-linearization). It decides the portrait near a hyperbolic equilibrium (@thm:lzn-hartman-grobman), but not at a center (@prop:lzn-center-fails). Chapter 4 linearizes at a minimum of the potential, and Chapter 6 at a steady rotation.

**Stability.** N4 defined a stable equilibrium (@def:lyap-stable) and proved the theorems of Lyapunov and Chetaev (@thm:lyap-stability, @thm:lyap-chetaev). It defined a Hamiltonian system in $\mathbb{R}^{2m}$ as $\mathbf{x}' = J \nabla H(\mathbf{x})$ and proved that $H$ is a first integral (@def:lyap-hamiltonian, @prop:lyap-hamiltonian). Chapters 4, 6 and 7 use both.

**Linear systems in the plane.** The trace and the determinant decide the type of the origin of $\mathbf{x}' = A\mathbf{x}$ (@thm:lsys-classification), with the center and the saddle as two cases (@def:lsys-center, @def:lsys-saddle). The amplitude of a forced oscillator has a resonance curve (@prop:lsys-resonance). Chapters 4 and 11 use these facts.

**Floquet theory.** A periodic linear system has a monodromy matrix (@def:lvar-monodromy) and Floquet multipliers (@thm:lvar-floquet, @def:lvar-floquet-multiplier). Hill's equation is stable when the trace has $|\Delta| < 2$ and unstable when $|\Delta| > 2$ (@thm:lvar-hill). The Mathieu equation has a stability chart (@alg:lvar-mathieu-chart). Chapter 4 uses them for parametric resonance.

**Symmetric matrices.** A real symmetric matrix has an orthonormal basis of eigenvectors (@thm:spectral-real), its principal axes (@cor:principal-axes). The Rayleigh quotient lies between the least and the largest eigenvalue (@def:rayleigh-quotient, @thm:rayleigh). Chapter 4 finds normal modes with them, and Chapter 6 the principal moments of inertia.

**Forms of linear algebra.** A2 defined the signature of a symmetric form (@def:form-signature) and proved that an alternating form has a symplectic basis, so its rank is even (@def:form-symplectic-basis, @thm:form-symplectic-basis). Chapter 4 uses the signature, and Chapter 8 the symplectic basis for the linear case of Darboux's theorem.

**Waves.** S19 named the amplitude and the sinusoid (@def:wav-amplitude, @def:wav-sinusoid). Chapter 4 writes each normal mode as a sinusoid.

## Used from Chapter 5 on

**Lie groups.** G4 defined Lie groups (@def:lgp-lie-group), Lie algebras (@def:lgp-lie-algebra), one-parameter subgroups (@def:lgp-one-parameter-subgroup) and the exponential map (@def:lgp-exponential). A smooth action of $G$ on $M$ (@def:lgp-smooth-action) turns each element of the Lie algebra into a field on $M$, its infinitesimal generator (@sec:lgp-actions). The Lie algebra of $SO(3)$ is $\mathbb{R}^3$ with the cross product (@prop:lgp-so3-cross). Rodrigues's formula gives its exponential (@prop:lgp-rodrigues), and $S^3$ covers $SO(3)$ twice (@thm:lgp-su2-so3). Chapter 5 builds momentum maps on these, and Chapter 6 rotates rigid bodies with them.

## Used from Chapter 7 on

**Volume in phase space.** The variational equation is the linearization along a solution (@def:dep-variational). Liouville's formula gives $\det D\varphi_t$ as the exponential of the integral of the divergence (@thm:dep-liouville), so a flow without divergence keeps volume (@prop:dep-volume). Chapter 7 proves Liouville's theorem from it, and Chapter 8 uses the variational equation again.

**Forms and the symplectic form.** G4 defined the interior product (@def:dfm-interior-product) and proved Cartan's formula $\mathcal{L}_X = d \, i_X + i_X \, d$ on forms (@thm:dfm-cartan). On $T^*M$ it built the tautological one-form (@def:dfm-tautological-form) and the symplectic form (@def:dfm-symplectic-form). The Hamiltonian vector field is fixed by $i_{X_H}\omega = dH$ (@def:dfm-hamiltonian-field), and its flow keeps $H$ and $\omega$ (@thm:dfm-hamiltonian-flow). Chapters 7, 8 and 10 rest on these facts.

**Integration.** A volume form is a top form with no zero (@def:stk-volume-form). Stokes's theorem says $\int_M d\omega = \int_{\partial M} \omega$ (@thm:stk-stokes). The de Rham group $H^1(T^2)$ has the basis $[d\theta], [d\varphi]$ (@def:drc-de-rham-group, @prop:drc-torus). Chapter 7 uses the Liouville volume, and Chapter 10 the actions as integrals over cycles.

**Vector fields and flows.** G4 built the flow of a vector field (@def:vff-flow) and proved that a field on a compact manifold is complete (@def:vff-complete, @thm:vff-compact-complete). The Kronecker flow on the torus is dense for an irrational slope (@prop:vff-kronecker). Two complete fields have the bracket zero exactly when their flows commute (@def:vff-lie-bracket, @thm:vff-commuting-flows). Near a point where a field is not zero, a chart makes it $\partial/\partial x^1$ (@thm:vff-flow-box). Chapters 7, 8 and 10 use these facts.

## Used from Chapter 10 on

**Periodic orbits.** N4 defined periodic orbits (@def:pbt-periodic-orbit) and the Poincaré map of a periodic orbit (@def:pbt-poincare-map). Chapters 10 and 11 use them, and Chapter 11 draws the Poincaré map of the kicked rotor.

## The running systems

Six systems run through the book.

- **The pendulum** $H = p^2/2 - \cos q$. With the amplitude $\pi/2$ its period is $4K = 7.416299$, with $K = 1.854075$, against $2\pi = 6.283185$ for small swings. Its separatrix $p = \pm 2\cos(q/2)$ bounds the area 16, so the action on it is $16/(2\pi) = 8/\pi = 2.546479$. Chapters 1, 2, 3, 4, 7, 8, 10 and 11 use it.
- **The harmonic oscillator** $H = (p^2 + q^2)/2$. All its motions have the period $2\pi$. Chapters 3, 4, 5, 7, 8, 9, 10 and 11 use it.
- **The Kepler orbit** with $GM = 1$ that starts at the distance 1 with the speed 1.2 at right angles. It has the energy $E = -0.28$, the semi-major axis $a = -1/(2E) = 1.785714$ and the eccentricity $e = 0.44$. Its period is $2\pi a^{3/2} = 14.9933$. Its distances from the center run from $a(1 - e) = 1$ to $a(1 + e) = 2.571429$. Chapters 1, 3, 5, 7, 8, 9 and 10 use it.
- **The double pendulum** with equal masses and lengths and $g/l = 1$. Its configuration space is the torus $T^2$. Near the lowest position its normal frequencies are 0.765367 and 1.847759, the roots of $\nu^2 = 2 \mp \sqrt{2}$. Chapters 2, 4 and 10 use it.
- **The free rigid body** with the principal moments $(I_1, I_2, I_3) = (1, 2, 3)$. Its configuration space is $SO(3)$. Rotations about the axes of the least and the largest moment are stable. A rotation with the angular velocity 1 about the middle axis is not: small errors grow like $e^{0.577350 \, t}$, where $0.577350 = 1/\sqrt{3}$. Chapters 2, 6 and 10 use it.
- **The spherical pendulum**, a point on a sphere under gravity. Its configuration space is the sphere $S^2$, and the energy and the angular momentum $M_z$ about the vertical are its integrals. Chapters 2, 5 and 7 use it.
