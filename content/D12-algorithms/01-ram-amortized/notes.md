---
title: Notes
---

## History

C. A. R. Hoare gave in 1969 a set of rules for proofs about programs [@hoare1969]. His rule for a loop is the method of @sec:amz-invariants: an assertion that the body keeps true holds when the loop ends, together with the negation of its condition. The rule proves only partial correctness, the result in case the loop stops, and termination needs a separate argument.

E. W. Dijkstra developed programs together with their proofs in his book *A Discipline of Programming* of 1976 [@dijkstra1976]. His loops come with an invariant and an integer function that each pass makes smaller, a variant in the words of this chapter. Chapter 14 of the book is the problem of the Dutch national flag, which @alg:amz-dutch-flag solves.

S. A. Cook and R. A. Reckhow defined the random access machine and the cost of its computations in 1973 [@cook1973]. They studied both a cost of 1 for each operation and a cost that grows with the length of the numbers. The word RAM of @def:amz-word-ram lies between the two: unit cost, but only for numbers of $w$ bits.

R. E. Tarjan named amortized analysis in 1985 and described its two views [@tarjan1985]. The banker's view stores credits in the structure, as in @sec:amz-accounting, and the physicist's view uses a potential, as in @sec:amz-potential. @exr:amz-splay-path shows that they prove the same bounds. Tarjan developed the method for self-adjusting structures, such as the splay trees of @exr:amz-splay-path, whose single operations can be slow but whose sequences are fast.

D. E. Knuth analysed the search for a maximum in the first volume of *The Art of Computer Programming* [@knuth1968, Section 1.2.10]. He found that the current maximum changes $H_n - 1$ times on average, the count of records of @thm:amz-records less the first one. In 1976 he proposed the meanings of $\Omega$ and $\Theta$ that D1 uses [@knuth1976], and @exr:amz-knuth-omega compares them with the older meaning of $\Omega$.

## Where it goes

Chapter 2 counts comparisons, uses $\log_2 n! = n \log_2 n - \Theta(n)$ for the lower bound of sorting and computes the expected cost of quicksort with indicator variables. Chapter 3 multiplies large numbers in the bit model of @sec:amz-ram. The potential method returns in Chapter 4 for heaps and hash tables that grow, in Chapter 5 for union-find with its inverse Ackermann bound, and in Chapter 10 for the prefix function of a string. Expectation and indicator variables are treated in P1, Chapters 4 and 5.

## Other books

T. H. Cormen, C. E. Leiserson, R. L. Rivest and C. Stein [@cormen2022] treat loop invariants and the RAM in Chapter 2, the hiring problem and indicator variables in Chapter 5, and the three methods of amortized analysis in Chapter 16. Their examples are the binary counter, the stack with multipop and the dynamic table. Knuth [@knuth1968, Section 1.2.10] analyses an algorithm in full detail, with the mean, the variance and the extreme cases of its cost.
