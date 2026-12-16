---
title: Notes
---

## History

The word came before the concept. Henri Poincaré coined "homéomorphisme" in his paper Analysis situs of 1895 [@poincare1895], but his maps were required to have continuous derivatives, so they were closer to what we now call diffeomorphisms [@moore2007]. Maurice Fréchet defined continuity on his abstract spaces in his thesis of 1906 [@frechet1906], by sequences: a map is continuous when it keeps limits, which is the condition of @prop:tmap-sequential. In 1910 he called two sets homeomorphic when a bijection that is continuous in both directions joins them [@frechet1910], the first use of the modern concept beyond Euclidean space.

Felix Hausdorff defined continuity between topological spaces in his book of 1914 [@hausdorff1914]. His spaces were given by neighbourhoods, so his definition was continuity at a point in the form of @def:tmap-continuous-at. He then proved that a map is continuous at each point exactly when the preimage of each open set is open, and exactly when the preimage of each closed set is closed (@thm:tmap-equivalent-forms). He did not use the word homeomorphism in that book; it entered his second edition of 1927, with Fréchet's word "bicontinuous" [@moore2007]. @ex:tmap-cocountable shows why the form by sequences had to give way to the form by open sets.

## Where it goes

Chapter 3 builds subspaces, products and quotients as initial and final topologies, and proves that a continuous map into a product is a family of continuous maps into the factors. Chapters 4 and 5 prove that continuous maps keep connectedness and compactness, and that a continuous bijection from a compact space onto a Hausdorff space is a homeomorphism. Chapter 6 finds the spaces in which sequences decide continuity, and Chapter 8 replaces sequences by nets and filters, which decide it in each space. Chapter 12 puts a topology on the set of continuous maps between two spaces.

## Other books

[@munkres2000, Chapter 2] treats continuous maps, homeomorphisms and the pasting lemma at the level of this chapter. Mathlib states continuity as `Continuous`, with `continuous_def` for the form by open sets, `continuous_iff_isClosed` for closed sets and `continuous_iff_continuousAt` for continuity at each point. Homeomorphisms are `Homeomorph`, embeddings are `Topology.IsEmbedding`, and open and closed maps are `IsOpenMap` and `IsClosedMap`. The initial and final topologies of one map are `TopologicalSpace.induced` and `TopologicalSpace.coinduced`, and a family is handled by taking the infimum or the supremum of these over the maps [@mathlib2026].
