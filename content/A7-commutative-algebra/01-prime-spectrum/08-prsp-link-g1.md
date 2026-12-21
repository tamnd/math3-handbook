---
title: "Link: topological spaces"
---

Sections 1.3 to 1.6 defined a few words about topologies in place. A reader who knows G1 can place spectra among the spaces of that book. Beyond $T_0$, spectra are unlike the metric spaces of analysis in most separation properties. The later chapters do not depend on this section.

## Spectra among topological spaces {#sec:prsp-link-g1-spaces link=G1}

G1 defines a [[topological-space|topological space]] by its open sets (@def:tsp-topology), and closed sets as their complements (@def:tsp-closed). Our three rules for closed sets are the same axioms after taking complements, and our closure is that of @def:tsp-closure. The sets $D(f)$ form a [[topology-basis|basis]] in the sense of @def:tsp-basis, by @eq:prsp-basic-meet. A ring map gives a [[top-continuous-map|continuous map]] of spectra by @prop:prsp-functorial.

G1 calls a space [[top-compact-space|compact]] when every open cover has a finite subcover, with no separation axiom (@def:tcpt-compact). In this sense @prop:prsp-quasi-compact says that $\operatorname{Spec} A$ is compact. Books on algebra often say quasi-compact, since Bourbaki keeps the word compact for Hausdorff spaces.

The separation axioms show how far a spectrum is from a metric space.

- $\operatorname{Spec} A$ is a [[t0-space|$T_0$ space]] (@def:sax-t0). If $\mathfrak{p} \ne \mathfrak{q}$, one of them is not inside the other, say $\mathfrak{p} \not\subseteq \mathfrak{q}$. Then $\mathfrak{q} \notin V(\mathfrak{p})$, so the open set $\operatorname{Spec} A \setminus V(\mathfrak{p})$ contains $\mathfrak{q}$ and not $\mathfrak{p}$.
- $\operatorname{Spec} A$ is a [[t1-space|$T_1$ space]] (@def:sax-t1) exactly when every point is closed, that is, when every prime is maximal, or equivalently $\dim A \le 0$. So $\operatorname{Spec}\mathbb{Z}$ is not $T_1$.
- $\operatorname{Spec} A$ is a [[hausdorff-space|Hausdorff space]] (@def:tcpt-hausdorff) exactly when every prime is maximal [@atiyahmacdonald1969, Chapter 3, Exercise 11]. In a Hausdorff space every irreducible subset is a single point, since two of its points would have disjoint open neighbourhoods. So $\operatorname{Spec}\mathbb{Z}$, which is irreducible and infinite, is far from Hausdorff.

By @prop:tcon-clopen, $X$ is a [[top-connected-space|connected space]] (@def:tcon-connected) exactly when $\emptyset$ and $X$ are its only sets that are both open and closed. This is the condition of @prop:prsp-idempotents. An irreducible space is connected, since a splitting into two disjoint nonempty closed sets is a union of two closed sets that differ from $X$. The converse fails: the two axes form a connected space that is not irreducible.

G1 has no word for irreducible spaces, since a Hausdorff irreducible space is a point. The [[cofinite-topology|cofinite topology]] on an infinite set is irreducible, and it is the topology of the closed points of $\operatorname{Spec}\mathbb{C}[x]$. The spectrum of $\mathbb{Z}_{(p)}$ in @exr:prsp-localization-image is the [[sierpinski-space|Sierpiński space]].

Which spaces are spectra? A spectrum is quasi-compact and $T_0$. Its quasi-compact open sets form a basis and are closed under finite intersections, and every irreducible closed set has a generic point. Hochster called a space with these properties a spectral space. In 1969 he proved that these properties are enough [@hochster1969]: a topological space is homeomorphic to $\operatorname{Spec} A$ for some ring $A$ exactly when it is a spectral space. We state it without proof. @exr:prsp-hochster asks for the easy direction. So every finite $T_0$ space, which is spectral, is a spectrum.
