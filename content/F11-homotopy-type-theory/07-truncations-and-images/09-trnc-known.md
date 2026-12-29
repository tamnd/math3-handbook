---
title: What is known
---

This section names results beyond the chapter and says where the volume uses the results of the chapter.

## Modalities and factorization systems

The $n$-truncations are examples of modalities. A modality assigns to each type $A$ a type $\bigcirc A$ with a unit $A \to \bigcirc A$, and the types with an equivalence as unit play the part of the $n$-types. Rijke, Shulman and Spitters develop factorization systems, reflective subuniverses and modalities in homotopy type theory [@rijkeshulmanspitters2020]. They construct them from a localization higher inductive type, and the factorization of @thm:trnc-image-factorization is one instance. The book treats the factorization at each $n$ and the general notion [@hottbook2013, Sections 7.6 and 7.7].

## Constructions of the truncations

This chapter takes $\lVert A \rVert_n$ as a rule for each $n$. Other constructions exist. The book builds $\lVert A \rVert_n$ as a higher inductive type with hubs and spokes, from maps out of spheres [@hottbook2013, Section 7.3]. Rijke builds the image of a map as a sequential colimit of its join powers, the join construction [@rijke2017]. The image of $A \to \mathbf{1}$ is $\lVert A \rVert$. The same paper builds set quotients and the $n$-truncations, and it proves a join connectivity theorem for maps, of the same kind as @thm:trnc-join-connectivity. Voevodsky gave a construction of $\lVert A \rVert$ by quantification over all propositions [@hottbook2013, Chapter 3, Notes]. It gives a type in the right universe only with a resizing rule such as @def:ntyp-resizing.

## Constant maps and split support

@prop:trnc-unique-choice takes data out of a truncation when the data are unique. Kraus, Escardó, Coquand and Altenkirch study a weaker hypothesis [@krausescardocoquandaltenkirch2017]. A map $f : X \to Y$ is weakly constant if $f(x) = f(y)$ for all $x, y : X$.

1. A type $X$ has a weakly constant map $X \to X$ exactly when it has a map $\lVert X \rVert \to X$ [@krausescardocoquandaltenkirch2017, Theorem 4.5]. The proof rests on their fixed point lemma: the fixed points of a weakly constant endomap form a proposition [@krausescardocoquandaltenkirch2017, Lemma 4.1]. @exr:trnc-weakly-constant asks for this proof.
2. A weakly constant map into a set factors through $\lVert X \rVert$ [@krausescardocoquandaltenkirch2017, Theorem 5.4]. For a target that is not a set, the authors cite a construction of Shulman: with univalence, not all weakly constant maps factor in this way [@krausescardocoquandaltenkirch2017, Section 5].

## Where the chapter goes

Chapter 8 defines the homotopy groups as $\pi_k(A, a) := \lVert \Omega^k(A, a) \rVert_0$. By @cor:trnc-loops this group is also $\Omega^k(\lVert A \rVert_k, \lvert a \rvert_k)$, a loop space of a truncation. Chapter 10 uses @lem:trnc-precompose for the wedge connectivity lemma and @cor:trnc-spheres for the spheres. The theorem of Freudenthal is a statement about the connectivity of one map, in the indexing of @def:trnc-connected. Brunerie proved $\pi_4(S^3) \simeq \mathbb{Z}/2$ in homotopy type theory [@brunerie2016], and his proof uses the truncations and connected maps of this chapter at many places.

::: check chk:trnc-known

1. Which factorization system does the work of Rijke, Shulman and Spitters produce as one instance?
2. Let $X$ be a type with a map $s : \lVert X \rVert \to X$. Give a weakly constant map $X \to X$.
3. Why is the homotopy group $\pi_k(A, a)$ a set?
:::
