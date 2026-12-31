---
title: Summary
---

- A vector bundle over a space is a family of vector spaces with local trivializations (@def:clsp-bundle). Continuous functors of vector spaces give sums, products, duals and the other constructions on bundles (@prop:clsp-functors). Over a paracompact Hausdorff space each bundle has a metric (@prop:clsp-metric), and over a compact Hausdorff space each bundle is a subbundle of a trivial one (@prop:clsp-complement).
- A base is a paracompact Hausdorff space that is homotopy equivalent to a CW complex (@def:clsp-base). Each CW complex is a base (@prop:clsp-cw-paracompact), and so is each manifold (@prop:clsp-bases).
- A bundle over $X \times I$ is the pullback of its restriction to $X \times \{ 0 \}$ (@thm:clsp-homotopy). So homotopic maps pull a bundle back to isomorphic bundles, and each bundle over a contractible base is trivial (@cor:clsp-homotopy-equivalence).
- The Grassmannian $\operatorname{Gr}_k(\mathbb{F}^N)$ is compact, and the tautological bundle $\gamma_k$ is a bundle over it and over $\operatorname{Gr}_k(\mathbb{F}^\infty)$ (@prop:clsp-tautological). The Schubert cells make both spaces CW complexes (@thm:clsp-schubert). The cells of dimension $dr$ are counted by partitions of $r$ (@cor:clsp-cell-count).
- For $X$ paracompact Hausdorff, $[f] \mapsto f^* \gamma_k$ is a bijection from $[X, \operatorname{Gr}_k(\mathbb{F}^\infty)]$ onto $\operatorname{Vect}_k(X)$ (@thm:clsp-classification). For compact $X$ a finite $N$ is enough (@cor:clsp-compact). Characteristic classes are the cohomology classes of $\operatorname{Gr}_k$ (@prop:clsp-classes-yoneda).
- The complex bundles of rank $k$ over $S^n$ are the classes $[S^{n-1}, \mathrm{U}(k)]$ of clutching maps, and the oriented real ones are $[S^{n-1}, SO(k)]$ (@thm:clsp-clutching). Over $S^2$ the complex bundles have a number in $\mathbb{Z}$, and $TS^2$ has the number $2$ (@prop:clsp-over-s2).
- A fibre bundle is a Serre fibration (@lem:clsp-lifting-cubes), and a fibration has a long exact sequence of homotopy groups (@thm:clsp-homotopy-sequence). Each map is a fibration up to homotopy (@prop:clsp-path-fibration).
- The groups $\pi_i(\mathrm{O}(k))$ and $\pi_i(\mathrm{U}(k))$ do not change with $k$ in a stable range (@prop:clsp-stable-groups). A bundle of large rank over a CW complex of small dimension splits off a trivial line (@prop:clsp-stable-range).
- The frames $V_k(\mathbb{F}^\infty)$ form a contractible bundle over $\operatorname{Gr}_k$, so $\pi_i(\operatorname{Gr}_k) \cong \pi_{i-1}(G(k))$ (@prop:clsp-frames). The Grassmannians are the classifying spaces $BO(k)$, $BSO(k)$ and $BU(k)$ (@def:clsp-classifying-space). Stated: each topological group has a classifying space (@prop:clsp-milnor).
- Each bundle over a compact manifold is isomorphic to a smooth bundle, and isomorphic smooth bundles are smoothly isomorphic (@prop:clsp-smooth).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{Gr}_k(\mathbb{F}^N)$ | the Grassmannian of the planes of dimension $k$ in $\mathbb{F}^N$, also for $N = \infty$ | @sec:clsp-grassmannians |
| $\gamma_k$ | the tautological bundle over $\operatorname{Gr}_k(\mathbb{F}^N)$ | @sec:clsp-grassmannians |
| $e(\sigma)$ | the Schubert cell of the planes with the symbol $\sigma$ | @sec:clsp-grassmannians |
| $\widetilde{\operatorname{Gr}}_k$ | the Grassmannian of the oriented planes of dimension $k$ in $\mathbb{R}^\infty$ | @sec:clsp-grassmannians |
| $\operatorname{Vect}_k(X)$ | the set of the isomorphism classes of the bundles of rank $k$ over $X$ | @sec:clsp-homotopy |
| $E_f$ | the bundle over $S^n$ with the clutching map $f$ | @sec:clsp-clutching |
| $\pi_n(X, x_0)$ | the homotopy group of a space $X$ at the point $x_0$ | @sec:clsp-homotopy-groups |
| $\Omega Y$ | the space of the loops in $Y$ at a point | @sec:clsp-homotopy-groups |
| $V_k(\mathbb{F}^\infty)$ | the space of the orthonormal lists of $k$ vectors in $\mathbb{F}^\infty$ | @sec:clsp-classifying-spaces |
| $BO(k)$, $BSO(k)$, $BU(k)$ | the classifying spaces $\operatorname{Gr}_k(\mathbb{R}^\infty)$, $\widetilde{\operatorname{Gr}}_k$ and $\operatorname{Gr}_k(\mathbb{C}^\infty)$ | @sec:clsp-classifying-spaces |
