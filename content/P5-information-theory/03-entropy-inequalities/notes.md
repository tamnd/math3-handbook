---
title: Notes
---

## History

Lynn Loomis and Hassler Whitney proved in 1949 the inequality between a body and its shadows [@loomiswhitney1949]. Te Sun Han studied in 1978 the entropies of all subsets of a list of variables, and the averages in @sec:shea-han come from him [@han1978]. The inequality of James Shearer appeared in 1986 in a paper with Fan Chung, Ronald Graham and Peter Frankl, about sets and graphs with large intersections [@chung1986]. @exr:shea-triangle-families is from there.

Ehud Friedgut and Jeff Kahn found in 1998 the largest number of copies of a graph in a graph with $m$ edges, up to a constant factor [@friedgutkahn1998]. Noga Alon had done this in 1981 by another way [@galvin2014, Section 4], and the new proof covers sets with more than two elements. Kahn's bound for independent sets is from 2001 [@kahn2001], and Zhao's theorem for all regular graphs from 2010 [@zhao2010].

Lev Brègman proved his theorem in 1973, as Henryk Minc had conjectured in 1963. Jaikumar Radhakrishnan gave the proof with entropy in 1997 [@radhakrishnan1997].

Imre Ruzsa compared sums of sets with entropies in 2009 [@ruzsa2009], and Terence Tao developed a theory of sums for entropy in 2010 [@tao2010]. Ruzsa proved the inequality in @exr:shea-three-sums, and with Katalin Gyarmati and Máté Matolcsi he extended it to sums of more sets [@gyarmati2010]. Timothy Gowers, Ben Green, Freddie Manners and Terence Tao proved Marton's conjecture for bits in this language [@gowers2025].

Zhen Zhang and Raymond Yeung published in 1998 the first inequality for four variables that does not follow from Shannon's [@zhangyeung1998]. Many more are known now [@dougherty2011].

## Where it goes

D8 will take the entropy of sums further. D4 needs many colorings with nearly the same sums, and D7 bounds families of sets with the entropy of a union. In computer science the bound of @thm:shea-friedgut-kahn, with a table for each edge, limits the size of a join of tables, as in @ex:shea-tables. In this volume the next chapters return to files and channels. Chapter 10 has inequalities for sums of variables with densities.

## Other books

Yury Polyanskiy and Yihong Wu treat Han's and Shearer's inequalities with their uses in combinatorics [@polyanskiywu2025, Chapter 1]. Thomas Cover and Joy Thomas have the averages over subsets in a chapter on inequalities [@coverthomas2006, Chapter 17]. The lectures of David Galvin are about entropy and counting only, and they prove the lower bound of Friedgut and Kahn and the theorem of Brègman [@galvin2014]. Noga Alon and Joel Spencer place the method next to other uses of chance in combinatorics [@alon2016].

## Lean

Mathlib has homomorphisms and labeled copies of simple graphs, regular graphs, and the permanent of a matrix [@mathlib2026]. The inequalities of Han and Shearer, the bounds of Kahn and Brègman, and the entropy of sums were not found there. @exr:shea-lean-projections proves the case of three projections without entropy.
