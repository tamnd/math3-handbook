---
title: After Burnside
---

Burnside published the theorem in 1904 [@burnside1904] and put it in the second edition of his book [@burnside1911]. His proof used characters, as the proof of this chapter does. This section lists what came later and what the theorem does not say.

## Proofs without characters

Goldschmidt gave a proof by group theory for two odd primes in 1970 [@goldschmidt1970]. Bender gave one for all pairs of primes in 1972 [@bender1972]. Matsuyama treated the prime $2$ in 1973 [@matsuyama1973], and with Goldschmidt's paper this gives a second proof without characters. These proofs work with a smallest group of order $p^aq^b$ that is not solvable, and they study its subgroups in detail. The proof by characters in this chapter is shorter.

## Odd order

The largest step beyond Burnside is the theorem of Feit and Thompson [@feitthompson1963]: each group of odd order is solvable (A3, @thm:solv-feit-thompson). Its proof runs to more than $250$ pages, and characters are one of its tools. With @lem:solv-simple, it says that each simple group that is not abelian has even order.

## What the theorem does not say

The converse fails. The cyclic group $C_{30}$ is solvable, and its order has three prime factors. A group of order $p^aq^b$ need not have a normal Sylow subgroup either: $S_4$ has order $2^3 \cdot 3$, and neither its Sylow $2$-subgroups nor its Sylow $3$-subgroups are normal. So the theorem gives solvability, and not a recipe for the normal subgroups. For the small cases $pq$ and $p^2q$, group theory gives more. @exr:bpq-pq treats the groups of order $pq$ with characters, and A3, @cor:solv-pq, proves their solvability with Sylow subgroups.
