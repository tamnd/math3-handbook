---
title: What is known
---

This chapter added higher inductive types to the rules of Chapter 1 as schemes. Each scheme has a rule on points that holds by a judgement and a rule on paths that holds by a named path. This section states what other systems and models give. We cite these results. No proof of the chapter uses them.

**Cubical rules.** In cubical type theory a path is a map out of an abstract interval, and univalence and function extensionality are theorems [@cohen2018]. Coquand, Huber and Mörtberg extended it with spheres, the torus, suspensions, truncations and pushouts [@coquandhubermortberg2018]. In their system every constructor has a rule of computation that is a judgement, also the path constructors. So the path $\beta'_{S^1}(a, p)$ of @lem:hits-circle-rec becomes a judgement there, and many paths of this chapter become $\mathrm{refl}$. They also prove that the universes are closed under these types. Cubical Agda is a proof assistant that implements these rules [@vezzosimortbergabel2021].

**Models.** Coquand, Huber and Mörtberg give a constructive model of their system in a presheaf topos of cubical sets, with univalent universes closed under these types [@coquandhubermortberg2018]. Lumsdaine and Shulman built models of a wide class of higher inductive types, among them spheres, pushouts and truncations, in suitable model categories, simplicial sets among them [@lumsdaineshulman2020]. As @sec:mltt-axioms says, their type theory has no universes. In such a model of spaces the pushout of this chapter is read as the homotopy pushout, and the circle as the circle of topology.

**Topology.** @prop:htpy-suspension-sphere of Volume G5 proves that the suspension of the space $S^n$ is homeomorphic to $S^{n+1}$. In this chapter $S^{n+1} \simeq \Sigma S^n$ holds by definition for $n \ge 1$ and by @thm:hits-circle-suspension for $n = 0$. The two results have the same shape, but neither proof transfers to the other. A homeomorphism is a statement about points and open sets. An equivalence of types is a statement about maps and paths, and it holds in every model of the rules.

**Computations with spheres.** Brunerie used the types of this chapter, joins among them, to compute in type theory the group that topology writes $\pi_4(S^3)$. He found $\mathbb{Z}/2\mathbb{Z}$ [@brunerie2016]. His thesis proves the equivalence $S^1 * S^1 \simeq S^3$ of @cor:hits-join-circles and uses it for the total space of the Hopf fibration.

**What comes next.** This chapter cannot yet say that a type is connected, and it has no homotopy groups. Both need truncations, and Chapter 7 adds them. The simplest truncation has a path constructor between every two of its points. Chapter 8 proves $\Omega(S^1, \mathrm{base}) \simeq \mathbb{Z}$ with the encode-decode method. Its universal cover is a family over $S^1$ of the kind in @sec:hits-flattening, with the fiber $\mathbb{Z}$ and the successor along $\mathrm{loop}$.

::: check chk:hits-known

1. Which rule of @def:hits-circle changes from a path to a judgement in cubical type theory?
2. Why does @prop:htpy-suspension-sphere not prove @thm:hits-circle-suspension?
:::
