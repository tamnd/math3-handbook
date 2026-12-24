---
title: One tape or two
---

F5 built two machines for the set of palindromes over $\{0, 1\}$. The machine Pal has one tape. It erases the first letter, carries it to the end of the word, compares it with the last letter, and goes back. Then it does the same with the shorter word. On a palindrome of length $n$ it takes $\frac{(n+1)(n+2)}2 + 1$ steps (@prop:turm-palindromes). The machine Pal2 has two tapes. It copies the word to its second tape, goes back on the first tape, and reads the two tapes in opposite directions. This takes $3n + 4$ steps (@sec:turm-variants).

::: example ex:tihi-palindromes (Two machines and one thousand letters)
Take a palindrome of length $n = 1000$. Pal takes $\frac{1001 \cdot 1002}2 + 1 = 501\,502$ steps. Pal2 takes $3 \cdot 1000 + 4 = 3004$ steps.
:::

A cleverer machine with one tape cannot repair this. On every such machine some palindromes of length $n$ cost at least a constant times $n^2$ steps, by @thm:kolm-palindromes. So "the palindromes need time $n^2$" is true for machines with one tape and false for machines with two. A statement on time has a meaning only after we have fixed the machines. This raises two questions.

*What does a time bound depend on?* The number of tapes matters. Perhaps the size of the alphabet matters too, or the difference between $3n$ and $30n$ steps. @sec:tihi-machines fixes the machines of this volume and shows that constant factors do not matter. By @sec:tihi-universal, a hundred tapes gain at most a logarithmic factor over two.

*Does more time decide more sets?* It seems so, but a proof must find a set that no machine decides in the smaller time. F5 met the same problem with the halting set, and it used a diagonal: a machine that looks at each machine once and does the opposite (@thm:halt-halting). Here the diagonal machine must also stop in time. So it has to run any given machine without much loss, and it needs a clock.

::: check chk:tihi-opening
1. How many steps do Pal and Pal2 take on a palindrome of length $100$?
2. From which length on is Pal2 faster than Pal on palindromes?
3. Why is it not enough to know that one machine for a set is slow?
:::
