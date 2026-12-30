# Shelf C: Computation and Applications

Shelf C holds the mathematics that computes and the mathematics of the sciences: numerical analysis, optimization, data and learning, signal processing, cryptography, mechanics and physics, and the mathematics of biology, economics, finance and control. It is ordered by level. Seven undergraduate volumes give the computational core of years 2 to 4 (numerical analysis, numerical linear algebra, optimization, data analysis, signals, mechanics, cryptography). Fourteen graduate volumes give a graduate home to each MSC2020 class of the shelf. Twenty-one research volumes each treat one active field, from finite element exterior calculus and the theory of deep learning to good quantum codes and the stability of black holes. Codes C1, C3 to C10 and C12 to C16 come from the first roadmap; C17 to C44 are new. Old C2 and C11 now live on shelf D as D12 and D14.

## Summary

| Code | Title | Level | Year | Prerequisites | Pages |
| --- | --- | --- | --- | --- | --- |
| C1 | Numerical Analysis | undergraduate | 2 | N2, A2 | 400 |
| C3 | Numerical Linear Algebra | undergraduate | 3 | C1 | 400 |
| C4 | Optimization | undergraduate | 3 | N2, N3, A2 | 450 |
| C5 | Data Analysis | undergraduate | 3 | P2, C3, C4, D3 | 400 |
| C6 | Signal Processing | undergraduate | 4 | N8, C3, P1, C4 | 350 |
| C8 | Classical Mechanics | undergraduate | 4 | N4, G4 | 400 |
| C9 | Cryptography | undergraduate | 4 | T4, P1 | 518 |
| C7 | Combinatorial Optimization | graduate | | C4, D3, D12 | 450 |
| C10 | Numerical PDE | graduate | | N11, C3 | 450 |
| C12 | Mathematics of Machine Learning | graduate | | P8, C5 | 450 |
| C13 | Monte Carlo Methods | graduate | | P4, C1 | 400 |
| C14 | Quantum Mechanics | graduate | | N12, A9, C8 | 450 |
| C15 | General Relativity | graduate | | G8, N9 | 400 |
| C17 | Convex Analysis | graduate | | C4, N7 | 477 |
| C18 | Continuum Mechanics and Fields | graduate | | N11, C8 | 500 |
| C19 | Statistical Mechanics | graduate | | P3, C14 | 450 |
| C20 | Mathematics of the Earth and the Sky | graduate | | C18, N10 | 450 |
| C21 | Game Theory | graduate | | C4, P3 | 400 |
| C22 | Mathematical Finance | graduate | | P6, C4 | 450 |
| C23 | Mathematical Biology | graduate | | N9, N10, P4 | 450 |
| C24 | Control Theory | graduate | | N10, C4, P4 | 450 |
| C16 | Quantum Field Theory | research | | C19, G11, G12 | 450 |
| C25 | Finite Element Exterior Calculus | research | | C10, G4 | 400 |
| C26 | Randomized Numerical Linear Algebra | research | | C3, P8 | 350 |
| C27 | Uncertainty Quantification | research | | C10, C13 | 400 |
| C28 | Scientific Machine Learning | research | | C10, C12 | 400 |
| C29 | Theory of Deep Learning | research | | C12 | 450 |
| C30 | Topological Data Analysis | research | | G5, C5, P3 | 400 |
| C31 | First-Order Methods | research | | C17, P3 | 400 |
| C32 | Semidefinite Programming and Sums of Squares | research | | C17, C7, G7 | 400 |
| C33 | Integer Programming | research | | C7 | 400 |
| C34 | Mechanism Design | research | | C21, C7 | 400 |
| C35 | Model Uncertainty and Rough Volatility | research | | C22, N21 | 400 |
| C36 | Mathematics of Evolution | research | | C23, P6 | 400 |
| C37 | Reinforcement Learning | research | | C24, C12 | 400 |
| C38 | Quantum Computation | research | | C14, D5, D14 | 450 |
| C39 | Quantum Many-Body Systems | research | | C19, N14 | 450 |
| C40 | Black Hole Stability | research | | C15, N18 | 450 |
| C41 | Mathematics of Materials | research | | C18, N17 | 400 |
| C42 | Electromagnetic Waves and Photonics | research | | C18, N19 | 400 |
| C43 | Celestial Mechanics | research | | C20, G16 | 400 |
| C44 | Geophysical Fluid Dynamics | research | | C20, N22 | 400 |

Totals: 42 volumes, 17,745 pages; by level: undergraduate 7 volumes, 2,918 pages (year 2: 1 volume, 400 pages; year 3: 3 volumes, 1,250 pages; year 4: 3 volumes, 1,268 pages); graduate 14 volumes, 6,227 pages; research 21 volumes, 8,600 pages.

## Undergraduate

### C1 Numerical Analysis

```yaml
code: C1
title: Numerical Analysis
slug: numerical-analysis
level: undergraduate
year: 2
prereqs: [N2, A2]
pages: 400
msc: [65D, 65F, 65G, 65H, 65L, 65T]
status: released
```

**Why read it.** Most equations of science have no formula for their solution, so we compute an approximation and must know how good it is. This volume teaches the classical methods for equations, interpolation, integrals, linear systems and ODEs, and for each one it proves how fast the error goes to zero and when the method fails.

**Milestone.** Dahlquist's two theorems: a linear multistep method converges if and only if it is consistent and zero-stable, and an A-stable linear multistep method has order at most 2.

**Chapters.** 1 Floating point arithmetic and rounding error; 2 Solving one equation: bisection, Newton's method and fixed points; 3 Polynomial interpolation and the Runge phenomenon; 4 Best approximation and Chebyshev polynomials; 5 Trigonometric interpolation and the fast Fourier transform; 6 Numerical differentiation and quadrature; 7 Direct methods for linear systems; 8 Iterative methods for linear systems; 9 A first look at eigenvalue computation; 10 One-step methods for ODEs: Euler and Runge-Kutta; 11 Linear multistep methods and Dahlquist's equivalence theorem; 12 Stiffness, stability regions and the second Dahlquist barrier.

**Sources.** Süli and Mayers, *An Introduction to Numerical Analysis* (2003); Trefethen, *Approximation Theory and Approximation Practice* (2013); Hairer, Nørsett and Wanner, *Solving Ordinary Differential Equations I* (2nd edition, 1993).

**Mathlib.** `Mathlib/Analysis/ODE` (Gronwall, discrete Gronwall, Picard-Lindelöf), `Mathlib/Analysis/Calculus/Taylor.lean`, `Mathlib/LinearAlgebra/Lagrange.lean`, `Mathlib/MeasureTheory/Integral/IntervalIntegral/TrapezoidalRule.lean`, `Mathlib/Dynamics/Newton.lean`, `Mathlib/Analysis/SpecialFunctions/Trigonometric/Chebyshev`; no Runge-Kutta or multistep methods.

### C3 Numerical Linear Algebra

```yaml
code: C3
title: Numerical Linear Algebra
slug: numerical-linear-algebra
level: undergraduate
year: 3
prereqs: [C1]
pages: 400
msc: [65F, 15A]
status: released
```

**Why read it.** Almost every large computation ends in a linear system, a least squares problem or an eigenvalue problem. This volume teaches the factorizations and the iterative methods that solve them, and the theory of conditioning and backward stability that tells us which answers to trust.

**Milestone.** The error bound for conjugate gradients: after k steps the error in the energy norm is at most 2((√κ−1)/(√κ+1))^k times the first error, where κ is the condition number, proved by Chebyshev polynomials.

**Chapters.** 1 Norms and conditioning; 2 Floating point arithmetic and backward stability; 3 LU factorization, pivoting and Cholesky; 4 QR factorization and least squares; 5 The singular value decomposition; 6 Perturbation theory for eigenvalues; 7 The QR algorithm; 8 Classical iterative methods for sparse systems; 9 Arnoldi and Lanczos; 10 GMRES; 11 Conjugate gradients and the Chebyshev bound; 12 Preconditioning.

**Sources.** Trefethen and Bau, *Numerical Linear Algebra* (1997); Golub and Van Loan, *Matrix Computations* (4th edition, 2013); Higham, *Accuracy and Stability of Numerical Algorithms* (2nd edition, 2002).

**Mathlib.** `Mathlib/Analysis/Matrix` (LDL, positive definite and Hermitian matrices, matrix norms), `Mathlib/LinearAlgebra/Matrix/Gershgorin.lean`, `Mathlib/LinearAlgebra/Matrix/SchurComplement.lean`, `Mathlib/Analysis/InnerProductSpace/GramSchmidtOrtho.lean`, `Mathlib/Analysis/InnerProductSpace/Rayleigh.lean`, `Mathlib/Analysis/InnerProductSpace/SingularValues.lean`; no algorithms in floating point.

### C4 Optimization

```yaml
code: C4
title: Optimization
slug: optimization
level: undergraduate
year: 3
prereqs: [N2, N3, A2]
pages: 450
msc: [90C, 49K, 65K]
status: released
```

**Why read it.** To fit a model, plan a schedule or train a network, we minimize a function under constraints. This volume teaches convex sets and functions, the conditions that an optimum must satisfy, duality, and the main algorithms with their rates of convergence.

**Milestone.** Strong duality and the Karush-Kuhn-Tucker theorem for convex programs under Slater's condition.

**Chapters.** 1 Convex sets and separation; 2 Convex functions; 3 Optimality conditions and the KKT theorem; 4 Lagrange duality; 5 Linear programming and the simplex method; 6 Gradient descent and its rates; 7 Nesterov acceleration; 8 Newton and quasi-Newton methods; 9 Interior point methods; 10 Proximal methods; 11 Stochastic gradient methods; 12 Nonconvex optimization: what can be guaranteed.

**Sources.** Boyd and Vandenberghe, *Convex Optimization* (2004); Nocedal and Wright, *Numerical Optimization* (2nd edition, 2006); Nesterov, *Lectures on Convex Optimization* (2018).

**Mathlib.** `Mathlib/Analysis/Convex`, `Mathlib/Analysis/Calculus/LagrangeMultipliers.lean`, `Mathlib/Analysis/Calculus/Gradient`; little support for algorithms and their rates.

### C5 Data Analysis

```yaml
code: C5
title: Data Analysis
slug: data-analysis
level: undergraduate
year: 3
prereqs: [P2, C3, C4, D3]
pages: 400
msc: [62H, 62J, 68T]
status: released
```

**Why read it.** A table of data is a matrix, and most methods of data analysis are linear algebra, optimization and probability applied to that matrix. This volume teaches regression, dimension reduction, clustering and kernel methods, and proves why each one works.

**Milestone.** The Eckart-Young-Mirsky theorem: the truncated singular value decomposition gives the best low-rank approximation, which is the foundation of principal component analysis.

**Chapters.** 1 Data as matrices; 2 Least squares regression; 3 Principal component analysis and the Eckart-Young theorem; 4 Ridge regression and the lasso; 5 Logistic regression and classification; 6 Cross-validation and model selection; 7 k-means and clustering; 8 Graph Laplacians and spectral clustering; 9 Random projections and the Johnson-Lindenstrauss lemma; 10 Kernel methods; 11 Matrix completion.

**Sources.** Hastie, Tibshirani and Friedman, *The Elements of Statistical Learning* (2nd edition, 2009); Blum, Hopcroft and Kannan, *Foundations of Data Science* (2020); Strang, *Linear Algebra and Learning from Data* (2019).

**Mathlib.** `Mathlib/Analysis/InnerProductSpace/Projection`, `Mathlib/Analysis/InnerProductSpace/SingularValues.lean`, `Mathlib/Analysis/InnerProductSpace/Reproducing`, `Mathlib/Combinatorics/SimpleGraph/LapMatrix.lean`; little support for the statistics.

### C6 Signal Processing

```yaml
code: C6
title: Signal Processing
slug: signal-processing
level: undergraduate
year: 4
prereqs: [N8, C3, P1, C4]
pages: 350
msc: [94A, 42C, 65T]
status: released
```

**Why read it.** Sound, images and radio are functions sampled at discrete points. This volume teaches how to sample, filter and compress them, from the sampling theorem and the fast Fourier transform to wavelets and compressed sensing.

**Milestone.** Exact recovery of sparse vectors by ℓ1 minimization when the measurement matrix has the restricted isometry property (Candès, Romberg and Tao; Donoho; 2006).

**Chapters.** 1 Linear time-invariant systems; 2 The sampling theorem; 3 The discrete Fourier transform and the FFT; 4 Filters; 5 The z-transform; 6 Time-frequency analysis and the uncertainty principle; 7 Wavelets and multiresolution analysis; 8 Image processing; 9 Sparse representations; 10 Compressed sensing.

**Sources.** Mallat, *A Wavelet Tour of Signal Processing* (3rd edition, 2009); Foucart and Rauhut, *A Mathematical Introduction to Compressive Sensing* (2013); Oppenheim and Schafer, *Discrete-Time Signal Processing* (3rd edition, 2010).

**Mathlib.** `Mathlib/Analysis/Fourier` (`ZMod.lean` for the discrete Fourier transform, `FourierTransform.lean`, `PoissonSummation.lean`, `AddCircle.lean`); no sampling theorem or wavelets.

