---
title: Notes
---

## History

F. Guthrie noticed in 1852, while he colored a map of the counties of England, that four colors were enough. A. Cayley raised the question at the London Mathematical Society in 1878, and in 1879 A. B. Kempe published a proof [@kempe1879]. In 1890 P. J. Heawood found a map on which Kempe's argument fails. He kept from it the proof of five colors.

The question then stayed open for 86 years. G. D. Birkhoff and H. Heesch developed the two tools that settled it. A reducible configuration cannot occur in a smallest counterexample. Discharging moves charge around a graph and shows that some reducible configuration must occur. K. Appel and W. Haken completed this program in 1976 with the help of a computer [@appel1977]. N. Robertson, D. Sanders, P. Seymour and R. Thomas gave a shorter proof of the same kind in 1997 [@robertson1997], and G. Gonthier checked it in full in the Coq proof assistant in 2005 [@gonthier2008]. R. Wilson tells the whole story for a general reader [@wilson2014].

The formula $v - e + f = 2$ for convex solids appears in a letter of L. Euler to C. Goldbach in 1750. D. Richeson's book is a history of the formula and its many proofs [@richeson2008].

J. Mycielski gave his construction of graphs with no triangle and large chromatic number in 1955 [@mycielski1955]; @exr:col-mycielski follows his two page note.

## Where it goes

D3 Graph Theory proves Brooks's theorem, Vizing's theorem and Kuratowski's theorem, and it studies colorings of graphs drawn on other surfaces, where Heawood's bound replaces four colors. The probabilistic method of Chapter 15 gives graphs whose shortest cycle is long and whose chromatic number is large at the same time, a result of P. Erdős from 1959. D12 Algorithms returns to the question of why the chromatic number is hard to compute. Deciding whether a graph is 3-colorable is NP-complete, while a test for planarity takes time proportional to the size of the graph.

## Other books

D. West's *Introduction to Graph Theory* [@west2001, Chapters 5 to 7] treats these topics in more detail, with many exercises. R. Diestel's *Graph Theory* [@diestel2017, Chapters 4 and 5] is the standard graduate text and handles the topology of the plane with care. L. Lovász, J. Pelikán and K. Vesztergombi [@lovasz2003, Chapter 13] give a short and friendly account of planar graphs and the five color theorem. *Proofs from THE BOOK* [@aigner2018] has chapters on Euler's formula and on five-coloring plane graphs.
