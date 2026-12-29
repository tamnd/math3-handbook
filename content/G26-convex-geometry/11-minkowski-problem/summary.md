---
title: Summary
---

- The surface area measure $S_K$ has the mass $S(K)$, gives $\operatorname{vol}(K) = \frac1n \int h_K \, dS_K$, has the centroid $0$, and gives the areas of the shadows of $K$ (@prop:mnkp-area-measure).
- Two bodies with interior points and the same measure are translates (@thm:mnkp-uniqueness). So symmetries of $S_K$ are symmetries of $K$, and $K$ has a centre exactly when $S_K$ is even (@cor:mnkp-symmetry).
- Distinct unit vectors that span the space and numbers $a_i > 0$ with $\sum a_i u_i = 0$ are the normals and the areas of the facets of one polytope, up to translation (@thm:mnkp-polytopes). The proof maximizes the volume $V(h)$, whose partial derivatives are the facet areas (@lem:mnkp-volume-derivative).
- A finite Borel measure is $S_K$ for a body $K$ with interior points exactly when its centroid is $0$ and it is not concentrated on a great subsphere (@thm:mnkp-general).
- The Blaschke sum has $S_{K \# L} = S_K + S_L$ (@def:mnkp-blaschke-sum), and $\operatorname{vol}^{(n-1)/n}$ is superadditive for it (@thm:mnkp-kneser-suss).
- Even polynomials are cosine transforms (@prop:mnkp-even-polynomials), and the cosine transform is injective on even measures (@thm:mnkp-cosine). The zonoids are the bodies whose support function is a linear function plus the transform of an even measure (@thm:mnkp-zonoid).
- The projection body $\Pi K$ has the shadow areas of $K$ as its support function on the sphere (@prop:mnkp-projection-body). Two bodies with interior points, with centres and with the same shadow areas are translates (@thm:mnkp-alexandrov).
- If $h_K$ is of class $C^2$ and $H_K(u)$ is positive definite, then $S_K$ has the density $1/\kappa$, the inverse Gauss curvature at the point with the normal $u$ (@prop:mnkp-gauss-curvature). A theorem of Cheng and Yau gives the regularity of the solution (@thm:mnkp-regularity, stated without proof).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $P(h)$ | the polytope $\{ x : \langle x, u_i \rangle \le h_i \}$ for given normals $u_i$ | @sec:mnkp-polytopes |
| $V(h)$ | the volume of $P(h)$ | @sec:mnkp-polytopes |
| $f_i(h)$ | the area of $P(h) \cap \{ x : \langle x, u_i \rangle = h_i \}$ | @sec:mnkp-polytopes |
| $K \# L$ | the Blaschke sum of $K$ and $L$ | @sec:mnkp-general |
| $C\mu$ | the cosine transform of a measure $\mu$ on $S^{n-1}$ | @sec:mnkp-cosine |
| $\Pi K$ | the projection body of $K$ | @sec:mnkp-projections |
| $\kappa(x)$ | the Gauss curvature of $\partial K$ at $x$ | @sec:mnkp-smooth |
| $S_p(K, \cdot)$ | the $L_p$ surface area measure, with the density $h_K^{1-p}$ with respect to $S_K$ | @sec:mnkp-smooth |
| $V_K$ | the cone-volume measure $\frac1n S_0(K, \cdot)$ | @sec:mnkp-smooth |