### C8 Classical Mechanics

```yaml
code: C8
title: Classical Mechanics
slug: classical-mechanics
level: undergraduate
year: 4
prereqs: [N4, G4]
pages: 400
msc: [70H, 70E, 70F, 37J]
status: released
```

**Why read it.** Classical mechanics is the source of the calculus of variations, symplectic geometry and much of dynamical systems. This volume states Newton's laws, rewrites them in the forms of Lagrange and Hamilton on manifolds, and uses the geometry to solve the integrable systems.

**Milestone.** The Liouville-Arnold theorem: a Hamiltonian system with n independent integrals in involution has compact regular level sets that are tori, and the motion on them is quasi-periodic.

**Chapters.** 1 Newton's laws and the two-body problem; 2 Lagrangian mechanics on configuration manifolds; 3 Variational principles; 4 Small oscillations; 5 Symmetry and Noether's theorem; 6 Rigid bodies; 7 Hamiltonian mechanics; 8 Canonical transformations and Poisson brackets; 9 The Hamilton-Jacobi equation; 10 Integrable systems and the Liouville-Arnold theorem; 11 Perturbation theory and KAM in outline.

**Sources.** Arnold, *Mathematical Methods of Classical Mechanics* (2nd edition, 1989); Marsden and Ratiu, *Introduction to Mechanics and Symmetry* (2nd edition, 1999); José and Saletan, *Classical Dynamics: A Contemporary Approach* (1998).

**Mathlib.** `Mathlib/Geometry/Manifold`, `Mathlib/LinearAlgebra/SymplecticGroup.lean`, `Mathlib/Analysis/ODE`; no Lagrangian or Hamiltonian mechanics.

### C9 Cryptography

```yaml
code: C9
title: Cryptography
slug: cryptography
level: undergraduate
year: 4
prereqs: [T4, P1]
pages: 518
msc: [94A, 11T, 68P]
status: released
```

**Why read it.** Cryptography turns hard problems of number theory and lattices into secure communication, and it states security as a theorem: breaking the scheme is as hard as solving a known hard problem. This volume teaches the definitions, the reductions and the standard schemes, up to the post-quantum standards of 2024.

**Milestone.** Regev's encryption scheme from learning with errors, and its security from the worst-case hardness of lattice problems.

**Chapters.** 1 Security definitions and reductions; 2 One-way functions and pseudorandomness; 3 Symmetric encryption; 4 Hash functions and message authentication; 5 RSA; 6 Diffie-Hellman and discrete logarithms; 7 Elliptic curve cryptography; 8 Digital signatures; 9 Zero-knowledge proofs; 10 Lattices and learning with errors; 11 The post-quantum standards FIPS 203, 204 and 205 (NIST, 2024).

**Sources.** Katz and Lindell, *Introduction to Modern Cryptography* (3rd edition, 2020); Boneh and Shoup, *A Graduate Course in Applied Cryptography* (2023); Peikert, *A Decade of Lattice Cryptography* (2016).

**Mathlib.** `Mathlib/FieldTheory/Finite`, `Mathlib/Data/ZMod`, `Mathlib/AlgebraicGeometry/EllipticCurve`; little support for security definitions.

## Graduate

### C7 Combinatorial Optimization

```yaml
code: C7
title: Combinatorial Optimization
slug: combinatorial-optimization
level: graduate
prereqs: [C4, D3, D12]
pages: 450
msc: [90C, 05C, 52B]
status: released
```

**Why read it.** Paths, flows, matchings, tours and schedules are discrete problems, but the best methods for them come from polyhedra and linear programming. This volume teaches the polyhedral method, the exact algorithms it gives, and the approximation algorithms for the problems that are NP-hard.

**Milestone.** The Christofides-Serdyukov algorithm gives a tour at most 3/2 times the optimum for the metric travelling salesman problem, with the analysis through the subtour polytope.

**Chapters.** 1 Graph problems and what a good algorithm is; 2 Polyhedra and LP duality; 3 Shortest paths and spanning trees; 4 Flows and cuts; 5 Matchings and Edmonds' algorithm; 6 The matching polytope; 7 Total unimodularity and integer programs; 8 Matroid optimization and matroid intersection; 9 Submodular functions; 10 LP rounding and the primal-dual method; 11 Semidefinite programming and the Goemans-Williamson algorithm; 12 The travelling salesman problem.

**Recent research.** Karlin, Klein and Oveis Gharan (2021) gave the first algorithm for metric TSP with a ratio below 3/2. Fiorini, Massar, Pokutta, Tiwary and de Wolf (2012) proved that the TSP polytope has no small extended formulation, and Rothvoss (2014) proved the same for the matching polytope. Chen, Kyng, Liu, Peng, Probst Gutenberg and Sachdeva (2022) computed maximum flows in almost linear time. Svensson, Tarnawski and Végh (2018) gave the first constant-factor algorithm for asymmetric TSP. Fenner, Gurjar and Thierauf (2016) put bipartite perfect matching in quasi-NC. The 4/3 conjecture for the subtour relaxation is open.

**Sources.** Schrijver, *Combinatorial Optimization: Polyhedra and Efficiency* (2003); Korte and Vygen, *Combinatorial Optimization: Theory and Algorithms* (6th edition, 2018); Williamson and Shmoys, *The Design of Approximation Algorithms* (2011).

**Mathlib.** `Mathlib/Combinatorics/SimpleGraph/Matching.lean`, `Mathlib/Combinatorics/Hall`, `Mathlib/Combinatorics/Matroid`, `Mathlib/LinearAlgebra/Matrix/Determinant/TotallyUnimodular.lean`, `Mathlib/Analysis/Convex/Birkhoff.lean`; no flow or matching algorithms.

### C10 Numerical PDE

```yaml
code: C10
title: Numerical PDE
slug: numerical-pde
level: graduate
prereqs: [N11, C3]
pages: 450
msc: [65M, 65N]
status: planned
```

**Why read it.** Engineers and scientists solve PDEs on computers every day with finite differences, finite elements and spectral methods. This volume proves when these methods converge, at what rate, and how to estimate the error from the computed solution.

**Milestone.** Quasi-optimality of Galerkin methods under the inf-sup condition, with the convergence rate h^k for finite elements of degree k.

**Chapters.** 1 Finite differences for the Poisson equation; 2 Consistency, stability and the Lax equivalence theorem; 3 Weak formulations and the Galerkin method; 4 Finite element spaces and interpolation; 5 Céa's lemma and a priori estimates; 6 Solving the discrete system: conjugate gradients and multigrid; 7 Time stepping for parabolic problems; 8 Conservation laws and finite volumes; 9 Spectral methods; 10 Discontinuous Galerkin methods; 11 A posteriori estimates and adaptivity; 12 Saddle point problems: the Babuška-Brezzi theory and mixed methods.

**Recent research.** Arnold, Falk and Winther (2006, 2010) built finite element exterior calculus. Beirão da Veiga, Brezzi, Cangiani, Manzini, Marini and Russo (2013) introduced the virtual element method, and Di Pietro, Ern and Lemaire (2014) the hybrid high-order method. Carstensen, Feischl, Page and Praetorius (2014) gave axioms for optimal adaptive methods. Hughes, Cottrell and Bazilevs (2005) started isogeometric analysis, and Cockburn, Gopalakrishnan and Lazarov (2009) the hybridizable discontinuous Galerkin method.

**Sources.** Brenner and Scott, *The Mathematical Theory of Finite Element Methods* (3rd edition, 2008); Ern and Guermond, *Finite Elements I to III* (2021); LeVeque, *Finite Volume Methods for Hyperbolic Problems* (2002); Boffi, Brezzi and Fortin, *Mixed Finite Element Methods and Applications* (2013).

**Mathlib.** `Mathlib/Analysis/InnerProductSpace/LaxMilgram.lean`, `Mathlib/Analysis/Distribution/Sobolev.lean`, `Mathlib/Analysis/FunctionalSpaces/SobolevInequality.lean`; no discretizations.

### C12 Mathematics of Machine Learning

```yaml
code: C12
title: Mathematics of Machine Learning
slug: mathematics-of-machine-learning
level: graduate
prereqs: [P8, C5]
pages: 450
msc: [68T, 68Q, 62G]
status: planned
```

**Why read it.** A learning algorithm sees a finite sample and must predict well on new data. This volume gives the theory that says when this is possible and with how many samples, and it treats the optimization and approximation questions behind modern learning.

**Milestone.** The fundamental theorem of PAC learning: a class is learnable if and only if its VC dimension is finite, with sample complexity of order (d + log(1/δ))/ε^2 in the agnostic case, and its extension by Rademacher complexity.

**Chapters.** 1 The learning problem; 2 PAC learning and finite classes; 3 Uniform convergence and VC dimension; 4 Rademacher complexity; 5 Margins and support vector machines; 6 Kernel methods and reproducing kernel Hilbert spaces; 7 Stability and regularization; 8 Online learning and Littlestone dimension; 9 Boosting; 10 Approximation by neural networks; 11 Optimization for learning; 12 Generative models.

**Recent research.** Jacot, Gabriel and Hongler (2018) found the neural tangent kernel. Zhang, Bengio, Hardt, Recht and Vinyals (2017) showed that networks fit random labels. Belkin, Hsu, Ma and Mandal (2019) described double descent, and Bartlett, Long, Lugosi and Tsigler (2020) proved benign overfitting in linear regression. Mei, Montanari and Nguyen (2018) and Chizat and Bach (2018) gave the mean-field limit of two-layer networks. Alon, Bun, Livni, Malliaris and Moran (2022) proved that private learnability is equivalent to finite Littlestone dimension. Ben-David, Hrubeš, Moran, Shpilka and Yehudayoff (2019) found a learning problem whose learnability is independent of ZFC. Brukhim, Carmon, Dinur, Moran and Yehudayoff (2022) characterized multiclass learnability by the DS dimension. Chen, Chewi, Li, Li, Salim and Zhang (2023) proved that diffusion models sample well when the score is learned well.

**Sources.** Shalev-Shwartz and Ben-David, *Understanding Machine Learning* (2014); Mohri, Rostamizadeh and Talwalkar, *Foundations of Machine Learning* (2nd edition, 2018); Bach, *Learning Theory from First Principles* (2024).

**Mathlib.** `Mathlib/Combinatorics/SetFamily/Shatter.lean` (VC dimension and the Sauer-Shelah lemma), `Mathlib/Probability/Moments/SubGaussian.lean`; little support for learning theory.

### C13 Monte Carlo Methods

```yaml
code: C13
title: Monte Carlo Methods
slug: monte-carlo-methods
level: graduate
prereqs: [P4, C1]
pages: 400
msc: [65C, 60J]
status: writing
```

**Why read it.** Integrals in high dimension and samples from complex distributions are computed with randomness. This volume teaches Monte Carlo and Markov chain Monte Carlo methods and the probability that proves how fast they converge.

**Milestone.** Geometric ergodicity of the Metropolis-Hastings chain under a drift and a minorization condition, and the central limit theorem for Markov chain averages.

**Chapters.** 1 Monte Carlo integration and the central limit theorem; 2 Generating random variables; 3 Variance reduction; 4 Importance sampling; 5 Quasi-Monte Carlo and discrepancy; 6 Markov chains on general state spaces; 7 Metropolis-Hastings and Gibbs sampling; 8 Convergence: drift, minorization and coupling; 9 Langevin and Hamiltonian Monte Carlo; 10 Sequential Monte Carlo; 11 Multilevel Monte Carlo.

**Recent research.** Dalalyan (2017), Durmus and Moulines (2017) and Vempala and Wibisono (2019) gave non-asymptotic bounds for Langevin sampling. Hoffman and Gelman (2014) introduced the no-U-turn sampler. Bierkens, Fearnhead and Roberts (2019) introduced the zig-zag sampler, and Bouchard-Côté, Vollmer and Doucet (2018) the bouncy particle sampler. Kuo, Schwab and Sloan (2012) proved dimension-free rates for quasi-Monte Carlo on PDEs with random coefficients. The proximal sampler of Lee, Shen and Tian (2021) gave sharp rates for log-concave sampling.

**Sources.** Robert and Casella, *Monte Carlo Statistical Methods* (2nd edition, 2004); Owen, *Monte Carlo Theory, Methods and Examples* (2013); Levin and Peres, *Markov Chains and Mixing Times* (2nd edition, 2017); Chewi, *Log-Concave Sampling* (draft).

**Mathlib.** `Mathlib/Probability/StrongLaw.lean`, `Mathlib/Probability/CentralLimitTheorem.lean`, `Mathlib/Probability/Kernel` (`Invariance.lean`, `Irreducible.lean`), `Mathlib/Probability/Martingale`; no MCMC convergence theory.

### C14 Quantum Mechanics

```yaml
code: C14
title: Quantum Mechanics
slug: quantum-mechanics
level: graduate
prereqs: [N12, A9, C8]
pages: 450
msc: [81Q, 81S, 81U, 81R]
status: planned
```

**Why read it.** Quantum mechanics is the theory of atoms, and its mathematics is the spectral theory of self-adjoint operators and the representations of Lie algebras. This volume states the axioms, solves the standard systems exactly and proves the theorems that make atoms stable.

