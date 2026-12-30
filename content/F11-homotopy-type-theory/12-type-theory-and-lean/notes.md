---
title: Notes
---

## History

Hofmann and Streicher built the groupoid model in the 1990s, and it shows that the rules of type theory do not prove axiom K [@hofmann1998]. Voevodsky found the model in simplicial sets, where a universe is univalent. Kapulkin and Lumsdaine wrote it out in full [@kapulkin2021]. So the rule of @sec:hlea-sets is a choice of Lean, and the rules of this book leave it open.

Lean itself took both sides. Its second version had a mode for homotopy type theory, with a kernel that had no proof irrelevant universe, and a large library was written in it [@vandoornvonraumerbuchholtz2017]. In Lean 3 and Lean 4 proof irrelevance is part of the kernel. The libraries that came after must check each proof for the forbidden elimination [@hott3lean2020; @groundzero2026].

The nerve and the horns are older than type theory and belong to the homotopy theory of simplicial sets. The form of @thm:hlea-nerve-kan with exactly one filler has a converse, which @exr:hlea-segal proves in low dimensions: a simplicial set with exactly one filler for these horns carries a groupoid.

## Where it goes

The planned book F23 proves what this chapter states about models: the simplicial model, models of higher inductive types, and cubical type theory. The planned book G10 treats the homotopy theory of spaces with the classical tools that Mathlib is now collecting. F10 Topos Theory studies categories that behave like the category of sets, one level below the $\infty$-toposes of @sec:hlea-known.

For work with a computer, a library with a kernel for this type theory is the best start. The three systems of @sec:hlea-known have libraries that follow the order of the subject, and many theorems of this volume can be found there under similar names.

## Other books

[@hottbook2013] uses the word "set" as this chapter does, and its Section 7.2 proves the theorem of Hedberg. [@rijke2025] builds the same type theory slowly, with many exercises, and agda-unimath has much of this material in a form that a computer checks [@agdaunimath2026]. For the kernel of Lean and its proof irrelevance, see the chapter on the kernel in F7 Type Theory.
