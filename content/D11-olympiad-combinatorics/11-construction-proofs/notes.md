---
title: Notes
---

## History

Leonardo of Pisa gave a greedy rule for unit fractions in his Liber Abaci of 1202, among several rules for the same task [@sigler2002]. J. J. Sylvester stated the greedy rule of @prop:cons-egyptian in 1880 and proved that it stops [@sylvester1880]. He also looked at the fast growth of the denominators, which the expansion of $\frac{35}{47}$ in @exr:cons-egyptian-code shows.

F. Gray of the Bell Telephone Laboratories filed a patent for the reflected code in 1947, and the patent was granted in 1953 [@gray1953]. M. H. Martin published the rule of @exr:cons-prefer-one in 1934 [@martin1934], so the sequences of @def:cons-de-bruijn were known before they got their name. N. G. de Bruijn counted them in 1946 with a graph on the words, as in @thm:cons-de-bruijn [@debruijn1946]. In 1975, after R. P. Stanley found the older source, de Bruijn wrote that C. Flye Sainte-Marie had found the same count in 1894 [@debruijn1975]. Y. Caro found the bound of @exr:cons-caro-wei in a report of 1979, and V. K. Wei found it independently in a memorandum of 1981 [@caro1979; @wei1981].

Five named problems come from the International Mathematical Olympiad. The peaceful rooks of @prop:cons-rooks are Problem 2, and the coins of @exr:cons-cape-town are Problem 5, of the 55th olympiad, held in Cape Town in 2014 [@imo2014]. The six boxes of @prop:cons-boxes are Problem 5 of the 51st olympiad, held in Astana in 2010 [@imo2010]. The fleas of @exr:cons-fleas and the cards of @prop:cons-magician are Problems 3 and 4 of the 41st olympiad, held in Taejon in 2000 [@imo2000]. The stones of @prop:cons-stones are Problem 4 of the 59th olympiad, held in Cluj-Napoca in 2018 [@imo2018]. The Japanese triangle of @prop:cons-japanese is Problem 5 of the 64th olympiad, held in Chiba in 2023 [@imo2023]. The proof of its bound by the sums of the rows follows the notes of E. Chen, who credits it to H. Ng [@chen2023].

## Where it goes

D12, Algorithms, studies greedy algorithms in Chapter 7 and proves them correct by exchange arguments, the method of @exr:cons-coins-best. It also gives the tools to bound the time that an algorithm takes, which this chapter ignored on purpose in @prop:cons-boxes.

D3, Graph Theory, studies directed graphs in Chapter 9 and proves the matrix-tree theorem in Chapter 10. A form of that theorem for directed graphs counts the Eulerian circuits of a graph such as $D_k$, and this gives the count of @exr:cons-de-bruijn-count.

The next chapter turns to games. A winning strategy is a construction as well, as in @prop:cons-stones: one player builds a reply to every move of the other.

## Other books

[@engel1998] has chapters on the induction principle and on games, with many problems where the answer is an example that must be built. [@zeitz2017] shows how to guess an answer from small cases, which is the first step of each construction in this chapter.