**Milestone.** Kato's theorem that atomic Hamiltonians are self-adjoint, and the HVZ theorem on their essential spectrum.

**Chapters.** 1 States, observables and measurement; 2 Self-adjoint operators and Stone's theorem; 3 The Schrödinger equation and free motion; 4 The harmonic oscillator; 5 Angular momentum and su(2); 6 The hydrogen atom; 7 Spin and identical particles; 8 Perturbation theory; 9 Scattering theory; 10 Fock space and the Pauli principle; 11 Atoms: Kato's theorem and the HVZ theorem; 12 The semiclassical limit.

**Recent research.** Frank, Hundertmark, Jex and Nam (2021) improved the constant in the Lieb-Thirring inequality. Bourgain and Dyatlov (2018) proved a fractal uncertainty principle, and Dyatlov and Jin (2018) used it to prove that semiclassical measures on hyperbolic surfaces have full support. Holowinsky and Soundararajan (2010) proved quantum unique ergodicity for holomorphic Hecke eigenforms. Cubitt, Perez-Garcia and Wolf (2015) proved that the spectral gap problem is undecidable. As of December 2026 no refereed proof is known of the ionization conjecture, or of extended states for the Anderson model in three dimensions. Preprints of OpenAI of September 2026 claim both.

**Sources.** Hall, *Quantum Theory for Mathematicians* (2013); Teschl, *Mathematical Methods in Quantum Mechanics* (2nd edition, 2014); Takhtajan, *Quantum Mechanics for Mathematicians* (2008).

**Mathlib.** `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, `Mathlib/Analysis/InnerProductSpace/LinearPMap.lean`, `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, `Mathlib/Analysis/Fourier/FourierTransform.lean`, `Mathlib/Analysis/Distribution/SchwartzSpace`; little support for unbounded operators in physics.

### C15 General Relativity

```yaml
code: C15
title: General Relativity
slug: general-relativity
level: graduate
prereqs: [G8, N9]
pages: 400
msc: [83C, 83A, 83F, 53C]
status: planned
```

**Why read it.** General relativity describes gravity as the curvature of a Lorentzian manifold. This volume teaches the geometry, the exact solutions and the causal theory, and it treats the Einstein equations as a well-posed hyperbolic system.

**Milestone.** Local well-posedness of the Einstein equations (Choquet-Bruhat 1952) and the existence of a maximal globally hyperbolic development (Choquet-Bruhat and Geroch 1969).

**Chapters.** 1 Special relativity; 2 Lorentzian geometry; 3 The Einstein equations; 4 The Schwarzschild solution; 5 The Kerr solution; 6 Cosmology and the FLRW models; 7 Causal structure; 8 The singularity theorems of Penrose and Hawking; 9 The constraint equations; 10 The Cauchy problem; 11 Gravitational waves; 12 The stability of Minkowski space in outline.

**Recent research.** Klainerman and Szeftel, with Giorgi (2022), proved the nonlinear stability of Kerr for small angular momentum. Hintz and Vasy (2018) proved the stability of Kerr-de Sitter for small angular momentum. Dafermos, Holzegel and Rodnianski (2019) proved the linear stability of Schwarzschild. Dafermos and Luk (2017) proved the C^0 stability of the Kerr Cauchy horizon. Christodoulou (2009) proved that trapped surfaces form from regular data. LIGO observed gravitational waves in 2015, and Penrose received the Nobel Prize in 2020 for the singularity theorem.

**Sources.** Wald, *General Relativity* (1984); Hawking and Ellis, *The Large Scale Structure of Space-Time* (1973); Choquet-Bruhat, *General Relativity and the Einstein Equations* (2009); Ringström, *The Cauchy Problem in General Relativity* (2009).

**Mathlib.** `Mathlib/Geometry/Manifold/Riemannian`; little support (no Lorentzian geometry).

### C17 Convex Analysis

```yaml
code: C17
title: Convex Analysis
slug: convex-analysis
level: graduate
prereqs: [C4, N7]
pages: 477
msc: [90C, 49J, 52A, 65K]
status: released
```

**Why read it.** Convex analysis is the theory behind duality, nonsmooth optimization and interior point methods. This volume develops conjugate functions, subdifferentials and monotone operators, then conic programming and the theory of self-concordant barriers that gives polynomial-time algorithms.

**Milestone.** Path-following interior point methods with a ν-self-concordant barrier reach accuracy ε in O(√ν log(ν/ε)) Newton steps (Nesterov and Nemirovski).

**Chapters.** 1 Convex sets and separation in infinite dimension; 2 Convex functions and conjugates; 3 Subdifferentials; 4 Fenchel-Rockafellar duality; 5 Monotone operators and proximal maps; 6 Nonsmooth and variational analysis; 7 Polyhedra and the complexity of linear programming; 8 Conic programs; 9 Conic duality and facial reduction; 10 Hyperbolic polynomials and hyperbolic programming; 11 Self-concordant barriers; 12 Path-following interior point methods.

**Recent research.** Santos (2012) disproved the Hirsch conjecture. Cohen, Lee and Song (2019) solved linear programs in the time of matrix multiplication. Scheiderer (2018) proved that not every convex semialgebraic set is a spectrahedral shadow. Bubeck and Eldan (2019) proved that the entropic barrier is self-concordant with near-optimal parameter. Allamigeon, Benchimol, Gaubert and Joswig (2018) proved that log-barrier interior point methods are not strongly polynomial. As of December 2026 no refereed proof settles Smale's ninth problem, a strongly polynomial algorithm for linear programming, or the generalized Lax conjecture. Preprints of OpenAI claim such an algorithm (November 2026) and a counterexample to the Lax conjecture (September 2026).

**Sources.** Rockafellar, *Convex Analysis* (1970); Bauschke and Combettes, *Convex Analysis and Monotone Operator Theory in Hilbert Spaces* (2nd edition, 2017); Nesterov and Nemirovski, *Interior-Point Polynomial Algorithms in Convex Programming* (1994); Ben-Tal and Nemirovski, *Lectures on Modern Convex Optimization* (2001).

**Mathlib.** `Mathlib/Analysis/Convex` (cones and dual cones, strong convexity, extreme points, Krein-Milman), `Mathlib/Analysis/LocallyConvex`, `Mathlib/Topology/Sion.lean`, `Mathlib/Order/SaddlePoint.lean`; no subdifferentials or barriers.

### C18 Continuum Mechanics and Fields

```yaml
code: C18
title: Continuum Mechanics and Fields
slug: continuum-mechanics-and-fields
level: graduate
prereqs: [N11, C8]
pages: 500
msc: [74B, 76B, 76D, 78A, 80A]
status: planned
```

**Why read it.** Solids, fluids, heat and light obey field equations that come from balance laws and constitutive laws. This volume derives elasticity, fluid dynamics, thermodynamics and Maxwell's equations from a common frame and proves the first theorems on each, so that it is the graduate base for classes 74, 76, 78 and 80.

**Milestone.** Leray's theorem: the Navier-Stokes equations in three dimensions have global weak solutions that satisfy the energy inequality.

**Chapters.** 1 Kinematics of deformation; 2 Balance laws and Cauchy's stress theorem; 3 Constitutive laws and frame indifference; 4 Linear elasticity and Korn's inequality; 5 Nonlinear hyperelasticity; 6 The Euler equations, vorticity and Kelvin's theorem; 7 The Navier-Stokes equations and Leray's theorem; 8 Waves, shocks and elastic waves; 9 Thermodynamics and the Clausius-Duhem inequality; 10 Heat conduction and the Stefan problem; 11 Maxwell's equations; 12 Optics: geometric optics, diffraction and the eikonal equation.

**Recent research.** Isett (2018) and Buckmaster, De Lellis, Székelyhidi and Vicol (2019) proved Onsager's conjecture on energy dissipation in the Euler equations. Elgindi (2021) proved finite-time blowup for C^{1,α} solutions of the three-dimensional Euler equations. Ball's list of open problems in elasticity (2002) still guides the field. Deng, Hani and Ma (preprints, 2025) derived the Boltzmann equation for long times and from it the equations of fluids, a step toward Hilbert's sixth problem.

**Sources.** Gurtin, Fried and Anand, *The Mechanics and Thermodynamics of Continua* (2010); Ciarlet, *Mathematical Elasticity I* (1988); Chorin and Marsden, *A Mathematical Introduction to Fluid Mechanics* (3rd edition, 1993); Jackson, *Classical Electrodynamics* (3rd edition, 1999).

**Mathlib.** `Mathlib/Analysis/Calculus/DifferentialForm`, `Mathlib/Analysis/InnerProductSpace/Laplacian.lean`, `Mathlib/Analysis/Distribution/Sobolev.lean`; little support for continuum mechanics.

### C19 Statistical Mechanics

```yaml
code: C19
title: Statistical Mechanics
slug: statistical-mechanics
level: graduate
prereqs: [P3, C14]
pages: 450
msc: [82B, 82C, 60K]
status: planned
```

**Why read it.** Statistical mechanics explains how phase transitions arise from many simple interactions. This volume builds Gibbs measures on lattices, proves that the Ising model has a phase transition, and states the quantum side through KMS states and the free Bose gas.

**Milestone.** The Peierls argument for the phase transition of the Ising model in two dimensions, and the exact critical point of the random-cluster model on ℤ^2 by self-duality (Beffara and Duminil-Copin 2012).

**Chapters.** 1 Ensembles and entropy; 2 The thermodynamic limit; 3 Gibbs measures and the DLR equations; 4 The Ising model and the Peierls argument; 5 Correlation inequalities: GKS, FKG and Lee-Yang; 6 Mean field theory and the Curie-Weiss model; 7 The random-cluster representation; 8 Uniqueness: Dobrushin's condition; 9 Continuous symmetry and the Mermin-Wagner theorem; 10 The renormalization group in outline; 11 Quantum statistical mechanics: KMS states and Bose-Einstein condensation of the free gas; 12 Glauber dynamics and mixing.

**Recent research.** Duminil-Copin received the Fields Medal in 2022 for work on phase transitions. Duminil-Copin, Sidoravicius and Tassion (2017) proved that the random-cluster phase transition on ℤ^2 is continuous for q in [1, 4]. Aizenman and Duminil-Copin (2021) proved that the Ising and φ^4 scaling limits are Gaussian in four dimensions. Smirnov (2010) and Chelkak and Smirnov (2012) proved conformal invariance of the critical Ising model. Duminil-Copin, Raoufi and Tassion (2019) proved sharpness of the phase transition by randomized algorithms.

**Sources.** Friedli and Velenik, *Statistical Mechanics of Lattice Systems* (2017); Ruelle, *Statistical Mechanics: Rigorous Results* (1969); Duminil-Copin, *Lectures on the Ising and Potts Models on the Hypercubic Lattice* (2019).

**Mathlib.** `Mathlib/Probability/Kernel`; little support (no Gibbs measures or Ising model).

### C20 Mathematics of the Earth and the Sky

```yaml
code: C20
title: Mathematics of the Earth and the Sky
slug: mathematics-of-the-earth-and-the-sky
level: graduate
prereqs: [C18, N10]
pages: 450
msc: [70F, 85A, 86A, 76U]
status: planned
```

**Why read it.** The motion of planets, the structure of stars and galaxies, the shape of the Earth, the ocean, the climate and the inside of the planet are all problems of mechanics and PDE. This volume gives classes 70F, 85 and 86 a shared graduate home, with two to four chapters on each.

**Milestone.** The Herglotz-Wiechert theorem: travel times of seismic waves determine the wave speed inside a spherically symmetric Earth, under a monotonicity condition.

**Chapters.** 1 Kepler's laws from Newton's; 2 The n-body problem and its integrals; 3 The three-body problem, Lagrange points and Hill regions; 4 Secular theory of planetary orbits; 5 Stars: the Lane-Emden equation; 6 Galaxies: the Vlasov-Poisson system; 7 The shape of the Earth and the geoid; 8 Rotating fluids, geostrophic balance and Rossby waves; 9 Shallow water and the primitive equations; 10 Climate: energy balance and stochastic models; 11 The geodynamo; 12 Seismic waves and the Herglotz-Wiechert inversion.

**Recent research.** Albouy and Kaloshin (2012) proved that the five-body problem in the plane has finitely many central configurations for generic masses, after Hampton and Moeckel (2006) did four bodies. Lemou, Méhats and Raphaël (2012) proved orbital stability of galactic models. Cao and Titi (2007) proved global regularity for the primitive equations. Delplace, Marston and Venaille (2017) explained equatorial waves by topology. Hasselmann received the Nobel Prize in 2021 for stochastic climate models.

**Sources.** Meyer, Hall and Offin, *Introduction to Hamiltonian Dynamical Systems and the N-Body Problem* (2nd edition, 2009); Binney and Tremaine, *Galactic Dynamics* (2nd edition, 2008); Vallis, *Atmospheric and Oceanic Fluid Dynamics* (2nd edition, 2017); Aki and Richards, *Quantitative Seismology* (2nd edition, 2002).

