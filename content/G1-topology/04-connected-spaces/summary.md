---
title: Summary
---

- A space is connected when no two disjoint nonempty open sets separate it (@def:tcon-connected). Equivalently, its only clopen sets are $\varnothing$ and the space, and each continuous map to $\{ 0, 1 \}$ is constant (@prop:tcon-clopen).
- Continuous maps send connected sets to connected sets (@thm:tcon-image). Connected sets with a common point or in a chain have a connected union (@thm:tcon-union), and each set between a connected set and its closure is connected (@thm:tcon-closure). Quotients of connected spaces are connected.
- Each product of connected spaces is connected in the product topology (@thm:tcon-products). The space $\mathbb{R}^\omega$ in the box topology is not connected (@prop:tcon-box).
- Components are the largest connected sets (@def:tcon-component). They are closed and partition the space (@prop:tcon-components-partition). Quasi-components are intersections of clopen sets (@def:tcon-quasi-component), and each component lies in a quasi-component, sometimes as a proper subset (@prop:tcon-quasi).
- A path-connected space is connected (@def:tcon-path-connected, @thm:tcon-paths). The path components are the classes of the relation "a path joins $x$ to $y$" (@def:tcon-path-component). The comb space is path-connected, and the deleted comb space is connected and not path-connected (@prop:tcon-comb).
- Local connectedness and local path-connectedness ask for small connected open sets about each point (@def:tcon-locally-connected, @def:tcon-locally-path-connected). In such a space the components of open sets are open, and in a locally path-connected space they agree with the path components (@thm:tcon-open-path-connected).
- Cut points and the components that remain after we remove points tell spaces apart. No nonempty open set of $\mathbb{R}$ is homeomorphic to an open set of $\mathbb{R}^n$ with $n \ge 2$ (@prop:tcon-r-r2).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $C(x)$ | the component of $x$ | @sec:tcon-components |
| $Q(x)$ | the quasi-component of $x$ | @sec:tcon-components |
| $x \simeq y$ | a path joins $x$ to $y$ | @sec:tcon-paths |
