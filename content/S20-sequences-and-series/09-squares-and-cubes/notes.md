---
title: Notes
---

## History

Archimedes lived in Syracuse, and he died in the sack of the city in 212 BC [@heath1897, Introduction, Chapter I]. In his book On Spirals he proves a lemma about lines $a, 2a, 3a, \dots, na$ that grow by equal steps. In our words, the lemma says $(n + 1)n^2a^2 + a(a + 2a + \dots + na) = 3\left(a^2 + (2a)^2 + \dots + (na)^2\right)$. Heath shows that this is the formula of @thm:sqc-squares [@heath1897, pages 107 to 109]. Archimedes used it, with bounds like those of @prop:sqc-bounds, to find the area of a spiral and the volumes of solids [@heath1897, page 162].

Nicomachus of Gerasa lived about 100 AD [@heath1921v1, page 97]. In his Introduction to Arithmetic he wrote the odd numbers in rows as in @fig:sqc-nicomachus, and he saw that the rows add up to the cubes 1, 8, 27, 64, and so on [@heath1921v1, page 108]. Heath notes that Nicomachus does not state the formula for the sum of the cubes. The Arab algebraist al-Karaji, of the tenth and eleventh centuries, proved it with a square cut into L-shapes, as in @fig:sqc-gnomon-square [@heath1921v1, pages 109 and 110].

In India, the Aryabhatiya of Aryabhata dates from about 499 AD [@clark1930, page 55]. One of its verses gives the number of balls in a pile with a triangle base, $\frac{n(n + 1)(n + 2)}{6}$. The next verse gives the sum of the squares, $\frac{n(n + 1)(2n + 1)}{6}$, and the sum of the cubes as the square of the sum of the numbers [@clark1930, pages 37 and 38].

Piles of cannonballs came back in England. Walter Raleigh asked Thomas Harriot to solve problems on the stacking of cannonballs, and a manuscript of Harriot dated 12 December 1591 has a table with his answers. Raleigh also asked for the number of balls in a pyramid of cannonballs [@oconnor2000b].

Édouard Lucas asked in 1875 for all the square pyramidal numbers that are squares. The only ones are $P_1 = 1$ and $P_{24} = 4900$. G. N. Watson gave the first complete proof in 1918 [@pletser2014]. W. S. Anglin gave a shorter proof in 1990 [@anglin1990].

## Further reading

Graham, Knuth and Patashnik find the sum of the squares in many ways, and compare the methods [@graham1994, section 2.5]. Gelfand and Shen [@gelfand1993] and Rusczyk and Crawford [@rusczyk2008] have more problems on sums of powers at the level of this book. In the library Mathlib of the proof assistant Lean, the lemma `Finset.sum_range_pow` gives the sum of the $p$th powers for every $p$, with the Bernoulli numbers [@mathlib2026].

## Where it goes

Chapter 10 lets the number of terms of a sum go on without end. In N1 Calculus, the bars of @fig:sqc-volume become thinner and thinner, and the area under $y = x^2$ from 0 to $a$ becomes the integral $\frac{a^3}{3}$. This says in a new form that $\frac{P_n}{n^3}$ comes as close to $\frac13$ as we like when $n$ grows. S21 Counting and Probability counts choices of 2 and 3 objects from $n$, and the numbers $T_n$ and $\mathrm{Te}_n$ come back as such counts. In S22 Statistics, the sum of @exr:sqc-spread gives the spread of the data $1, 2, \dots, n$. D1 Discrete Mathematics and F1 Proofs find the sum of every power with the calculus of differences and with the Bernoulli numbers.
