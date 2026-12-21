---
title: Notes
---

## History

Frobenius studied the double cosets of two subgroups in 1887 [@frobenius1887]. Clifford proved in 1937 that the restriction of an irreducible representation to a normal subgroup is a sum of conjugates with one multiplicity, which is @thm:mck-clifford [@clifford1937]. Mackey decomposed the restriction of an induced representation over double cosets in 1951, and gave the test @thm:mck-criterion [@mackey1951]. Jordan and Schur computed the characters of the linear groups of degree $2$ over finite fields in 1907 [@jordan1907; @schur1907]. Steinberg built the representation of degree $q^{n(n-1)/2}$ of the general linear group over a finite field from its action on flags of subspaces in 1951 [@steinberg1951]. His papers of 1956 and 1957 extended it to other groups.

## Where it goes

Chapter 7 uses the Mackey formula for a subgroup $H$ with $H \cap sHs^{-1} = 1$ for all $s \notin H$, and proves the theorem of Frobenius on such groups. Chapter 8 uses the Mackey formula for Young subgroups and Clifford theory for the restriction from $S_n$ to $A_n$. The method of Section 6.6, with tori, parabolic subgroups and cuspidal characters, is the start of the character theory of the finite groups of Lie type.

In Mathlib [@mathlib2026], the double coset $HaK$ is `DoubleCoset.doubleCoset a H K`, the set $H \backslash G / K$ is `DoubleCoset.Quotient`, and `DoubleCoset.iUnion_quotToDoubleCoset` says that the double cosets cover $G$. @exr:mck-lean-double-coset uses `DoubleCoset.mem_doubleCoset_self`. The Mackey formula, Clifford's theorem and the characters of $\mathrm{GL}_2$ over a finite field are not yet in Mathlib.

## Other books

[@serre1977, Sections 7.3, 7.4, 8.1 and 8.2] proves the Mackey formula, the criterion, the results of Clifford on normal subgroups and the little group method. [@fultonharris1991, Section 5.2] builds the table of $\mathrm{GL}_2$ over a finite field with all four families and their values. [@isaacs1976, Chapter 6] develops Clifford theory further. [@curtisreiner1962] proves Mackey's theorems on restriction and on tensor products for modules over any field.
