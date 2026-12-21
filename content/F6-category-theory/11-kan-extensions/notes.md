---
title: Notes
---

## History

Kan constructed the extensions that carry his name in his 1958 paper on adjoint functors, by limits over the categories that are now called comma categories, as in @sec:kan-pointwise [@kan1958]. The induced representations of Frobenius are older instances, and @sec:kan-induced gives their analogue for $G$-sets.

Gabriel and Ulmer studied Kan extensions and dense functors in their book on locally presentable categories [@gabrielulmer1971]. The density theorem of @sec:kan-density is one of their tools. Mac Lane gave the chapter on Kan extensions of his book the closing section "All concepts are Kan extensions", with the list of @sec:kan-adjoints [@maclane1998, Section X.7].

## Where it goes

Chapter 12 studies the presheaves and the sheaves on a topological space. The extension along the Yoneda embedding gives the geometric realization of a simplicial set. For the functor that sends $[n]$ to the chain $[n]$ as a category, the right adjoint of the extension is the nerve of a category, and G5 develops these simplicial methods. The volume A6 treats the tensor product of modules, which is a coend.

The package `kan` implements the algorithms of @sec:kan-compute, and its tests check the results of this chapter on small categories and groups.

## Mathlib

In Mathlib [@mathlib2026] a left Kan extension of `F` along `L` is a `Functor.LeftExtension`, and `Functor.IsLeftKanExtension` says that it is universal. The chosen extension is `Functor.leftKanExtension` with the unit `Functor.leftKanExtensionUnit`, and the duals are `Functor.RightExtension`, `Functor.IsRightKanExtension` and `Functor.rightKanExtension`. The functors `Functor.lan` and `Functor.ran` give @thm:kan-adjoint through `Functor.lanAdjunction` and `Functor.ranAdjunction`.

Comma categories over an object are `CostructuredArrow` and `StructuredArrow`. The pointwise extensions of @def:kan-pointwise are `Functor.LeftExtension.IsPointwiseLeftKanExtension` and `Functor.HasPointwiseLeftKanExtension`. The formula @eq:kan-pointwise is `Functor.leftKanExtensionObjIsoColimit`, and @prop:kan-preserve uses `Functor.PreservesLeftKanExtension`.

The density theorem is `Functor.Elements.isColimitYonedaCocone`, and `denseAtYoneda` states it with comma categories. The adjunction of @thm:kan-yoneda-extension is `Presheaf.restrictedULiftYonedaAdjunction`. Ends and coends are `Limits.end_` and `Limits.coend`, with `Limits.Wedge` and `Limits.Cowedge`. The nerve is `nerve`, and `nerveAdjunction` makes `nerveFunctor` a right adjoint.

## Other books

[@maclane1998, Chapter X] treats Kan extensions, coends, the pointwise formula and density. [@riehl2016, Chapter 6] proves the pointwise formula and lists the concepts that are Kan extensions, with many examples from topology.
