---
title: Summary
---

- $X \times_S Y$ is the scheme whose points with values in $T$ are the pairs that agree over $S$ (@def:fpr-fibre-product).
- It exists for all morphisms. For affine schemes it is $\operatorname{Spec}(A \otimes_R B)$, and in general it is glued from such pieces (@thm:fpr-existence).
- The points over a pair $(x, y)$ are the points of $\operatorname{Spec}(\kappa(x) \otimes_{\kappa(s)} \kappa(y))$. There is at least one, there can be many, and the ring can have nilpotent elements (@prop:fpr-points).
- The fibre $X_s$ is the base change to $\operatorname{Spec}\kappa(s)$, and its points are those of $f^{-1}(s)$ (@def:fpr-fibre).
- Base change covers the reduction modulo $p$ and the extension of the field (@def:fpr-base-change). A morphism to $X_{S'}$ over $S'$ is a morphism to $X$ over $S$.
- The closed subschemes of $\operatorname{Spec} A$ are the $\operatorname{Spec} A/I$ (@thm:fpr-closed-affine). Immersions are kept under composition and base change (@prop:fpr-immersions).
- The intersection of two closed subschemes is their fibre product, and it remembers a tangent.
- Each closed set has one reduced structure (@prop:fpr-reduced). The image of a quasi-compact morphism is a closed subscheme on the closure of the image (@prop:fpr-image).
- Irreducible over $\overline{k}$ means geometrically irreducible (@prop:fpr-geometric-test). Over a perfect field, reduced means geometrically reduced (@prop:fpr-perfect).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{Hom}_S(X, Y)$ | the set of the $S$-morphisms from $X$ to $Y$, for two schemes over $S$ | @sec:fpr-base |
| $X \times_S Y$ | the fibre product over $S$ | @sec:fpr-base |
| $\Delta_X$ | the diagonal $X \to X \times_S X$ | @sec:fpr-base |
| $\mathbb{A}^n_S$, $\mathbb{P}^n_S$ | affine and projective space over a scheme $S$ | @sec:fpr-existence |
| $X_s$ | the fibre over the point $s$ | @sec:fpr-points |
| $X_{S'}$, $X_A$ | the base change to $S'$ or to $\operatorname{Spec} A$ | @sec:fpr-base-change |
| $Z \cap Z'$ | the intersection of closed subschemes | @sec:fpr-immersions |
| $X_{\mathrm{red}}$ | the reduced structure on $X$ | @sec:fpr-reduced |
| $\overline{k}$ | an algebraic closure of $k$ | @sec:fpr-geometric |
