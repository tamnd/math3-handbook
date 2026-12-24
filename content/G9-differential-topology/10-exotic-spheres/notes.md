---
title: Notes
---

## History

Milnor did not look for exotic spheres. In the 1950s he studied closed manifolds of dimension $2n$ whose homotopy groups vanish below the middle dimension. The simplest case in dimension $8$ is a 4-sphere with one 8-cell. To build examples he took disc bundles over $S^4$ whose boundary has the homology of $S^7$, and tried to close them with a disc. The signature theorem of Thom and Hirzebruch gave a contradiction. So the boundary could not be $S^7$ as a smooth manifold, and he found the function with two critical points that shows that it is $S^7$ as a topological space. The paper has seven pages [@milnor1956].

In a preprint of 1959 Milnor built a homotopy sphere by plumbing and one more handle, from an even matrix of rank $8$ with determinant $1$. The simpler construction with the graph $E_8$ was suggested by Hirzebruch. In the same year Milnor's paper on differentiable structures on spheres appeared [@milnor1959]. Kervaire found in 1960 a closed topological manifold of dimension $10$ that has no smooth structure at all [@kervaire1960]. Eells and Kuiper gave the finer invariant in 1962 [@eellskuiper1962], and Kervaire and Milnor wrote the paper on the groups $\Theta_n$ in 1963 [@kervairemilnor1963]. In 1966 Brieskorn connected the subject with singular points of complex hypersurfaces [@brieskorn1966].

The groups $\Theta_n$ depend on the stable homotopy groups of spheres, and these are still being computed. Hill, Hopkins and Ravenel settled Kervaire's question in all dimensions except $126$ [@hillhopkinsravenel2016]. Wang and Xu found that $61$ is the last odd dimension with only one smooth sphere [@wangxu2017]. Isaksen, Wang and Xu extended the tables to dimension $90$, with small gaps [@isaksenwangxu2023]. In dimension $4$ the question is open. A preprint of December 2026, which has not been refereed, claims that there are exotic 4-spheres [@openai2026k].

## Where it goes

G11 constructs Pontryagin classes and proves the signature theorem, and with it the box in @sec:exot-invariant becomes complete. Curvature gives the next questions. The sphere of Gromoll and Meyer has a metric of nonnegative curvature [@gromollmeyer1974], and one can ask which exotic spheres have metrics of positive curvature.

Mathlib [@mathlib2026] has smooth manifolds and vector bundles, but no characteristic classes and no signature of a manifold. It states the existence of an exotic 7-sphere as a wanted theorem, without a proof. It has the matrix $E_8$ with its determinant, as the Cartan matrix of a Lie algebra. @exr:exot-lean-values uses it.

## Other books

Milnor's paper [@milnor1956] is short and readable after this chapter. For the characteristic classes read Milnor and Stasheff [@milnorstasheff1974]: Section 15 has the Pontryagin classes, Section 19 the signature theorem, and Section 20 discusses exotic spheres. Kosinski [@kosinski1993, Chapters 6 and 10] treats plumbing and the groups $\Theta_n$ with handles. Crowley and Escher [@crowleyescher2003] classify all 3-sphere bundles over $S^4$.
