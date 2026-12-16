---
title: Milestone check
---

This check tests the milestone of the book: you can prove the Cook-Levin theorem and carry the hardness of satisfiability to other problems, and you can design and analyse the algorithms that lead to it. It has 15 questions, one or two for each chapter, in the five parts of the book. Do them with a pencil, and use the programs of the book only to check an answer. Most people need about 90 minutes. The answers are in @sec:d12-milestone-answers, and each answer names the sections to read again.

## Foundations

1. Start with an empty dynamic array that doubles its block when it is full. How many items do 17 appends copy, and how many steps do they cost in all? Then show with the potential $\Phi = 2n - c$, for $n$ items and the capacity $c$, that each append has the amortized cost at most 3.
2. Randomized quicksort sorts four distinct keys. Find the probability that it compares the smallest key with the largest one, and the expected number of comparisons. Compare this number with the lower bounds of a comparison sort on four keys, for the worst case and for the average.

## Dividing and storing

3. Solve $T(x) = T(x/2) + T(x/4) + x$ with the Akra-Bazzi theorem. Find the exponent $p$ exactly. Then solve $T(x) = T(x/2) + T(x/4) + 1$.
4. Compute the transform of $a = (1, 1, 0, 0)$ at the fourth roots of unity. Square each value, and apply the inverse transform to find the coefficients of $(1 + x)^2$. Why does the product need $n = 4$ points and not $n = 2$?
5. Insert the keys $1, 2, \dots, 7$ in this order into an empty AVL tree. At which nodes do rotations happen, and what is the final tree?
6. With union by rank, how many elements must a set have whose root has rank 3? Give a sequence of unions on 8 elements that makes such a root. Then compute $\alpha(7)$, $\alpha(8)$ and $\alpha(10^6)$.

## Graphs, greed and dynamic programming

7. A directed graph has the arcs $ab$, $bc$, $ca$, $cd$, $de$, $ed$ and $ef$. Find its strong components and its component graph in topological order. Now give each arc the weight 1, except $de$ with the weight 2 and $ed$ with the weight $-3$. What does the Bellman-Ford algorithm do from $a$, and what does it do from $f$?
8. Build a Huffman code for the letters $a, b, c, d, e$ with the frequencies $5, 3, 2, 1, 1$, and find its cost. Then show that the greedy rule for change fails with the coins $1, 5, 7$.
9. Four items have the weights $1, 2, 3, 4$ and the values $1, 6, 10, 16$, and the capacity is 6. Fill the last row $K(4, w)$ of the knapsack table and find a best set. Why is the bound $O(nW)$ not a polynomial bound?

## Flows and strings

10. A network has the arcs $sa$ of capacity 4, $sb$ of capacity 3, $ab$ of capacity 2, $at$ of capacity 2 and $bt$ of capacity 4. Find a maximum flow and a minimum cut, and check that their values are equal.
11. A bipartite graph has the parts $\{u_1, u_2, u_3\}$ and $\{w_1, w_2, w_3\}$ and the edges $u_1 w_1$, $u_2 w_1$, $u_3 w_1$, $u_3 w_2$ and $u_3 w_3$. Find a largest matching by a flow, and read a smallest vertex cover from a minimum cut.
12. Compute the prefix function of the pattern aabaaab. Then find the suffix array and the lcp array of cocoa, and use them to count its distinct nonempty substrings.

## NP-completeness

13. Let $G$ be the path $a, b, c, d, e$. Find a largest independent set and a smallest vertex cover of $G$, and explain the reduction between the two problems. If INDEPENDENT-SET is NP-complete, why is VERTEX-COVER NP-complete?
14. In the proof of the Cook-Levin theorem, which clauses make row 0 of the tableau a start configuration, and where does the certificate appear? Why does the formula have polynomial size? Then replace the clause $(x_1 \vee \neg x_2 \vee x_3 \vee x_4 \vee \neg x_5)$ by clauses of three literals, as in the proof that 3-SAT is NP-complete.
15. Write the instance of subset sum that the reduction from 3-SAT builds for $(x_1 \vee x_2 \vee x_3) \wedge (\neg x_1 \vee \neg x_2 \vee \neg x_3)$. Choose the numbers for the assignment $x_1 = 1$, $x_2 = x_3 = 0$ and the slack numbers that reach the target. Why does the knapsack table of Chapter 8 not decide such instances in polynomial time?

## Where to start

If you get 12 or more right, you have reached the milestone. Then go on to the books in @sec:d12-where-next. If you miss questions in one part, read again the sections that their answers name, and do the questions of that part again a week later.
