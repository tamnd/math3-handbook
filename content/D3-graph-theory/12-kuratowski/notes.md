---
title: Notes
---

## History

K. Kuratowski published his theorem in 1930 [@kuratowski1930], with a proof in the language of plane topology. K. Wagner gave the form with minors in 1937 [@wagner1937]. C. Thomassen proved in 1980 that a 3-connected graph other than $K_4$ has an edge whose contraction keeps it 3-connected, and he used it for a short proof [@thomassen1980]. In 1981 he gave three short proofs of the theorem [@thomassen1981], and Section 3 follows the one with contractions.

I. Fáry proved in 1948 that straight edges are enough [@fary1948]. W. T. Tutte found the barycentric drawing in 1963 [@tutte1963], in a paper called "How to draw a graph". G. Demoucron, Y. Malgrange and R. Pertuiset published their test in 1964 [@demoucron1964], and J. Hopcroft and R. Tarjan gave the first linear test in 1974 [@hopcroft1974]. The proof of @thm:kur-dmp is in [@bondymurty1976, Section 9.8].

The four color problem goes back to 1852. A. B. Kempe published a proof in 1879 [@kempe1879], and P. J. Heawood showed in 1890 that it has a gap [@heawood1890]. The same paper of Heawood proved the bound $H(g)$ for surfaces. P. Wernicke found his unavoidable set in 1904 [@wernicke1904], and G. D. Birkhoff started the study of reducible configurations in 1913 [@birkhoff1913]. K. Appel and W. Haken completed the proof in 1976 [@appel1977], and N. Robertson, D. Sanders, P. Seymour and R. Thomas gave the second proof in 1997 [@robertson1997]. G. Ringel and J. W. T. Youngs finished the genus of $K_n$ in 1968 [@ringel1968], which settled Heawood's problem for all surfaces of genus $g \ge 1$. G. Gonthier and B. Werner completed the formal proof in Coq in 2005 [@gonthier2008].

## Where it goes

Planar graphs form a minor-closed family with two excluded minors. N. Robertson and P. Seymour proved that every minor-closed family has a finite list of excluded minors [@robertson2004]. For example, the graphs that lie on a given surface have such a list, though for the torus the list is long and not known in full. D10 Structural Graph Theory treats minors and this theorem.

Section 7 used rotation systems and took the surfaces from topology on trust. The G shelf defines surfaces, and G5 Algebraic Topology proves their classification: each closed orientable surface is a sphere with $g$ handles. F1, Chapter 12 and F4 show how proofs are checked in Lean, the setting of Section 8.

## Other books

[@diestel2017, Chapter 4] proves Kuratowski's theorem with Thomassen's method, and proves the facts on drawings that this chapter states. [@bondymurty1976, Chapter 9] gives the planarity test of Section 5 with its full proof, and the four color problem.
