---
title: Summary
---

- A module $V$ of $L$ gives the trace form $\beta_V(x, y) = \operatorname{tr}(x_Vy_V)$, and the adjoint module gives the Killing form $\kappa$ (@def:kill-trace-form, @def:kill-killing-form). Trace forms are symmetric and invariant (@prop:kill-invariant). So the orthogonal space of an ideal is an ideal (@prop:kill-perp-ideal), and $\kappa_I$ is the restriction of $\kappa_L$ to an ideal $I$ (@prop:kill-ideal-restriction).
- $\kappa$ is $2n\operatorname{tr}(xy)$ on $\mathfrak{sl}_n$, $(n - 2)\operatorname{tr}(xy)$ on $\mathfrak{so}_n$ and $(2n + 2)\operatorname{tr}(xy)$ on $\mathfrak{sp}_{2n}$ (@prop:kill-sl-n, @prop:kill-classical).
- In characteristic $0$, $L$ is solvable exactly when $\kappa([L, L], L) = 0$ (@cor:kill-solvable-killing, @prop:kill-solvable-converse). The proof uses the trace lemma (@lem:kill-trace-lemma) and Engel's theorem.
- In characteristic $0$, $L \neq 0$ is semisimple exactly when $\kappa$ is nondegenerate (@thm:kill-cartan-semisimple).
- A semisimple algebra is the direct sum of its simple ideals (@thm:kill-simple-ideals). Its ideals are the sums of these, and $L = [L, L]$ (@cor:kill-ideals).
- Every derivation of a semisimple algebra is inner (@thm:kill-derivations-inner).
- Over $\mathbb{R}$ the signature of $\kappa$ is an invariant (@prop:kill-iso). It separates $\mathfrak{sl}_2(\mathbb{R})$ from $\mathfrak{so}_3$ (@cor:kill-real-forms).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\beta_V$ | the trace form of a module $V$ of a Lie algebra, $\operatorname{tr}(x_V y_V)$ | @sec:kill-trace-forms |
| $\kappa$ | the Killing form of a Lie algebra, $\operatorname{tr}(\operatorname{ad} x \operatorname{ad} y)$ | @sec:kill-trace-forms |
| $U^{\perp}$ | the orthogonal space of a subspace $U$ of a Lie algebra under a symmetric invariant form | @sec:kill-trace-forms |
| $\operatorname{rad} \kappa$ | the radical of the Killing form, the elements orthogonal to the whole Lie algebra | @sec:kill-trace-forms |