**Mathlib.** `Mathlib/Analysis/ODE`; little support.

### C21 Game Theory

```yaml
code: C21
title: Game Theory
slug: game-theory
level: graduate
prereqs: [C4, P3]
pages: 400
msc: [91A, 91B]
status: writing
```

**Why read it.** Game theory is the mathematics of decisions that depend on the decisions of others, and it underlies modern economics. This volume proves the existence theorems for equilibria, studies their computation, and treats cooperative games, social choice and general equilibrium.

**Milestone.** The Arrow-Debreu theorem: an exchange economy with continuous, convex and monotone preferences has a competitive equilibrium, proved by Kakutani's fixed point theorem.

**Chapters.** 1 Games in strategic form; 2 Zero-sum games and the minimax theorem; 3 Nash equilibrium by fixed points: Brouwer, Kakutani and Sperner; 4 Computing equilibria: Lemke-Howson and PPAD; 5 Extensive games and backward induction; 6 Bayesian games; 7 Repeated games and the folk theorem; 8 Correlated equilibrium and no-regret learning; 9 Cooperative games, the Shapley value and bargaining; 10 Social choice and Arrow's theorem; 11 Evolutionary games and the replicator equation; 12 General equilibrium and the Arrow-Debreu theorem.

**Recent research.** Daskalakis, Goldberg and Papadimitriou (2009) and Chen, Deng and Teng (2009) proved that computing a Nash equilibrium is PPAD-complete, and Rubinstein (2016) extended hardness to approximate equilibria. Aziz and Mackenzie (2016) gave a bounded protocol for envy-free cake cutting. Chaudhury, Garg and Mehlhorn (2020) proved that EFX allocations exist for three agents. Roth and Shapley (2012) and Milgrom and Wilson (2020) received the Nobel Prize for matching and auction theory.

**Sources.** Maschler, Solan and Zamir, *Game Theory* (2013); Osborne and Rubinstein, *A Course in Game Theory* (1994); Mas-Colell, Whinston and Green, *Microeconomic Theory* (1995).

**Mathlib.** `Mathlib/Topology/Sion.lean`, `Mathlib/Order/SaddlePoint.lean`, `Mathlib/Analysis/Convex/StdSimplex.lean`; no Brouwer or Kakutani fixed point theorem.

### C22 Mathematical Finance

```yaml
code: C22
title: Mathematical Finance
slug: mathematical-finance
level: graduate
prereqs: [P6, C4]
pages: 450
msc: [91G, 60H]
status: planned
```

**Why read it.** The price of a financial contract is fixed by the absence of arbitrage, and this principle turns into martingale theory and stochastic calculus. This volume proves the fundamental theorems of asset pricing and derives the main models for options, interest rates and portfolios.

**Milestone.** The Delbaen-Schachermayer theorem: a semimartingale market satisfies no free lunch with vanishing risk if and only if it has an equivalent sigma-martingale measure.

**Chapters.** 1 One-period markets and arbitrage; 2 Discrete time and the Dalang-Morton-Willinger theorem; 3 The binomial model; 4 Itô calculus for finance; 5 The Black-Scholes model; 6 Change of measure and pricing; 7 American options and optimal stopping; 8 Interest rate models and the HJM framework; 9 Stochastic volatility; 10 Portfolio optimization by duality; 11 Risk measures; 12 The Delbaen-Schachermayer theorem.

**Recent research.** Gatheral, Jaisson and Rosenbaum (2018) gave evidence that volatility is rough. Beiglböck, Henry-Labordère and Penkner (2013) and Galichon, Henry-Labordère and Touzi (2014) founded martingale optimal transport for model-independent pricing. Bouchard and Nutz (2015) proved the fundamental theorem under model uncertainty in discrete time. Buehler, Gonon, Teichmann and Wood (2019) introduced deep hedging.

**Sources.** Föllmer and Schied, *Stochastic Finance* (4th edition, 2016); Shreve, *Stochastic Calculus for Finance II* (2004); Delbaen and Schachermayer, *The Mathematics of Arbitrage* (2006).

**Mathlib.** `Mathlib/Probability/Martingale`, `Mathlib/Probability/BrownianMotion`, `Mathlib/Probability/Process`; no stochastic integral.

### C23 Mathematical Biology

```yaml
code: C23
title: Mathematical Biology
slug: mathematical-biology
level: graduate
prereqs: [N9, N10, P4]
pages: 450
msc: [92D, 92C, 92B, 35K]
status: writing
```

**Why read it.** Populations grow, epidemics spread, nerves fire and patterns form, and each of these processes has a model with mathematics of its own. This volume treats ODE, stochastic and PDE models of populations, epidemics, genetics, neurons and morphogenesis, and proves the main theorems about them.

**Milestone.** The minimal speed 2√(rD) of travelling fronts for the Fisher-KPP equation (Kolmogorov, Petrovsky and Piskunov 1937), and the spreading speed of Aronson and Weinberger.

**Chapters.** 1 Growth of a single population; 2 Lotka-Volterra and competition; 3 Structured populations: Leslie matrices, Perron-Frobenius and the renewal equation; 4 The SIR model, R_0 and the final size; 5 Stochastic epidemics and branching processes; 6 Epidemics on networks; 7 Population genetics: selection, drift and mutation; 8 Neurons: Hodgkin-Huxley and FitzHugh-Nagumo; 9 Diffusion of populations; 10 Turing patterns; 11 Chemotaxis and the Keller-Segel system; 12 Travelling waves and spreading speed.

**Recent research.** Britton, Ball and Trapman (2020) showed that population heterogeneity lowers the herd immunity level. Janson, Luczak and Windridge (2014) proved a law of large numbers for SIR epidemics on random graphs. Blanchet, Dolbeault and Perthame (2006) proved the 8π threshold for the Keller-Segel system in two dimensions. Hamel, Nolen, Roquejoffre and Ryzhik (2013) gave a short PDE proof of Bramson's logarithmic delay for Fisher-KPP fronts. Raspopovic, Marcon, Russo and Sharpe (2014) gave evidence that digit patterning follows a Turing mechanism.

**Sources.** Murray, *Mathematical Biology I and II* (3rd edition, 2002 and 2003); Keener and Sneyd, *Mathematical Physiology* (2nd edition, 2009); Diekmann, Heesterbeek and Britton, *Mathematical Tools for Understanding Infectious Disease Dynamics* (2013); Perthame, *Parabolic Equations in Biology* (2015).

**Mathlib.** `Mathlib/Analysis/ODE`, `Mathlib/LinearAlgebra/Matrix/Irreducible`, `Mathlib/LinearAlgebra/Matrix/Stochastic.lean`; little support.

### C24 Control Theory

```yaml
code: C24
title: Control Theory
slug: control-theory
level: graduate
prereqs: [N10, C4, P4]
pages: 450
msc: [93B, 93C, 93D, 93E, 49K, 49L]
status: writing
```

**Why read it.** Control theory asks how to steer a system to a goal and keep it there despite noise. This volume treats linear systems, stability, optimal control, filtering and nonlinear controllability, and ends with the control of PDEs.

**Milestone.** The Pontryagin maximum principle.

**Chapters.** 1 Feedback and the control problem; 2 Controllability and the Kalman rank condition; 3 Observability and duality; 4 Stabilization and pole placement; 5 Lyapunov functions and LaSalle's principle; 6 The linear quadratic regulator and the Riccati equation; 7 The Kalman filter and LQG control; 8 The frequency domain and H∞ control; 9 The Pontryagin maximum principle; 10 Dynamic programming, the HJB equation and viscosity solutions; 11 Nonlinear controllability: Lie brackets and the Chow-Rashevskii theorem; 12 Control of the heat and wave equations.

**Recent research.** Fazel, Ge, Kakade and Mesbahi (2018) proved that policy gradient converges globally for the linear quadratic regulator. Dean, Mania, Matni, Recht and Tu (2020) gave sample complexity bounds for learning LQR. Control barrier functions give safety guarantees for nonlinear systems, and Koopman operator methods turn nonlinear control into linear algebra. Coron's return method proves controllability for nonlinear PDEs where linearization fails.

**Sources.** Sontag, *Mathematical Control Theory* (2nd edition, 1998); Zhou, Doyle and Glover, *Robust and Optimal Control* (1996); Coron, *Control and Nonlinearity* (2007); Liberzon, *Calculus of Variations and Optimal Control Theory* (2012).

**Mathlib.** `Mathlib/Analysis/ODE`; no Lyapunov theory (`Mathlib/Control` is about functional programming, not control theory).

## Research

### C16 Quantum Field Theory

```yaml
code: C16
title: Quantum Field Theory
slug: quantum-field-theory
level: research
prereqs: [C19, G11, G12]
pages: 450
msc: [81T]
status: planned
```

**Why read it.** Quantum field theory is the most accurate theory in physics, yet in four dimensions no interacting theory has been built with full mathematical rigour. This volume states the axioms, builds the theories that can be built in two and three dimensions, and explains the probabilistic methods that have advanced the subject since 2014.

**Milestone.** The P(φ)_2 models satisfy the Osterwalder-Schrader axioms and so give interacting Wightman theories (Glimm, Jaffe and Spencer).

**Chapters.** 1 Classical fields and the action; 2 Free fields and Fock space; 3 The Wightman axioms and reconstruction; 4 Euclidean fields, reflection positivity and the Osterwalder-Schrader theorem; 5 The Gaussian free field and Wick products; 6 Perturbation theory and renormalization; 7 The renormalization group of Wilson and Polchinski; 8 Constructive φ^4 in two and three dimensions; 9 Stochastic quantization and singular SPDEs; 10 Triviality in four dimensions; 11 Liouville theory and the conformal bootstrap; 12 Lattice gauge theory and the mass gap problem.

**Recent research.** Hairer (2014) built regularity structures, and Gubinelli, Imkeller and Perkowski (2015) built paracontrolled calculus; Gubinelli and Hofmanová (2021) used them to construct Φ^4_3 by a PDE method. Aizenman and Duminil-Copin (2021) proved that φ^4_4 lattice limits are Gaussian. David, Kupiainen, Rhodes and Vargas (2016) built Liouville theory on the sphere, Kupiainen, Rhodes and Vargas (2020) proved the DOZZ formula, and Guillarmou, Kupiainen, Rhodes and Vargas proved the conformal bootstrap for it. The numerical conformal bootstrap has bounded critical exponents of the three-dimensional Ising model since 2012. Chandra, Chevyrev, Hairer and Shen (2022) built the Langevin dynamics of Yang-Mills in two and three dimensions. Chatterjee started a probabilistic program on lattice gauge theories. Bauerschmidt, Brydges and Slade (2019) gave a rigorous renormalization group, and Bauerschmidt, Bodineau and Dagallier used the Polchinski equation to prove log-Sobolev inequalities. The Yang-Mills existence and mass gap problem is open.

**Sources.** Glimm and Jaffe, *Quantum Physics: A Functional Integral Point of View* (2nd edition, 1987); Streater and Wightman, *PCT, Spin and Statistics, and All That* (1964); Talagrand, *What Is a Quantum Field Theory?* (2022); Folland, *Quantum Field Theory: A Tourist Guide for Mathematicians* (2008).

**Mathlib.** `Mathlib/Analysis/Distribution/TemperedDistribution.lean`, `Mathlib/Probability/Distributions/Gaussian`; little support.

### C25 Finite Element Exterior Calculus

```yaml
code: C25
title: Finite Element Exterior Calculus
slug: finite-element-exterior-calculus
level: research
prereqs: [C10, G4]
pages: 400
msc: [65N, 58A]
status: planned
```

**Why read it.** Many PDEs, such as Maxwell's equations and mixed formulations of elasticity, need finite elements that respect the structure of the de Rham complex, or the method gives wrong answers. Finite element exterior calculus explains which elements work by the homological algebra of Hilbert complexes, and it now builds new elements for elasticity and for geometry.

**Milestone.** The stability and convergence theorem of Arnold, Falk and Winther: a subcomplex with bounded cochain projections gives a stable and convergent discretization of the Hodge Laplacian.

**Chapters.** 1 Spurious modes and why structure matters; 2 Hilbert complexes and their Hodge theory; 3 The L^2 de Rham complex; 4 The polynomial form spaces P_r and P_r^-; 5 Degrees of freedom and unisolvence; 6 Bounded cochain projections; 7 The stability and convergence theorem; 8 Mixed methods for the Hodge Laplacian: Darcy flow and Maxwell; 9 The elasticity complex and stress elements; 10 Complexes from complexes and the BGG construction; 11 Variational crimes and surfaces; 12 Regge elements, discrete curvature and open problems.

**Recent research.** Arnold, Falk and Winther (2006, 2010) founded the theory, and Arnold (2018) wrote its textbook. Arnold and Hu (2021) derived new complexes from old ones by the BGG construction. Conforming elements now exist for the Hessian, elasticity and divdiv complexes. Christiansen introduced Regge finite elements for metrics, and later work uses them to discretize curvature. Holst and Stern (2012) extended the theory to variational crimes on surfaces. Structure-preserving methods for magnetohydrodynamics use the same complexes.

