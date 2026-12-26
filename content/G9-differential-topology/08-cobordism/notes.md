---
title: Notes
---

## History

Poincaré had the idea of a boundary as a relation in 1895. In *Analysis situs* some submanifolds of a manifold are homologous to zero if they are together the boundary of a submanifold of one dimension more [@poincare1895]. Homology as it is used now replaced the submanifolds by chains. Cobordism goes back to manifolds, and it leaves out the space around them.

Pontryagin used framed submanifolds to compute homotopy groups of spheres. His book on smooth manifolds treats the maps from $S^{n+1}$ and $S^{n+2}$ to $S^n$ in this way [@pontryagin1959]. The Hopf map is older: Hopf proved in 1931 with linking numbers that it is not homotopic to a constant map [@hopf1931]. Arf found his invariant in algebra, as the last number that one needs to classify quadratic forms over a field of characteristic $2$ [@arf1941].

Rokhlin showed in 1951 that each closed oriented 3-manifold is a boundary [@rohlin1951]. Three years later Thom reversed the direction of Pontryagin's construction [@thom1954]. He computed all groups $\mathfrak{N}_n$ and the groups $\Omega_n$ up to elements of finite order. Dold gave the generators in odd dimensions [@dold1956]. Wall found the elements of finite order in $\Omega_n$ and proved that characteristic numbers decide [@wall1960b]. Atiyah wrote down axioms for field theories in 1988, and in them cobordisms are the arrows [@atiyah1988].

## Where it goes

Chapter 9 looks at a special cobordism $W$ from $M$ to $M'$, in which the inclusions of both ends are homotopy equivalences. For simply connected manifolds of dimension at least $5$ it is a cylinder. Chapter 10 uses @thm:cobd-signature and @eq:cobd-l-genus to show that some spheres of dimension $7$ have another smooth structure.

G10 defines the homotopy groups in all dimensions and computes more of them. It gives $\pi_{n+1}(S^n)$ and $\pi_{n+2}(S^n)$ by other methods. The Thom spaces of @thm:cobd-thom form there the first example of a spectrum, whose homotopy groups are the values of a homology theory at a point. G11 constructs the Stiefel-Whitney classes and the Pontryagin classes, and it computes the cohomology of the Grassmannians. With both of them one can compute the cobordism rings (@thm:cobd-ring). G28 asks a finer question than ours: can we change a map between manifolds by surgeries to a homotopy equivalence? The signature is the first obstruction.

Mathlib [@mathlib2026] has the objects of a bordism theory: `SingularManifold` is a closed manifold with a map to a space. It has no cobordism relation, no groups $\mathfrak{N}_n$ and no Thom spaces. It also has the numbers of positive and of negative squares of a quadratic form, `sigPos` and `sigNeg`. The solution of @exr:cobd-lean proves the algebra in @lem:cobd-half.

## Other books

Milnor [@milnor1965, Section 7] proves the theorem of Pontryagin in a few pages, and he treats the case of points and the theorem of Hopf. Hirsch [@hirsch1976, Chapter 7] has the groups without and with orientation and the theorem of Thom. Kosinski [@kosinski1993, Chapter 9] treats framed manifolds and the construction of Pontryagin. Milnor and Stasheff [@milnorstasheff1974, Sections 4, 17 and 18] is the source for characteristic numbers and for the oriented ring.
