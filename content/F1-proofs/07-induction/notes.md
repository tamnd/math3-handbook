---
title: Notes
---

## History

Arguments that climb from one case to the next are old. Around the year 1000 the Persian mathematician al-Karaji used one to find the sum of the cubes, and he built the triangle of binomial coefficients row by row. Yang Hui printed the triangle in China in 1261, and it was known in India and Persia before that. In 1575 Francesco Maurolico proved that the sum of the first $n$ odd numbers is $n^2$ with an argument that passes from each case to the next, much like @ex:ind-odd-sum. Blaise Pascal wrote his treatise on the arithmetical triangle in 1654, and in it he proved a property of the triangle by a base case and an inductive step, stated in words as two lemmas. Anthony Edwards tells this whole story [@edwards2002]. The name "mathematical induction" came later: Augustus De Morgan used it in an encyclopedia article of 1838.

The method of the least counterexample in @sec:well-ordering is the method of infinite descent of Pierre de Fermat, from the middle of the seventeenth century. From a solution of a problem, it produces a smaller one, so that no solution can exist. Richard Dedekind in 1888 and Giuseppe Peano in 1889 made induction an axiom of the natural numbers. Peano's paper, written in Latin, is translated in van Heijenoort's source book [@vanheijenoort1967]. The book's choice that $\mathbb{N}$ starts at 0 follows the set theory of the twentieth century and Lean, while Peano started at 1.

Leonardo of Pisa put the rabbit problem in his *Liber Abaci* of 1202; Laurence Sigler translated the book into English [@sigler2002]. The name "Fibonacci numbers" is from Édouard Lucas in the 1870s. The story of Gauss and the sum $1 + 2 + \dots + 100$ comes from a biography written after his death, and the details of the numbers vary from one telling to the next [@oconnor1996b]. Solomon Golomb gave the tromino proof of @prop:ind-tromino in 1954, when he named the polyominoes [@golomb1994]. The false proof about horses is a classic joke of the subject, often credited to George Pólya. The proof of the inequality of the means by forward and backward induction, in @exr:ind-am-gm, is from Cauchy's course of analysis [@cauchy1821].

## Where it goes

Induction is in every later chapter. Chapter 8 proves the division algorithm from @thm:well-ordering, and Euclid's algorithm stops because its remainders are natural numbers that decrease. Chapter 9 proves the uniqueness of the factorization into primes by strong induction, the second half of @prop:ind-prime-product. Chapter 10 defines the size of a finite set and proves by induction that $\{1, \dots, n + 1\}$ has no injection into $\{1, \dots, n\}$. Chapter 11 proves the recursion theorem, the existence half of the recursive definitions of @sec:recursive-definitions, and builds addition and multiplication on $\mathbb{N}$ by recursion.

Outside this volume, D1 Discrete Mathematics solves recurrences such as $a_{n+1} = 2a_n + 1$ and $F_{n+2} = F_{n+1} + F_n$ in general, and counts with binomial coefficients. N1 Calculus defines sequences by recursion and proves their limits. Each analysis of an algorithm that calls itself, from sorting to searching, counts its steps with a recurrence and proves the count by induction, as in @prop:ind-fib-calls.

## Other books

Velleman's "How to Prove It" has a chapter on induction with a careful treatment of strong induction and recursion [@velleman2019]. Hammack's free "Book of Proof" covers induction in its Chapter 10, with many short exercises [@hammack2018]. "Concrete Mathematics" by Graham, Knuth and Patashnik is the book to read next: it starts from the tower puzzle of @sec:recursive-definitions and teaches sums, binomial coefficients and Fibonacci numbers in depth [@graham1994]. For Lean, the Mathlib documentation of the names in @sec:induction-in-lean, such as `Finset.sum_range_succ` and `add_pow`, leads to the files with the sums and the binomial theorem [@mathlib2026].