**Sources.** Arnold, *Finite Element Exterior Calculus* (2018); Arnold, Falk and Winther, "Finite element exterior calculus, homological techniques, and applications" (*Acta Numerica*, 2006) and "Finite element exterior calculus: from Hodge theory to numerical stability" (*Bull. AMS*, 2010); Boffi, Brezzi and Fortin, *Mixed Finite Element Methods and Applications* (2013).

**Mathlib.** `Mathlib/Analysis/Calculus/DifferentialForm`, `Mathlib/LinearAlgebra/ExteriorAlgebra`, `Mathlib/LinearAlgebra/ExteriorPower`, `Mathlib/Analysis/Convex/SimplicialComplex`; no finite element spaces.

### C26 Randomized Numerical Linear Algebra

```yaml
code: C26
title: Randomized Numerical Linear Algebra
slug: randomized-numerical-linear-algebra
level: research
prereqs: [C3, P8]
pages: 350
msc: [65F, 68W, 60B]
status: planned
```

**Why read it.** Random sketches compress a large matrix to a small one that keeps the information we need, and they give the fastest known algorithms for low-rank approximation, least squares and trace estimation. This volume proves why the sketches work, with tools from random matrix theory.

**Milestone.** The Halko-Martinsson-Tropp bound for the randomized range finder: with a Gaussian sketch and a few extra columns, the expected error is within a small factor of the best rank-k error.

**Chapters.** 1 Why randomize; 2 Tools from random matrix theory; 3 Trace estimation: Hutchinson and Hutch++; 4 The randomized range finder and randomized SVD; 5 Power iteration and block Krylov methods; 6 Subspace embeddings; 7 Sketch-and-solve and sketch-and-precondition for least squares; 8 CUR and interpolative decompositions; 9 Nyström approximation and randomly pivoted Cholesky; 10 Fast solvers for Laplacian systems; 11 Random perturbation and pseudospectral shattering; 12 Fast matrix multiplication and open problems.

**Recent research.** Halko, Martinsson and Tropp (2011) analysed the randomized SVD, and Martinsson and Tropp (2020) surveyed the field. Clarkson and Woodruff (2013) gave sparse embeddings in input-sparsity time, and Nelson and Nguyen (2013) gave OSNAP. Avron, Maymounkov and Toledo (2010) built Blendenpik for least squares. Musco and Musco (2015) proved gap-free bounds for block Krylov methods. Meyer, Musco, Musco and Woodruff (2021) gave Hutch++. Chen, Epperly, Tropp and Webber introduced randomly pivoted Cholesky. Peng and Vempala (2021) solved sparse linear systems faster than matrix multiplication. Kyng and Sachdeva (2016) gave a simple approximate Gaussian elimination for Laplacians. Banks, Garza-Vargas, Kulkarni and Srivastava proved that the eigenproblem can be solved in nearly matrix multiplication time. The exponent ω of matrix multiplication is below 2.372 by papers from 2023 and 2024. Preprints of OpenAI of October and November 2026, not refereed, claim ω ≤ 9/4 and ω = 9/4.

**Sources.** Martinsson and Tropp, "Randomized numerical linear algebra: foundations and algorithms" (*Acta Numerica*, 2020); Halko, Martinsson and Tropp, "Finding structure with randomness" (*SIAM Review*, 2011); Woodruff, *Sketching as a Tool for Numerical Linear Algebra* (2014); Tropp, *An Introduction to Matrix Concentration Inequalities* (2015).

**Mathlib.** `Mathlib/Analysis/InnerProductSpace/SingularValues.lean`, `Mathlib/Probability/Moments/SubGaussian.lean`; no random matrix theory.

### C27 Uncertainty Quantification

```yaml
code: C27
title: Uncertainty Quantification
slug: uncertainty-quantification
level: research
prereqs: [C10, C13]
pages: 400
msc: [65C, 62F, 35R]
status: planned
```

**Why read it.** A simulation is only as good as its inputs, and most inputs are uncertain. Uncertainty quantification studies PDEs with random coefficients and the Bayesian solution of inverse problems in function space, and it proves error bounds that do not grow with the dimension.

**Milestone.** Stuart's theorem: under natural conditions on the forward map, the posterior of a Bayesian inverse problem in function space exists, is unique and depends Lipschitz-continuously on the data in the Hellinger metric.

**Chapters.** 1 Sources of uncertainty; 2 Random fields and the Karhunen-Loève expansion; 3 Elliptic PDEs with random coefficients; 4 Multilevel Monte Carlo; 5 Quasi-Monte Carlo for PDEs; 6 Polynomial chaos and stochastic Galerkin methods; 7 Sparse approximation and holomorphy in infinite dimension; 8 Gaussian process surrogates; 9 Bayesian inverse problems; 10 Well-posedness of the posterior; 11 MCMC in function space: the pCN method; 12 Data assimilation and the ensemble Kalman filter.

**Recent research.** Stuart (2010) set Bayesian inverse problems in function space. Cliffe, Giles, Scheichl and Teckentrup (2011) applied multilevel Monte Carlo to elliptic PDEs with random coefficients. Kuo, Schwab and Sloan (2012) proved dimension-free quasi-Monte Carlo rates. Cohen, DeVore and Schwab (2010) proved best n-term rates for parametric PDEs. Cotter, Roberts, Stuart and White (2013) gave the pCN sampler, whose rate does not degrade with the mesh. Iglesias, Law and Stuart (2013) introduced ensemble Kalman inversion. Liu and Wang (2016) introduced Stein variational gradient descent, and transport maps give a further route to sampling posteriors.

**Sources.** Sullivan, *Introduction to Uncertainty Quantification* (2015); Stuart, "Inverse problems: a Bayesian perspective" (*Acta Numerica*, 2010); Smith, *Uncertainty Quantification: Theory, Implementation, and Applications* (2014); Lord, Powell and Shardlow, *An Introduction to Computational Stochastic PDEs* (2014).

**Mathlib.** `Mathlib/Probability/Distributions/Gaussian`, `Mathlib/Probability/Kernel/Posterior.lean`; little support.

### C28 Scientific Machine Learning

```yaml
code: C28
title: Scientific Machine Learning
slug: scientific-machine-learning
level: research
prereqs: [C10, C12]
pages: 400
msc: [68T, 65M, 65N]
status: planned
```

**Why read it.** Neural networks now solve PDEs, learn solution operators and forecast the weather. This volume states what has been proved about these methods: approximation of functions and operators, error bounds, and the limits that parametric complexity imposes.

**Milestone.** Universal approximation of operators by neural operators (Kovachki et al.) and error estimates for DeepONets (Lanthaler, Mishra and Karniadakis 2022).

**Chapters.** 1 The operator learning problem; 2 Neural network approximation in Sobolev spaces; 3 Physics-informed neural networks; 4 The deep Ritz method; 5 Deep BSDE methods for high-dimensional PDEs; 6 Universal approximation of operators: Chen and Chen; 7 DeepONets; 8 Fourier neural operators and neural operators; 9 Approximation rates and parametric complexity; 10 Sample complexity of operator learning; 11 Hybrid solvers; 12 Learned weather prediction.

**Recent research.** Chen and Chen (1995) proved universal approximation of operators. Raissi, Perdikaris and Karniadakis (2019) introduced physics-informed neural networks. E and Yu (2018) introduced the deep Ritz method, and Han, Jentzen and E (2018) solved high-dimensional PDEs by deep learning. Lu, Jin, Pang, Zhang and Karniadakis (2021) introduced DeepONets, and Li et al. (2021) Fourier neural operators. Kovachki et al. (2023) gave the general theory of neural operators. Lanthaler, Mishra and Karniadakis (2022) proved error bounds for DeepONets, and Lanthaler and Stuart proved a curse of parametric complexity. Grohs, Hornung, Jentzen and von Wurstemberger proved that networks overcome the curse of dimensionality for Black-Scholes PDEs. Lam et al. (2023) built GraphCast for medium-range weather.

**Sources.** Kovachki, Li, Liu, Azizzadenesheli, Bhattacharya, Stuart and Anandkumar, "Neural operator: learning maps between function spaces" (*JMLR*, 2023); Kovachki, Lanthaler and Stuart, "Operator learning: algorithms and analysis" (2024); Beck, Hutzenthaler, Jentzen and Kuckuck, "An overview on machine learning methods for partial differential equations" (2023).

**Mathlib.** Little support.

### C29 Theory of Deep Learning

```yaml
code: C29
title: Theory of Deep Learning
slug: theory-of-deep-learning
level: research
prereqs: [C12]
pages: 450
msc: [68T, 62G]
status: planned
```

**Why read it.** Deep networks work far better than classical theory predicts, and theory has explained only part of why. This volume states what is proved about approximation, optimization and generalization of deep networks and transformers, and it separates proved results from open questions.

**Milestone.** The neural tangent kernel theorem: in the infinite-width limit, gradient descent on a network follows kernel regression with a fixed kernel, and wide networks converge linearly to zero training loss.

**Chapters.** 1 What a theory must explain; 2 Universal approximation; 3 Approximation rates and the role of depth; 4 Depth separation; 5 The geometry of the loss surface; 6 The neural tangent kernel and lazy training; 7 Mean-field limits of two-layer networks; 8 Implicit bias of gradient descent; 9 Generalization bounds for networks; 10 Double descent and benign overfitting; 11 Transformers: expressivity and in-context learning; 12 What is not known.

**Recent research.** Telgarsky (2016) and Eldan and Shamir (2016) proved that depth gives exponential gains for some functions. Yarotsky (2017) gave sharp rates for ReLU networks in Sobolev spaces. Jacot, Gabriel and Hongler (2018) found the neural tangent kernel, and Du et al. and Allen-Zhu, Li and Song (2019) proved global convergence for wide networks. Chizat, Oyallon and Bach (2019) analysed lazy training. Soudry et al. (2018) proved that gradient descent on separable data converges to the max-margin solution. Bartlett, Foster and Telgarsky (2017) gave margin bounds by spectral norms. Mei and Montanari (2022) computed the double descent curve for random features. Pérez, Barceló and Marinković (2021) proved transformers Turing complete with unbounded precision, Hahn (2020) proved limits for fixed-precision attention, and later work placed bounded-precision transformers in TC^0. Several groups proved that linear attention can implement gradient descent in context. The edge of stability and scaling laws have no full theory.

**Sources.** Berner, Grohs, Kutyniok and Petersen, "The modern mathematics of deep learning" (2022); Bartlett, Montanari and Rakhlin, "Deep learning: a statistical viewpoint" (*Acta Numerica*, 2021); Roberts, Yaida and Hanin, *The Principles of Deep Learning Theory* (2022); Telgarsky, *Deep Learning Theory* (lecture notes).

**Mathlib.** `Mathlib/Combinatorics/SetFamily/Shatter.lean`; little support.

### C30 Topological Data Analysis

```yaml
code: C30
title: Topological Data Analysis
slug: topological-data-analysis
level: research
prereqs: [G5, C5, P3]
pages: 400
msc: [55N, 62R, 68U]
status: planned
```

**Why read it.** Data often have shape, such as loops, voids and branches, that statistics of points do not see. Persistent homology measures this shape at every scale at once, and its stability theorems make it a tool that is safe to apply to noisy data.

**Milestone.** The isometry theorem: the interleaving distance between persistence modules equals the bottleneck distance between their barcodes.

**Chapters.** 1 The shape of point clouds; 2 Čech, Rips, Delaunay and alpha complexes, and the nerve theorem; 3 Homology by matrix reduction; 4 Persistence modules and the structure theorem; 5 Computing persistence: clearing, cohomology and Ripser; 6 Stability and the isometry theorem; 7 Zigzag persistence and quiver representations; 8 Statistics on barcodes; 9 Vectorizations and kernels; 10 Mapper and Reeb graphs; 11 Random complexes; 12 Multiparameter persistence.

**Recent research.** Cohen-Steiner, Edelsbrunner and Harer (2007) proved the stability theorem, and Chazal, Cohen-Steiner, Glisse, Guibas and Oudot (2009) proved it for interleavings. Lesnick (2015) proved the isometry theorem for multiparameter modules, and Bauer and Lesnick (2015) gave a proof by induced matchings. Bauer (2021) built Ripser. Bubenik (2015) gave a vectorization of barcodes for statistics, and Fasy, Lecci, Rinaldo, Wasserman, Balakrishnan and Singh (2014) gave confidence sets. Singh, Mémoli and Carlsson (2007) introduced Mapper. Kahle and others found the homology of random complexes, and Hiraoka, Shirai and Trinh found limit theorems for persistence diagrams. Carlsson, Ishkhanov, de Silva and Zomorodian (2008) found a Klein bottle in natural images, and Gardner et al. (2022) found a torus in grid cell activity. Mischaikow and Nanda (2013) used discrete Morse theory to speed up computation. Signed barcodes are a new invariant for multiparameter persistence.

**Sources.** Edelsbrunner and Harer, *Computational Topology* (2010); Oudot, *Persistence Theory: From Quiver Representations to Data Analysis* (2015); Chazal, de Silva, Glisse and Oudot, *The Structure and Stability of Persistence Modules* (2016); Dey and Wang, *Computational Topology for Data Analysis* (2022).

