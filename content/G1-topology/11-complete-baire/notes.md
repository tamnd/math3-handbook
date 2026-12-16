---
title: Notes
---

## History

René Baire proved the category theorem in $\mathbb{R}^n$ in his thesis of 1899, and used it to show that a pointwise limit of continuous functions is continuous at the points of a dense set [@baire1899]. In 1924 Paul Alexandroff showed that a $G_\delta$ subset of a complete separable metric space is homeomorphic to a complete metric space [@alexandroff1924cr]. Felix Hausdorff proved the same result in the same year with no separability, by a metric of the kind used in @thm:cplt-open-subset [@hausdorff1924].

André Weil defined uniform spaces in a booklet of 1937 [@weil1937]. Before it, Cauchy sequences, uniform continuity and completeness had sense only with a metric. The name "Polish space" honours the Polish topologists of the 1920s and 1930s, among them Wacław Sierpiński and Kazimierz Kuratowski. Lech Maligranda and Małgorzata Terepeta trace it to Roger Godement of the Bourbaki group in 1949, and its first use in print to Bourbaki's *Topologie générale* in 1958 [@maligranda2024].

## Where it goes

Descriptive set theory studies the Borel and analytic subsets of Polish spaces, and @thm:cplt-polish-image is its first tool: a question about all Polish spaces often reduces to a question about $\mathcal{N}$ and its tree [@kechris1995]. Probability theory works with measures on Polish spaces, where conditional distributions behave well. In functional analysis the Baire theorem gives the open mapping theorem and the closed graph theorem for Banach spaces, which are complete metric spaces. The uniform structure of a topological group gives its completion; in this way the $p$-adic numbers complete $\mathbb{Q}$ for a uniform structure that is not the usual one. Chapter 12 uses uniform convergence on compact sets, which is the convergence of a uniform structure on a space of functions.

## Other books

Munkres treats complete metric spaces and the Baire theorem in Chapters 7 and 8 [@munkres2000]. Engelking treats completely metrizable spaces in Section 4.3 and uniform spaces in Chapter 8 [@engelking1989]. Kechris starts his book on descriptive set theory with Polish spaces, the space $\mathcal{N}$ and the theorems of Section 3 [@kechris1995]. In Mathlib the uniform structure is the class `UniformSpace`, its filter of entourages is `uniformity`, a Cauchy filter is `Cauchy` and completeness is `CompleteSpace`. So a complete metric space in Mathlib is complete for its uniform structure. Polish spaces are `PolishSpace`, Baire spaces are `BaireSpace`, the theorem of Section 4 is `BaireSpace.of_t2Space_locallyCompactSpace`, and @thm:cplt-polish-image is `PolishSpace.exists_nat_nat_continuous_surjective` [@mathlib2026].
