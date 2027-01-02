---
title: Notes
---

## History

Poincaré described dimension by cuts in a philosophical journal in 1912, the last year of his life [@hurewicz1941, Chapter I, §1]. Brouwer gave an exact definition in 1913 [@brouwer1913]. The characterization of the Cantor set in Section 5.3 is a theorem of Brouwer [@brouwer1910]. Hurewicz and Wallman report that Menger and Urysohn found the inductive definition again in 1922, independently of Brouwer and of each other [@hurewicz1941, Chapter I, §1]. Menger published in 1923 [@menger1923], and Urysohn's long memoir appeared in 1925 [@urysohn1925b]. Čech defined the large inductive dimension for normal spaces.

Erdős proved in 1940 that the rational points of $\ell^2$ do not form a zero-dimensional space [@erdos1940]. The book of Hurewicz and Wallman of 1941 gave the theory of this chapter for separable metric spaces [@hurewicz1941]. Dowker's example of a normal space with $\operatorname{ind} < \operatorname{Ind}$ appeared in 1955 [@dowker1955]. Katětov in 1952 and Morita in 1954 proved $\operatorname{Ind} = \dim$ for all metric spaces [@katetov1952; @morita1954], and Roy's metric space with $\operatorname{ind} < \operatorname{Ind}$ appeared in 1968 [@roy1968].

The proof of @lem:indd-compact by the Baire category theorem is not the classical one. Hurewicz and Wallman reach the covering theorem through other tools [@hurewicz1941, Chapter V, Theorem V 8].

## Where it goes

A later chapter proves that two partitions between the opposite faces of a square meet, and so shows that $\mathbb{R}^n$ has dimension $n$. Other later chapters embed $n$-dimensional compact metric spaces in Euclidean space and study the continua of dimension $1$. The decomposition theorem of Section 5.4 is the main tool for estimates of $\operatorname{ind}$ from above.

## Other books

Hurewicz and Wallman [@hurewicz1941] give a short and complete account for separable metric spaces. This chapter follows their Chapters II and III for the sum and decomposition theorems. For metric and general spaces, the standard reference is the book of Engelking [@engelking1978]. The Lean library Mathlib [@mathlib2026] defines the small inductive dimension and zero-dimensional spaces, but not yet $\operatorname{Ind}$ or $\dim$.