**Mathlib.** `Mathlib/AlgebraicTopology/SingularHomology`, `Mathlib/Analysis/Convex/SimplicialComplex`; no persistent homology.

### C31 First-Order Methods

```yaml
code: C31
title: First-Order Methods
slug: first-order-methods
level: research
prereqs: [C17, P3]
pages: 400
msc: [90C, 65K]
status: planned
```

**Why read it.** Large problems in learning and imaging are solved with gradients only. This volume proves the best rates that gradient methods can reach, shows how computers now find and verify these rates, and treats the stochastic and nonconvex problems of machine learning.

**Milestone.** The rate O(L/k^2) is optimal for smooth convex minimization with first-order methods, and the optimized gradient method of Kim and Fessler reaches the exact lower bound.

**Chapters.** 1 The oracle model; 2 Gradient descent; 3 Lower bounds; 4 Acceleration and the optimized gradient method; 5 Performance estimation problems; 6 Proximal methods and operator splitting; 7 Mirror descent; 8 Stochastic gradient descent and variance reduction; 9 Adaptive methods; 10 Stationary points of nonconvex functions; 11 Escaping saddles and the Kurdyka-Łojasiewicz property; 12 Step sizes beyond 1/L.

**Recent research.** Drori and Teboulle (2014) introduced performance estimation, and Taylor, Hendrickx and Glineur (2017) made it exact. Kim and Fessler (2016) found the optimized gradient method. Altschuler and Parrilo (2023) and Grimmer (2023) proved that long step sizes speed up gradient descent. Carmon, Duchi, Hinder and Sidford (2020) proved lower bounds for finding stationary points. Lee, Simchowitz, Jordan and Recht (2016) proved that gradient descent avoids strict saddles, and Jin, Ge, Netrapalli, Kakade and Jordan (2017) escaped them in polynomial time. Attouch, Bolte and Svaiter (2013) and Bolte, Sabach and Teboulle (2014) proved convergence under the Kurdyka-Łojasiewicz property. Reddi, Kale and Kumar (2018) proved that Adam can fail to converge. Variance reduction (SAG, SVRG, SAGA) and Katyusha (Allen-Zhu 2017) gave optimal finite-sum rates. Bauschke, Bolte and Teboulle (2017) and Lu, Freund and Nesterov (2018) introduced relative smoothness. Su, Boyd and Candès (2016) gave the ODE limit of acceleration.

**Sources.** Nesterov, *Lectures on Convex Optimization* (2018); Beck, *First-Order Methods in Optimization* (2017); Lan, *First-order and Stochastic Optimization Methods for Machine Learning* (2020); d'Aspremont, Scieur and Taylor, *Acceleration Methods* (2021).

**Mathlib.** `Mathlib/Analysis/Convex`, `Mathlib/Analysis/Calculus/Gradient`; little support for algorithms.

### C32 Semidefinite Programming and Sums of Squares

```yaml
code: C32
title: Semidefinite Programming and Sums of Squares
slug: semidefinite-programming-and-sums-of-squares
level: research
prereqs: [C17, C7, G7]
pages: 400
msc: [90C, 14P]
status: planned
```

**Why read it.** A polynomial that is a sum of squares is nonnegative, and this certificate can be found by semidefinite programming. This idea gives the strongest known relaxations for hard problems, links real algebraic geometry with optimization, and gives both algorithms and lower bounds in complexity theory.

**Milestone.** Putinar's Positivstellensatz and the convergence of the Lasserre hierarchy for polynomial optimization over compact sets.

**Chapters.** 1 Hilbert's seventeenth problem; 2 Spectrahedra and semidefinite duality; 3 Sums of squares as semidefinite programs; 4 The Positivstellensätze of Schmüdgen and Putinar; 5 Moments and the Lasserre hierarchy; 6 Flat extensions and extraction of optima; 7 How many nonnegative polynomials are sums of squares; 8 Spectrahedral shadows; 9 The theta function, max-cut and the unique games conjecture; 10 Sum-of-squares lower bounds for planted clique; 11 Sums of squares for tensors and for statistics with corrupted data; 12 Linear and semidefinite bounds for codes and sphere packing.

**Recent research.** Blekherman (2006) proved that most nonnegative polynomials are not sums of squares. Barak, Hopkins, Kelner, Kothari, Moitra and Potechin (2016) proved sum-of-squares lower bounds for planted clique. Hopkins and Li (2018) and Kothari, Steinhardt and Steurer (2018) used sums of squares to learn mixtures of Gaussians. Raghavendra (2008) proved that, under the unique games conjecture, the basic semidefinite program is optimal for every constraint satisfaction problem. Scheiderer (2018) found convex semialgebraic sets that are not spectrahedral shadows. Nie (2014) proved finite convergence of the Lasserre hierarchy under generic conditions. O'Donnell (2017) showed that sum-of-squares proofs can need large bit complexity, and Raghavendra and Weitz (2017) gave conditions that bound it. Boumal, Voroninski and Bandeira (2016) proved that low-rank Burer-Monteiro methods find global optima, and Waldspurger and Waters (2020) proved that the rank bound is tight. Bachoc and Vallentin (2008) bounded kissing numbers by semidefinite programming. Viazovska (2016) solved sphere packing in dimension 8, and Cohn, Kumar, Miller, Radchenko and Viazovska (2017) in dimension 24, with linear programming bounds.

**Sources.** Blekherman, Parrilo and Thomas (editors), *Semidefinite Optimization and Convex Algebraic Geometry* (2013); Lasserre, *Moments, Positive Polynomials and Their Applications* (2010); Marshall, *Positive Polynomials and Sums of Squares* (2008); Barak and Steurer, *Proofs, Beliefs, and Algorithms through the Lens of Sum-of-Squares* (lecture notes).

**Mathlib.** `Mathlib/Algebra/Ring/SumsOfSquares.lean`, `Mathlib/Analysis/Matrix/PosDef.lean`, `Mathlib/LinearAlgebra/Matrix/PosDef.lean`; no Positivstellensatz.

### C33 Integer Programming

```yaml
code: C33
title: Integer Programming
slug: integer-programming
level: research
prereqs: [C7]
pages: 400
msc: [90C, 11H, 52B]
status: planned
```

**Why read it.** Integer programs model scheduling, routing and design, and solvers handle instances with millions of variables. This volume gives the theory behind the solvers (polyhedra, cutting planes, branch and cut) and the geometry of numbers that gives the best algorithms in fixed dimension.

**Milestone.** Lenstra's theorem that integer programming in fixed dimension is solvable in polynomial time, and its improvement to (log n)^{O(n)} by Reis and Rothvoss (2023).

**Chapters.** 1 Modelling with integer variables; 2 Integer hulls and Meyer's theorem; 3 Total unimodularity and total dual integrality; 4 Cutting planes and the Chvátal closure; 5 Branch and cut; 6 Lattices and the LLL algorithm; 7 Lenstra's algorithm and the flatness theorem; 8 Subspace flatness and the Reis-Rothvoss theorem; 9 Proximity and the Steinitz lemma; 10 N-fold and bimodular integer programs; 11 Extended formulations and their limits; 12 Δ-modular programs and open problems.

**Recent research.** Reis and Rothvoss (2023) proved the subspace flatness conjecture and the (log n)^{O(n)} algorithm. Eisenbrand and Weismantel (2018) used the Steinitz lemma to give pseudo-polynomial algorithms and proximity bounds. Fiorini, Massar, Pokutta, Tiwary and de Wolf (2012) and Rothvoss (2014) proved lower bounds on extended formulations. Hemmecke, Onn and Romanchuk (2013) gave a cubic algorithm for n-fold programs, and later work made it near-linear. Artmann, Weismantel and Zenklusen (2017) solved bimodular integer programs in strongly polynomial time. Whether Δ-modular programs are polynomial for every fixed Δ is open.

**Sources.** Conforti, Cornuéjols and Zambelli, *Integer Programming* (2014); Schrijver, *Theory of Linear and Integer Programming* (1986); Jünger et al. (editors), *50 Years of Integer Programming 1958 to 2008* (2010).

**Mathlib.** `Mathlib/LinearAlgebra/Matrix/Determinant/TotallyUnimodular.lean`; little support (no LLL).

### C34 Mechanism Design

```yaml
code: C34
title: Mechanism Design
slug: mechanism-design
level: research
prereqs: [C21, C7]
pages: 400
msc: [91B, 91A]
status: planned
```

**Why read it.** Auctions, matching markets and voting rules are games that someone designs, and the designer wants good outcomes even when agents act in their own interest. This volume proves the classical theorems of mechanism design and the newer results that use duality, approximation and computation.

**Milestone.** The strong duality theorem of Daskalakis, Deckelbaum and Tzamos (2017) for optimal multi-item auctions, built on Myerson's theorem for one item.

**Chapters.** 1 The rules of a game; 2 Arrow and Gibbard-Satterthwaite; 3 The VCG mechanism; 4 The revelation principle and incentive compatibility; 5 Myerson's optimal auction; 6 Multi-item auctions and duality; 7 Simple versus optimal mechanisms and prophet inequalities; 8 Matching markets and stable matching; 9 The price of anarchy and smoothness; 10 Computational limits: PPAD and communication; 11 Information design; 12 Learning mechanisms from data.

**Recent research.** Daskalakis, Deckelbaum and Tzamos (2017) gave strong duality for multi-item auctions. Hart and Nisan showed that selling items separately can lose most of the revenue for correlated values. Babaioff, Immorlica, Lucier and Weinberg (2014) proved that the better of selling separately and as a bundle gets a constant fraction of the optimal revenue for additive buyers. Chawla, Hartline, Malec and Sivan (2010) linked posted prices to prophet inequalities. Roughgarden (2015) introduced smoothness to bound the price of anarchy. Milgrom and Segal (2020) described the design of the FCC incentive auction. Babichenko and Rubinstein (2017) proved communication lower bounds for approximate Nash equilibrium. Kamenica and Gentzkow (2011) founded Bayesian persuasion. Dütting, Feng, Narasimhan, Parkes and Ravindranath (2019) learned auctions with neural networks (RegretNet). The optimal auction for two items with independent values has no general description.

**Sources.** Nisan, Roughgarden, Tardos and Vazirani (editors), *Algorithmic Game Theory* (2007); Krishna, *Auction Theory* (2nd edition, 2010); Roughgarden, *Twenty Lectures on Algorithmic Game Theory* (2016); Hartline, *Mechanism Design and Approximation* (draft).

**Mathlib.** Little support.

### C35 Model Uncertainty and Rough Volatility

```yaml
code: C35
title: Model Uncertainty and Rough Volatility
slug: model-uncertainty-and-rough-volatility
level: research
prereqs: [C22, N21]
pages: 400
msc: [91G, 60G, 60H]
status: planned
```

**Why read it.** Classical finance assumes one known model, but markets show that every model is wrong. This volume treats two answers: pricing that holds for every model consistent with observed prices, which leads to martingale optimal transport, and volatility models driven by rough fractional noise, which fit observed data.

**Milestone.** The superhedging duality for martingale optimal transport (Beiglböck, Henry-Labordère and Penkner 2013): the cheapest model-free hedge equals the highest price over all martingale models that fit the market.

**Chapters.** 1 Where Black-Scholes fails; 2 The fundamental theorem of asset pricing revisited; 3 Superhedging duality; 4 Quasi-sure analysis; 5 The Bouchard-Nutz theorem; 6 Martingale optimal transport; 7 The left-curtain coupling; 8 Fractional Brownian motion and rough paths; 9 Evidence for rough volatility; 10 The rough Heston model; 11 Pricing and asymptotics under rough volatility; 12 Hedging with learned strategies.

**Recent research.** Gatheral, Jaisson and Rosenbaum (2018) proposed rough volatility. El Euch and Rosenbaum (2019) found the characteristic function of the rough Heston model. Bayer, Friz and Gatheral (2016) priced options under rough volatility. Beiglböck, Henry-Labordère and Penkner (2013) proved the martingale transport duality, and Beiglböck and Juillet (2016) found the left-curtain coupling. Dolinsky and Soner (2014) proved the duality in continuous time. Bouchard and Nutz (2015) proved the fundamental theorem under model uncertainty, and Burzoni, Frittelli, Hou, Maggis and Obłój extended it pathwise. Buehler, Gonon, Teichmann and Wood (2019) introduced deep hedging. Whether volatility is rough is still debated in the statistical literature.

**Sources.** Henry-Labordère, *Model-free Hedging: A Martingale Optimal Transport Viewpoint* (2017); Bayer, Friz, Fukasawa, Gatheral, Jacquier and Rosenbaum (editors), *Rough Volatility* (SIAM, 2023); Friz and Hairer, *A Course on Rough Paths* (2nd edition, 2020).

**Mathlib.** `Mathlib/Probability/Martingale`; little support.

### C36 Mathematics of Evolution

```yaml
code: C36
title: Mathematics of Evolution
slug: mathematics-of-evolution
level: research
prereqs: [C23, P6]
pages: 400
msc: [92D, 60J]
status: planned
```

