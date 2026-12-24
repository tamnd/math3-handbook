---
title: Summary
---

- A map $f \colon X \to Y$ is continuous when the preimage of each open set is open (@def:tmap-continuous). This holds exactly when the preimage of each closed set is closed, when $f$ is continuous at each point, and when the preimage of each member of a basis is open (@thm:tmap-equivalent-forms). For metric spaces it is the continuity of N3.
- Constants, the identity and composites of continuous maps are continuous (@prop:tmap-composition), and so are restrictions. Maps that are continuous on the sets of a finite closed cover or of an open cover, and agree where the sets meet, paste to a continuous map (@thm:tmap-pasting). It is enough to test a subbasis (@prop:tmap-subbasis-test).
- A homeomorphism is a continuous bijection with a continuous inverse, and $X \cong Y$ means that one exists (@def:tmap-homeomorphism). The interval $(0, 1)$ is homeomorphic to $\mathbb{R}$, and so is the circle without a point, by stereographic projection (@prop:tmap-stereographic). The map that wraps $[0, 1)$ round the circle is a continuous bijection and not a homeomorphism (@ex:tmap-wrap). An embedding is a homeomorphism onto its image (@def:tmap-embedding).
- Open maps send open sets to open sets, and closed maps send closed sets to closed sets (@def:tmap-open-map, @def:tmap-closed-map). A continuous bijection is a homeomorphism exactly when it is open, and exactly when it is closed (@prop:tmap-open-bijection). The projection of the plane onto a line is open and not closed (@ex:tmap-projection).
- The initial topology of maps $f_i \colon X \to Y_i$ is the coarsest one that makes them continuous, and a map into it is continuous when its composites with the $f_i$ are (@thm:tmap-initial-universal). The final topology of maps $g_i \colon X_i \to Y$ is the finest one, and a map out of it is continuous when its composites with the $g_i$ are (@thm:tmap-final-universal).
- Continuous maps keep limits of sequences (@prop:tmap-sequential). The identity from the cocountable line to the discrete line keeps them and is not continuous (@ex:tmap-cocountable).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $X \cong Y$ | the spaces $X$ and $Y$ are homeomorphic | @sec:tmap-homeomorphisms |
| $f^{-1}(V)$ | the preimage of $V$ under $f$, the points that $f$ maps into $V$ | @sec:tmap-continuity |
