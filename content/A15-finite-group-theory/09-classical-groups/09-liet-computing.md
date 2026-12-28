---
title: Computing with forms
---

How do we get a random element of a group like $\mathrm{Sp}_6(3)$, which has 9170703360 elements? A random matrix keeps the form almost never. Witt's theorem gives a better way.

::: algorithm alg:liet-isometry (Random isometry)
*Input:* A nondegenerate form on $V$, and a basis $b_1, \dots, b_n$ that consists of orthogonal hyperbolic pairs, followed by a basis of an anisotropic space that is orthogonal to them.

*Output:* An isometry $g$ of $V$. Each isometry has the same probability.

1. For $i = 1, \dots, n$ do steps 2 and 3.
2. Solve the linear equations $B(gb_j, x) = B(b_j, b_i)$ for $j < i$.
3. Choose a random solution $x$ until $x \ne 0$ and $x$ has the same value as $b_i$, that is $Q(x) = Q(b_i)$ or $B(x, x) = B(b_i, b_i)$. Put $gb_i = x$.
:::

Why does the algorithm never get stuck? We claim that $gb_1, \dots, gb_i$ are independent after each step. Let $L$ be the span of the earlier images. If $b_i$ is the first vector of a pair, then $L$ is nondegenerate and $x \in L^\perp$ with $x \ne 0$. So $x \notin L$. If $b_i$ is the second vector, then $B(gb_{i-1}, x) = 1$, while $gb_{i-1}$ is orthogonal to $L$. The first vector of the anisotropic part is as in the first case. A second one occurs only for a quadratic form with an anisotropic plane $\langle u, w \rangle$, where $w = b_n$. If $x \in L$, then $x = \lambda gu$. From $\lambda^2Q(u) = Q(w)$ and $2\lambda Q(u) = B(u, w)$ we get $Q(w - \lambda u) = 0$, a contradiction.

So after step $i$ we have an isometry of $\langle b_1, \dots, b_i \rangle$ into $V$, and by @thm:liet-witt it extends to an isometry of $V$. The isometry group is transitive on these partial isometries. Hence the number of possible $x$ in step $i$ does not depend on the earlier choices. This proves that all results are equally likely, and that $|G|$ is the product of the numbers of choices. It is the count of Section 9.4 once more.

```go file=examples/A15/classical/isometry.go region=isometry
```

The equations have $q^{n-i+1}$ solutions at most, and about one in $q$ of them has the right value. So a few attempts are enough in each step.

::: example ex:liet-average (Testing the generator)
By @thm:act-burnside the average number of fixed vectors of the elements of $G$ is the number of orbits of $G$ on $V$. For $\mathrm{Sp}_{2m}(q)$ there are two orbits, $\{0\}$ and the rest. For $\mathrm{O}_6^+(2)$ there are three: $0$, the 35 isotropic vectors and the 28 others. With 20000 random elements our program found the averages AVSP for $\mathrm{Sp}_6(2)$ and AVO for $\mathrm{O}_6^+(2)$.
:::

The tests of the package go further. They compare the counts of @lem:liet-isotropic-count and the types of @thm:liet-forms with complete lists for all standard forms with at most 729 vectors. They compute the orders of the groups that transvections and reflections generate with the algorithm of Schreier and Sims (@alg:alt-schreier-sims). The two exceptions are visible there: 54 instead of 216 for $\mathrm{SU}_3(2)$, and 36 instead of 72 for $\mathrm{O}_4^+(2)$.

::: check chk:liet-computing
1. Why must step 3 exclude $x = 0$?
2. How many choices has each of the six steps for $\mathrm{Sp}_6(2)$?
3. How do you change the algorithm so that it gives a random element of $\mathrm{SU}_n(q)$?
:::