**Why read it.** Evolution is a random process acting on populations, and its mathematics joins Markov chains, diffusions, coalescents and PDEs. This volume treats the models of population genetics, the genealogies they produce, evolution in space, and the algebra of phylogenetic trees.

**Milestone.** The universality of Kingman's coalescent for many population models, and the classification of exchangeable coalescents with multiple mergers (Pitman 1999; Sagitov 1999).

**Chapters.** 1 Darwin and Mendel in mathematical form; 2 The Wright-Fisher and Moran models; 3 Diffusion limits and Kimura's formulas; 4 Kingman's coalescent; 5 Λ-coalescents; 6 Selection and the ancestral selection graph; 7 Evolution in space: stepping stones and the spatial Λ-Fleming-Viot process; 8 Travelling waves and rapidly adapting populations; 9 Replicator equations and adaptive dynamics; 10 Evolution on graphs; 11 Phylogenetics and algebraic statistics; 12 Open problems.

**Recent research.** Barton, Etheridge and Véber (2010) introduced the spatial Λ-Fleming-Viot process. Berestycki, Berestycki and Schweinsberg (2013) proved that the genealogy of branching Brownian motion with absorption is the Bolthausen-Sznitman coalescent. Schweinsberg proved similar results for rapidly adapting populations. Galanis, Göbel, Goldberg, Lapinskas and Richerby (2017) built strong amplifiers of selection on graphs. Friedland and Gross (2012) and Bates and Oeding (2011) proved the set-theoretic salmon conjecture on phylogenetic invariants. Champagnat (2006) derived the canonical equation of adaptive dynamics from individual-based models.

**Sources.** Etheridge, *Some Mathematical Models from Population Genetics* (2011); Durrett, *Probability Models for DNA Sequence Evolution* (2nd edition, 2008); Berestycki, *Recent Progress in Coalescent Theory* (2009); Hofbauer and Sigmund, *Evolutionary Games and Population Dynamics* (1998).

**Mathlib.** `Mathlib/Probability/Kernel`; little support.

### C37 Reinforcement Learning

```yaml
code: C37
title: Reinforcement Learning
slug: reinforcement-learning
level: research
prereqs: [C24, C12]
pages: 400
msc: [93E, 90C, 68T]
status: planned
```

**Why read it.** Reinforcement learning is optimal control when the model is unknown and must be learned from interaction. This volume proves how many samples and how much regret are needed, from finite Markov decision processes to large state spaces with function approximation.

**Milestone.** Matching upper and lower bounds on regret for finite-horizon Markov decision processes (Azar, Osband and Munos 2017).

**Chapters.** 1 Sequential decisions; 2 Markov decision processes and the Bellman equation; 3 Value iteration and policy iteration; 4 Stochastic approximation and Q-learning; 5 Temporal difference learning with function approximation; 6 Bandits and the Lai-Robbins bound; 7 Optimism and minimax regret for MDPs; 8 Sample complexity with a generative model; 9 Policy gradient methods; 10 The linear quadratic regulator as a test case; 11 Large state spaces: linear MDPs, Bellman rank and the decision-estimation coefficient; 12 Offline learning, lower bounds and open problems.

**Recent research.** Azar, Munos and Kappen (2013) found the sample complexity with a generative model, and Agarwal, Kakade and Yang (2020) completed it. Jaksch, Ortner and Auer (2010) introduced UCRL2. Jin, Allen-Zhu, Bubeck and Jordan (2018) proved that Q-learning with exploration bonuses is efficient, and Jin, Yang, Wang and Jordan (2020) solved linear MDPs. Agarwal, Kakade, Lee and Mahajan (2021) proved global convergence of policy gradient methods. Fazel, Ge, Kakade and Mesbahi (2018) did the same for LQR. Weisz, Amortila and Szepesvári (2021) and Du, Kakade, Wang and Yang (2020) proved exponential lower bounds when only the optimal value is linear. Jin, Liu and Miryoosefi (2021) introduced Bellman eluder dimension, and Foster, Kakade, Qian and Rakhlin (2021) the decision-estimation coefficient. Bhandari, Russo and Singal (2018) gave finite-time bounds for TD learning.

**Sources.** Sutton and Barto, *Reinforcement Learning: An Introduction* (2nd edition, 2018); Agarwal, Jiang, Kakade and Sun, *Reinforcement Learning: Theory and Algorithms* (lecture notes); Lattimore and Szepesvári, *Bandit Algorithms* (2020); Bertsekas, *Dynamic Programming and Optimal Control* (4th edition, 2017).

**Mathlib.** `Mathlib/Probability/Martingale`; little support.

### C38 Quantum Computation

```yaml
code: C38
title: Quantum Computation
slug: quantum-computation
level: research
prereqs: [C14, D5, D14]
pages: 450
msc: [81P, 68Q, 94B]
status: planned
```

**Why read it.** A quantum computer can factor integers and simulate physics faster than any known classical method, but only if errors are corrected. This volume treats quantum information, the main algorithms, quantum complexity, and the theory of quantum error correction up to the good quantum LDPC codes of 2022.

**Milestone.** The existence of good quantum LDPC codes, with constant rate and linear distance (Panteleev and Kalachev 2022; Leverrier and Zémor 2022).

**Chapters.** 1 Qubits, gates and circuits; 2 Density operators, channels and measurement; 3 Entanglement, Bell's theorem and Tsirelson's bound; 4 The quantum Fourier transform, phase estimation and Shor's algorithm; 5 Grover's algorithm and its optimality; 6 Hamiltonian simulation and the quantum singular value transform; 7 BQP, QMA and the local Hamiltonian problem; 8 The Knill-Laflamme conditions and stabilizer codes; 9 CSS codes, the toric code and surface codes; 10 The threshold theorem; 11 Quantum LDPC codes from chain complexes; 12 Good quantum LDPC codes.

**Recent research.** Panteleev and Kalachev (2022) and Leverrier and Zémor (2022) built good quantum LDPC codes. Anshu, Breuckmann and Nirkhe (2023) proved the NLTS conjecture. Google reported quantum advantage on random circuit sampling (2019) and surface code memory below threshold (2024). Ji, Natarajan, Vidick, Wright and Yuen (2020) proved MIP* = RE, which refutes Connes' embedding conjecture. Regev (2023) gave a factoring circuit with fewer gates than Shor's. Raz and Tal (2019) gave an oracle separation of BQP and PH. Mahadev (2018) gave classical verification of quantum computation. Gilyén, Su, Low and Wiebe (2019) introduced the quantum singular value transform, and Tang (2019) dequantized recommendation systems. Bravyi, Gosset and König (2018) proved an unconditional advantage for shallow circuits. The quantum PCP conjecture is open.

**Sources.** Nielsen and Chuang, *Quantum Computation and Quantum Information* (10th anniversary edition, 2010); Watrous, *The Theory of Quantum Information* (2018); Breuckmann and Eberhardt, "Quantum low-density parity-check codes" (*PRX Quantum*, 2021).

**Mathlib.** `Mathlib/Analysis/CStarAlgebra/CompletelyPositiveMap.lean`, `Mathlib/Analysis/InnerProductSpace/TensorProduct.lean`, `Mathlib/InformationTheory/Hamming.lean`; no qubits or quantum codes.

### C39 Quantum Many-Body Systems

```yaml
code: C39
title: Quantum Many-Body Systems
slug: quantum-many-body-systems
level: research
prereqs: [C19, N14]
pages: 450
msc: [81V, 82B, 46L]
status: planned
```

**Why read it.** Matter is made of many quantum particles, and its properties (stability, condensation, superfluidity, topological order) are theorems about operators on huge tensor products. This volume treats Bose gases and quantum spin systems, the two areas where rigorous results are deepest.

**Milestone.** The Lee-Huang-Yang formula for the ground state energy of the dilute Bose gas (upper bound by Yau and Yin 2009; lower bound by Fournais and Solovej 2020).

**Chapters.** 1 Tensor products, symmetry and Fock space; 2 Stability of matter; 3 Second quantization; 4 Hartree and Hartree-Fock theory; 5 The dilute Bose gas and the Lee-Huang-Yang formula; 6 Bose-Einstein condensation in the Gross-Pitaevskii limit; 7 Bogoliubov theory; 8 Derivation of the Gross-Pitaevskii dynamics; 9 Quantum spin systems, C*-dynamics and KMS states; 10 Lieb-Robinson bounds and clustering; 11 Gapped phases, area laws and indices; 12 Open problems.

**Recent research.** Yau and Yin (2009) and Fournais and Solovej (2020) proved the Lee-Huang-Yang formula, and Basti, Cenatiempo and Schlein gave a second proof of the upper bound. Boccato, Brennecke, Cenatiempo and Schlein (2019) proved Bogoliubov theory in the Gross-Pitaevskii regime. Erdős, Schlein and Yau (2010) derived the Gross-Pitaevskii equation. Lewin, Nam and Rougerie (2014) derived Hartree theory from many-body ground states. Hastings (2007) proved the area law in one dimension. Hastings and Michalakis (2015) proved quantization of Hall conductance. Bachmann, Michalakis, Nachtergaele and Sims (2012) proved automorphic equivalence of gapped phases. Ogata defined an index for symmetry-protected phases in one dimension. Imbrie (2016) proved many-body localization for a spin chain under an assumption on level statistics. Cubitt, Perez-Garcia and Wolf (2015) proved that the spectral gap is undecidable. As of December 2026 no refereed proof is known of the Haldane conjecture, or of Bose-Einstein condensation at positive temperature in the thermodynamic limit. Preprints of OpenAI claim the conjecture for spin one (September 2026) and condensation for dilute hard spheres (October 2026).

**Sources.** Lieb and Seiringer, *The Stability of Matter in Quantum Mechanics* (2010); Lieb, Seiringer, Solovej and Yngvason, *The Mathematics of the Bose Gas and its Condensation* (2005); Bratteli and Robinson, *Operator Algebras and Quantum Statistical Mechanics I and II*; Naaijkens, *Quantum Spin Systems on Infinite Lattices* (2017).

**Mathlib.** `Mathlib/Analysis/CStarAlgebra` (`GelfandNaimarkSegal.lean`), `Mathlib/Analysis/VonNeumannAlgebra`; little support for many-body physics.

### C40 Black Hole Stability

```yaml
code: C40
title: Black Hole Stability
slug: black-hole-stability
level: research
prereqs: [C15, N18]
pages: 450
msc: [83C, 35Q, 35L]
status: planned
```

**Why read it.** Are the black holes of general relativity stable under small perturbations? The answer needs the full machinery of nonlinear hyperbolic PDE, and it was reached for slowly rotating Kerr black holes only in the 2020s. This volume leads from waves on black hole backgrounds to the nonlinear theorem and to the inside of black holes.

**Milestone.** The nonlinear stability of the Kerr family for small angular momentum (Klainerman and Szeftel, with Giorgi, 2022).

**Chapters.** 1 The stability question; 2 The Einstein equations as a hyperbolic system; 3 Kerr geometry; 4 Waves on black holes: the red-shift effect and vector field methods; 5 Decay of waves on Kerr; 6 The Teukolsky equation and mode stability; 7 Linear stability of Schwarzschild; 8 The stability of Minkowski space revisited; 9 Kerr-de Sitter: the theorem of Hintz and Vasy; 10 Kerr stability for small angular momentum; 11 Cauchy horizons and strong cosmic censorship; 12 Open problems.

**Recent research.** Giorgi, Klainerman and Szeftel (2022) proved Kerr stability for small angular momentum, after Klainerman and Szeftel (2020) did polarized perturbations of Schwarzschild. Dafermos, Holzegel, Rodnianski and Taylor (2021) proved Schwarzschild stability without symmetry in codimension three. Hintz and Vasy (2018) proved the stability of Kerr-de Sitter. Dafermos, Holzegel and Rodnianski (2019) proved linear stability of Schwarzschild. Shlapentokh-Rothman and Teixeira da Costa proved decay for the Teukolsky equation in the full subextremal range. Dafermos and Luk (2017) proved C^0 stability of the Kerr Cauchy horizon, which disproves the C^0 form of strong cosmic censorship. Kehle and Unger (2022 preprint) disproved the third law of black hole thermodynamics. Lindblad and Rodnianski (2010) proved Minkowski stability in harmonic gauge. Christodoulou (2009) and Klainerman and Rodnianski (2012) proved that trapped surfaces form. Moschidis proved instability of anti-de Sitter space for the Einstein-null dust system.

**Sources.** Christodoulou and Klainerman, *The Global Nonlinear Stability of the Minkowski Space* (1993); Dafermos and Rodnianski, "Lectures on black holes and linear waves" (*Clay Math. Proc.*, 2013); Klainerman and Szeftel, *Global Nonlinear Stability of Schwarzschild Spacetime under Polarized Perturbations* (2020).

**Mathlib.** Little support (no Lorentzian geometry).

### C41 Mathematics of Materials

```yaml
code: C41
title: Mathematics of Materials
slug: mathematics-of-materials
level: research
prereqs: [C18, N17]
pages: 400
msc: [74B, 74N, 74Q, 74K, 80A, 49J]
status: planned
```

