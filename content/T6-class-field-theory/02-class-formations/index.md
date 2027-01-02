---
title: Cup products and class formations
---

Let $L/K$ be a finite Galois extension with the group $G$. Class field theory describes the abelianized group $G^{\mathrm{ab}}$ by a quotient $C_K/N_{L/K}C_L$ of a module of the base field. For a local field the module is the multiplicative group, and for a number field it is the group of idele classes. This chapter proves the part of the theory that is pure group theory. It is the same for local and for global fields.

The tool is the cup product on the Tate groups of Chapter 1, in all degrees. Tate's theorem says this. Let $H^1(H, C) = 0$, and let $H^2(H, C)$ be cyclic of order $\lvert H \rvert$ for each subgroup $H$, with a compatible generator $u$. Then the cup product with $u$ is an isomorphism from $\widehat{H}^q(G, \mathbb{Z})$ to $\widehat{H}^{q+2}(G, C)$. In degree $-2$ this is an isomorphism $G^{\mathrm{ab}} \cong C^G/N_GC$.

A class formation collects these data for all layers of a profinite group at once. Its reciprocity maps are compatible with projections, norms, transfers and conjugation. Its norm groups see only the largest abelian subextension. The finite fields, with $G = \widehat{\mathbb{Z}}$ and $C = \mathbb{Z}$, are the model, and every sign of the chapter is tested on them.

::: figure fig:clfm-formation {fig=t6-clfm-formation width=0.8}
The fields $K_m$ of the class formation $(\widehat{\mathbb{Z}}, \mathbb{Z})$ for the divisors $m$ of $12$. A line joins $K_m$ to $K_{mp}$ for a prime $p$, and carries the degree $p$. Beside each field $K_m$ stands the group $H^2(K_{12}/K_m)$, which is cyclic of order $12/m$, and the invariant $m/12$ of its fundamental class.
:::

## Goals

After this chapter you can:

- compute cup products of Tate groups in low degrees with explicit cocycles, and use their rules: naturality, the signs with connecting maps, associativity, graded commutativity, restriction and corestriction;
- state and prove Tate's theorem with the splitting module $C(u)$, and derive $G^{\mathrm{ab}} \cong C^G/N_GC$ from it;
- check the axioms of a class formation, and find its fundamental classes and its invariants in a tower of fields;
- define the reciprocity map of a normal layer, prove that it is an isomorphism, and compute it with characters;
- use the four rules for the reciprocity map and the norm limitation theorem to find norm groups.

## Prerequisites

You need Chapter 1. This means the Tate groups in all degrees (@def:tcoh-tate, @prop:tcoh-agree) and the long exact sequence (@thm:tcoh-long-exact). It also means dimension shifting with induced modules (@prop:tcoh-shift, @prop:tcoh-induced-trivial), and restriction, corestriction and the transfer (@prop:tcoh-cor-res, @thm:tcoh-transfer). Section 2.3 uses the periodicity of cyclic groups (@thm:tcoh-periodic) and the criterion @thm:tcoh-vanishing.

From A10 you need the cup product in degrees $0$ and up (@def:grco-cup), the bar resolution (@thm:grco-bar), the first homology group (@prop:grco-h1-homology) and the characters of a finite group (@eq:grco-characters). Section 2.4 uses discrete modules over a profinite group (@def:grco-discrete) and the Galois correspondence for infinite extensions (@thm:igal-fundamental).

We keep the conventions of Chapter 1. A module $C$ is written additively, even when it is a multiplicative group of a field. The group $\widehat{H}^{-2}(G, \mathbb{Z})$ is $G^{\mathrm{ab}}$ through the map that sends $g - 1$ to $g$, as in @prop:grco-h1-homology.
