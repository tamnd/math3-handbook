---
title: "Modular and distributive lattices"
---

In the lattice of the subsets of a set, meets distribute over joins. In the lattice of the normal subgroups of a group they do not, but a weaker law holds: Dedekind's modular law. In the lattice of all subgroups of the dihedral group of order 8 even the modular law fails. Five subgroups show why, and @fig:mdi-opening shows them. This chapter proves that two lattices with five elements decide each law. Then it uses prime filters to show that each distributive lattice is a lattice of sets. Last, it describes the free distributive lattice by monotone Boolean functions.

::: figure fig:mdi-opening {fig=a14-mdi-opening width=0.83}
The ten subgroups of the dihedral group $D_8$, ordered by inclusion, with the trivial group at the bottom. The marked subgroups $1$, $\langle s \rangle$, $\langle s, r^2 \rangle$, $\langle rs \rangle$ and $D_8$ form a pentagon, and the modular law fails on them. The lines of the five paths that join them in the pentagon are in color.
:::

## Goals

After this chapter you can:

- prove that the normal subgroups of a group, the submodules of a module and the ideals of a ring form modular lattices;
- decide whether a finite lattice is modular or distributive by a search for the pentagon $N_5$ and the diamond $M_3$;
- prove the criteria of Dedekind and Birkhoff;
- use transposed intervals to prove that maximal chains in a modular lattice of finite length have one length;
- prove the prime ideal theorem for distributive lattices from Zorn's lemma, and represent each distributive lattice as a lattice of sets;
- compute the free distributive lattice on few generators as a lattice of monotone Boolean functions.

## Prerequisites

You need lattices, sublattices, homomorphisms, ideals and filters from Chapter 1 (@def:ltc-lattice, @def:ltc-sublattice, @def:ltc-homomorphism, @def:ltc-ideal), with the ideal lattice of @eq:ltc-ideal-join. The examples use [[normal-subgroup|normal subgroups]] (@def:hom-normal), the [[dihedral-group|dihedral group]] (@def:grp-dihedral), [[submodule|submodules]] (@def:modh-submodule) and ring [[ideal|ideals]] (@def:rng-ideal). @sec:mdi-prime-ideals uses Zorn's lemma (@thm:cho-zorn), and @sec:mdi-free-distributive uses [[boolean-function|Boolean functions]] (@def:bool-function).