**Why read it.** Crystals, alloys, composites and thin films show patterns and laws that the calculus of variations can predict. This volume treats nonlinear elasticity, microstructure, thin structures, homogenization and phase change, and shows how continuum laws arise from atoms.

**Milestone.** The geometric rigidity theorem of Friesecke, James and Müller (2002) and the derivation of plate theories from three-dimensional elasticity by Γ-convergence.

**Chapters.** 1 What a model of a material must predict; 2 Ball's existence theorem and polyconvexity; 3 Quasiconvexity and lower semicontinuity; 4 Microstructure and martensite; 5 Rigidity and thin plates; 6 Phase transitions and the Modica-Mortola theorem; 7 From atoms to continua and crystallization; 8 Periodic and stochastic homogenization; 9 Dislocations and fracture; 10 Thermomechanics and the Clausius-Duhem inequality; 11 The Stefan problem; 12 Free boundaries in the Stefan problem and open problems.

**Recent research.** Friesecke, James and Müller (2002, 2006) proved geometric rigidity and derived a hierarchy of plate theories. Theil (2006) proved crystallization in two dimensions for a class of potentials. Gloria and Otto (2011) proved optimal error bounds in stochastic homogenization, Armstrong and Smart (2016) gave a quantitative theory, and Armstrong, Kuusi and Mourrat (2019) wrote it up as a book. Figalli, Ros-Oton and Serra proved generic regularity of free boundaries in the Stefan problem. Garroni, Leoni and Ponsiglione (2010) derived line tension for dislocations by Γ-convergence. Ball and Majumdar (2010) studied the Landau-de Gennes model of liquid crystals. Song et al. (2013) built alloys with low hysteresis by the compatibility conditions of the theory. Many of Ball's open problems (2002), such as regularity of minimizers in nonlinear elasticity, are open.

**Sources.** Ball, "Some open problems in elasticity" (2002); Müller, "Variational models for microstructure and phase transitions" (1999); Bhattacharya, *Microstructure of Martensite* (2003); Braides, *Γ-convergence for Beginners* (2002); Armstrong, Kuusi and Mourrat, *Quantitative Stochastic Homogenization and Large-Scale Regularity* (2019).

**Mathlib.** `Mathlib/Analysis/Distribution/Sobolev.lean`; little support.

### C42 Electromagnetic Waves and Photonics

```yaml
code: C42
title: Electromagnetic Waves and Photonics
slug: electromagnetic-waves-and-photonics
level: research
prereqs: [C18, N19]
pages: 400
msc: [78A, 35P, 35Q]
status: planned
```

**Why read it.** Light and radio waves obey Maxwell's equations, and the design of antennas, photonic crystals and metamaterials depends on their mathematics. This volume treats scattering by obstacles, periodic media and band gaps, Dirac points and topological edge states, and the design of cloaks; the inverse conductivity problem is left to N40.

**Milestone.** Fefferman and Weinstein's theorem (2012): Schrödinger operators with honeycomb lattice potentials have Dirac points, and the associated wave packets obey a Dirac equation.

**Chapters.** 1 Maxwell's equations and their energy; 2 The Helmholtz equation and radiation conditions; 3 Boundary integral equations; 4 Electromagnetic obstacle scattering; 5 High-frequency asymptotics and diffraction; 6 Inverse scattering: sampling and factorization methods; 7 Floquet-Bloch theory; 8 Band gaps in photonic crystals; 9 Dirac points in honeycomb media; 10 Edge states and topological protection; 11 Transformation optics and cloaking; 12 Subwavelength resonators and metamaterials.

**Recent research.** Fefferman and Weinstein (2012) proved the existence of Dirac points in honeycomb media, and Fefferman, Lee-Thorp and Weinstein proved the existence of topologically protected edge states. Drouot proved a bulk-edge correspondence for continuum models. Greenleaf, Lassas and Uhlmann (2003) and Pendry, Schurig and Smith (2006) proposed invisibility cloaks by transformation optics. Kirsch and Grinberg (2008) set out the factorization method. Kuchment (2016) surveyed the spectral theory of periodic operators. Ammari and coworkers built a theory of subwavelength resonators for metamaterials. Many questions on band gaps for general periodic media are open.

**Sources.** Colton and Kress, *Inverse Acoustic and Electromagnetic Scattering Theory* (4th edition, 2019); Monk, *Finite Element Methods for Maxwell's Equations* (2003); Kuchment, "An overview of periodic elliptic operators" (*Bull. AMS*, 2016); Joannopoulos, Johnson, Winn and Meade, *Photonic Crystals: Molding the Flow of Light* (2nd edition, 2008).

**Mathlib.** `Mathlib/Analysis/Fourier`; little support.

### C43 Celestial Mechanics

```yaml
code: C43
title: Celestial Mechanics
slug: celestial-mechanics
level: research
prereqs: [C20, G16]
pages: 400
msc: [70F, 70H, 37J, 85A]
status: planned
```

**Why read it.** The n-body problem is the oldest problem of dynamics and still has open questions about stability, collisions and chaos. This volume treats central configurations, periodic orbits, KAM theory for planets, instability and Arnold diffusion, and the dynamics of star systems.

**Milestone.** Arnold's theorem on the stability of planetary systems: for small masses, the planetary problem has a set of quasi-periodic motions of positive measure (completed by Féjoz 2004 and Chierchia and Pinzari 2011).

**Chapters.** 1 The n-body problem, its integrals and reduction; 2 The Kepler problem and regularization; 3 Central configurations and Smale's sixth problem; 4 Collisions and Sundman's theorem; 5 The restricted three-body problem; 6 Periodic orbits by variational methods: the figure eight; 7 KAM theory and planetary stability; 8 Nekhoroshev estimates; 9 Arnold diffusion; 10 Oscillatory motions and Chazy's classification; 11 Stellar dynamics and the Vlasov-Poisson system; 12 The long-term stability of the solar system.

**Recent research.** Hampton and Moeckel (2006) proved that four bodies have finitely many central configurations, and Albouy and Kaloshin (2012) proved it for five bodies in the plane with generic masses. Chenciner and Montgomery (2000) found the figure-eight orbit. Féjoz (2004) and Chierchia and Pinzari (2011) completed Arnold's planetary theorem. Bernard, Kaloshin and Zhang (2016) and Kaloshin and Zhang (2020) proved Arnold diffusion for generic perturbations of a priori unstable and convex systems. Guardia, Martín and Seara (2016) proved oscillatory motions in the restricted three-body problem for all mass ratios. Laskar and Gastineau (2009) computed that Mercury has a chance of about 1 percent of collision within 5 billion years. Lemou, Méhats and Raphaël (2012) proved orbital stability of galactic models.

**Sources.** Arnold, Kozlov and Neishtadt, *Mathematical Aspects of Classical and Celestial Mechanics* (3rd edition, 2006); Siegel and Moser, *Lectures on Celestial Mechanics* (1971); Meyer, Hall and Offin, *Introduction to Hamiltonian Dynamical Systems and the N-Body Problem* (2nd edition, 2009).

**Mathlib.** `Mathlib/Geometry/Manifold`, `Mathlib/LinearAlgebra/SymplecticGroup.lean`; little support.

### C44 Geophysical Fluid Dynamics

```yaml
code: C44
title: Geophysical Fluid Dynamics
slug: geophysical-fluid-dynamics
level: research
prereqs: [C20, N22]
pages: 400
msc: [86A, 76U, 35Q]
status: planned
```

**Why read it.** The atmosphere and the ocean are thin layers of fluid on a rotating sphere, and rotation and stratification give them dynamics of their own. This volume proves the main theorems on the equations of weather and climate models, on rotating and stratified flows, and on ocean waves.

**Milestone.** Global regularity of the three-dimensional primitive equations (Cao and Titi 2007).

**Chapters.** 1 The rotating planet; 2 The Boussinesq equations; 3 Geostrophy and the quasi-geostrophic equations; 4 Rossby waves, equatorial waves and topology; 5 The primitive equations; 6 Fast rotation and the Taylor-Proudman theorem; 7 The surface quasi-geostrophic equation; 8 Water waves; 9 Wind-driven ocean circulation: Stommel and Munk; 10 Convection and the Lorenz system; 11 Data assimilation; 12 Stochastic climate models after Hasselmann.

**Recent research.** Cao and Titi (2007) proved global regularity of the primitive equations, while Renardy (2009) and Han-Kwan and Nguyen (2016) proved ill-posedness of the inviscid hydrostatic equations. Babin, Mahalov and Nicolaenko proved global regularity for fast rotation. Kiselev, Nazarov and Volberg (2007) and Caffarelli and Vasseur (2010) proved global regularity of the critical SQG equation, and Buckmaster, Shkoller and Vicol (2019) proved non-uniqueness of weak solutions. Wu (2009, 2011), Germain, Masmoudi and Shatah (2012) and Ionescu and Pusateri (2015) proved long-time existence for water waves, and Castro, Córdoba, Fefferman, Gancedo and Gómez-Serrano (2013) proved splash singularities. Azouani, Olson and Titi (2014) gave continuous data assimilation. Delplace, Marston and Venaille (2017) explained equatorial waves by topology. Global regularity for large data in the inviscid SQG equation is open.

**Sources.** Vallis, *Atmospheric and Oceanic Fluid Dynamics* (2nd edition, 2017); Majda, *Introduction to PDEs and Waves for the Atmosphere and Ocean* (2003); Pedlosky, *Geophysical Fluid Dynamics* (2nd edition, 1987); Lannes, *The Water Waves Problem* (2013).

**Mathlib.** Little support.

## Coverage

| MSC2020 class | Graduate volumes | Research volumes |
| --- | --- | --- |
| 65 Numerical analysis | C10, C13, C17 | C25, C26, C27, C28, C31 |
| 68 Computer science (68T, 68U, 68P; 68Q, 68R and 68W are on shelf D, 68N on shelf F) | C12 | C28, C29, C30, C37 |
| 70 Mechanics of particles and systems | C20 | C43 |
| 74 Mechanics of deformable solids | C18 | C41 |
| 76 Fluid mechanics | C18, C20 | C44; also N30 and N31 |
| 78 Optics, electromagnetic theory | C18 | C42 |
| 80 Classical thermodynamics, heat transfer | C18 | C41 |
| 81 Quantum theory | C14 | C16, C38, C39 |
| 82 Statistical mechanics, structure of matter | C19 | C39; also N31 |
| 83 Relativity and gravitational theory | C15 | C40 |
| 85 Astronomy and astrophysics | C20 | C43 |
| 86 Geophysics | C20 | C44 |
| 90 Operations research, mathematical programming | C7, C17 | C31, C32, C33, C37 |
| 91 Game theory, economics, finance | C21, C22 | C34, C35; also N35 |
| 92 Biology and other natural sciences | C23 | C36 |
| 93 Systems theory, control | C24 | C37 |

## Changes from the first roadmap

- C2 Algorithms and C11 Computational Complexity leave shelf C. They are on shelf D as D12 Algorithms and D14 Computational Complexity, because shelf D holds 68Q, 68R and 68W. The codes C2 and C11 are not used again.
- Levels: C1 becomes undergraduate year 2. C3, C4 and C5 become year 3. C6, C8 and C9 become year 4, because their prerequisites N8, G4 and T4 may sit in year 3 or 4. C7 moves up from level 3 to graduate, because it now needs D12 and the polyhedral theory of C4. C10 and C12 to C15 become graduate, and C16 becomes research.
- Prerequisites: C5 adds C4 (regression and the lasso need convex optimization). C7 replaces C2 with D12. C8 changes [N9, G4] to [N4, G4], because its continuum mechanics chapter moves to C18. C9 changes [C2, T4] to [T4, P1]. C12 drops C4, which C5 now implies. C16 changes C14 to C19, which implies C14 and adds Gibbs measures and the Gaussian free field.
- C6 Signal Processing: P1 and C4 are new prerequisites ([57_c6.md](../57_c6.md)), because the milestone needs the random matrices and tail bounds of P1 and the convex duality and proximal methods of C4.
- Chapters: the continuum mechanics chapter of C8 moves to C18. The chapters on randomized methods and matrix functions leave C3; randomized methods get their own volume C26. The quantum information chapter of C14 moves to C38.
- New graduate volumes give each MSC class a graduate home: C17 Convex Analysis (90, 65K), C18 Continuum Mechanics and Fields (74, 76, 78, 80), C19 Statistical Mechanics (82), C20 Mathematics of the Earth and the Sky (70F, 85, 86), C21 Game Theory (91A, 91B), C22 Mathematical Finance (91G), C23 Mathematical Biology (92), C24 Control Theory (93).
- New research volumes C25 to C44 give each class at least one research volume: C25 to C28 and C31 for 65; C28 to C30 and C37 for 68; C31 to C33 for 90; C34 and C35 for 91; C36 for 92; C37 for 93; C16, C38 and C39 for 81; C39 for 82; C40 for 83; C41 for 74 and 80; C42 for 78; C43 for 70 and 85; C44 for 76 and 86.
- Not added, because shelf N has them: kinetic theory (N31), mean field games (N35) and the Euler and Navier-Stokes equations (N30). The coverage table lists them for classes 76, 82 and 91. C42 leaves the Calderón problem to N40 Inverse Problems.
