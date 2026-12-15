---
title: Notes
---

## History

P. Bachmann introduced the symbol $O$ in a book on number theory in 1894, and E. Landau used it so widely that it is often called Landau's symbol. G. H. Hardy and J. E. Littlewood used $\Omega$ in 1914 with a weaker meaning, for "not $o$". D. E. Knuth proposed in 1976 the meanings of $\Omega$ and $\Theta$ that computer science uses today [@knuth1976]. J. Hartmanis and R. E. Stearns measured the cost of a computation by its number of steps as a function of the size of the input [@hartmanis1965], and this became the standard measure of complexity theory.

Merge sort is among the first programs written for a computer with a stored program: J. von Neumann wrote it in 1945. Binary search and sorting by insertion appear in the lectures of J. Mauchly of 1946, the first published discussion of sorting by computer. Knuth's third volume tells this history and analyses the methods in detail [@knuth1998]. A version of binary search that is correct for all lengths of the list appeared only in 1960, by D. H. Lehmer, and in 2006 J. Bloch reported that the error of @pit:asy-mid-overflow had been in the Java library for years.

In 1960 A. N. Kolmogorov conjectured in a seminar that two numbers of $n$ digits need about $n^2$ operations to multiply. Within a week A. Karatsuba, a student in the seminar, found the method of Section 5 [@karatsuba1962]. V. Strassen did the same for matrices in 1969 [@strassen1969]. J. L. Bentley, D. Haken and J. B. Saxe stated the master theorem in 1980 [@bentley1980], and M. Akra and L. Bazzi solved the recurrences with parts of different sizes in 1998 [@akra1998].

E. W. Dijkstra designed his algorithm in 1956, in about twenty minutes in a café in Amsterdam, without pencil and paper, to show the power of a new computer. He published it in 1959 [@dijkstra1959]. M. L. Fredman and R. E. Tarjan made it run in $O(m + n \log n)$ steps with Fibonacci heaps [@fredman1987]. Since Dijkstra's algorithm also sorts the vertices by their distances, this was long thought to be the limit, until R. Duan, J. Mao, X. Mao, X. Shu and L. Yin found a faster method for sparse directed graphs in 2025 [@duan2025].

L. R. Ford and S. M. Johnson found the method of merging and inserting in 1959, which uses fewer comparisons than merge sort for small $n$ and meets the bound $\lceil \log_2 n! \rceil$ for $n \le 11$. S. Cook defined NP-completeness in 1971 [@cook1971], and L. Levin found the same idea independently. R. Karp's list of 21 NP-complete problems of 1972 [@karp1972] showed how widespread the phenomenon is. Since 2000, the question whether P equals NP is one of the seven Millennium Prize Problems of the Clay Mathematics Institute.

## Where it goes

C2 Algorithms continues this chapter. It treats more sorting methods, heaps and other data structures, graph algorithms such as minimum spanning trees and flows, dynamic programming, and the classes P and NP with reductions between problems. N1 Calculus defines limits in general, the symbols $o$ and $O$ near a point, and proves Stirling's formula. The bounds of Section 3 for $H_n$ and $\log_2 n!$ come back there as examples of integrals.

## Other books

T. H. Cormen, C. E. Leiserson, R. L. Rivest and C. Stein [@cormen2022, Chapters 2 to 4, 8 and 22] is the standard textbook on algorithms; it treats each topic of this chapter at greater length, including the general master theorem. Knuth's third volume [@knuth1998, Sections 5.2 and 5.3] analyses insertion sort, merge sort and the minimum number of comparisons with great precision. R. L. Graham, D. E. Knuth and O. Patashnik [@graham1994, Chapter 9] give a thorough treatment of the $O$ notation, with sums, the harmonic numbers and Stirling's formula.
