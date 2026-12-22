---
title: Answers to the test
---

## Are you ready?

These are the answers to @sec:c9-are-you-ready at the start of the book. After each answer, the brackets name the section that teaches the skill, and the label of its main result. If you missed a question, read that section, and then do the question again.

1. By Fermat's little theorem $3^6 \equiv 1 \pmod 7$. Since $100 = 6 \cdot 16 + 4$, we get $3^{100} \equiv 3^4 = 81 \equiv 4 \pmod 7$. (F1, Section 9.5, @thm:fermat-little, and T1, Section 1.7, @alg:zn-power-mod.)
2. The numbers $2, 7, 12, 17, 22, 27, 32$ are $2$ modulo $5$. Only $17$ is $3$ modulo $7$, so $x = 17$. (T1, Section 1.4, @thm:zn-crt-map.)
3. The order divides $\varphi(11) = 10$. Now $2^2 = 4$ and $2^5 = 32 \equiv -1$ modulo $11$, so the order is not $1$, $2$ or $5$. It is $10$, and $2$ is a primitive root modulo $11$. (T1, Section 2.1, @def:ord-order, @prop:ord-divides.)
4. $3^{(13 - 1)/2} = 3^6 = 27^2 \equiv 1^2 = 1 \pmod{13}$, so $3$ is a square. Its roots are $4$ and $9$, since $4^2 = 16 \equiv 3$ and $9 \equiv -4$. (T1, Section 3.2, @thm:qres-euler-criterion.)
5. For $(0, 1) + (2, 1)$ the slope is $\lambda = 0$. So $x_3 = 0 - 0 - 2 \equiv 3$ and $y_3 = \lambda(0 - 3) - 1 \equiv 4$, and the sum is $(3, 4)$. For $2(0, 1)$ the slope is $\lambda = 1/2 \equiv 3$. So $x_3 = 9 \equiv 4$ and $y_3 = 3(0 - 4) - 1 = -13 \equiv 2$, and the double is $(4, 2)$. (T4, Section 2.2, @prop:glaw-formulas.)
6. At $x = 0, 1, 6$ the right side is $0$, with one point each. At $x = 4$ and $x = 5$ it is $4$ and $1$, squares with two points each. At $x = 2$ and $x = 3$ it is $6$ and $3$, which are not squares modulo $7$. With $O$ there are $3 + 4 + 1 = 8$ points. This is $p + 1$, as it must be for $p \equiv 3 \pmod 4$. (T4, Section 6.5, @prop:ecff-x3-minus-x.)
7. The number of points differs from $102$ by at most $2\sqrt{101} = 20.0998$. So it lies between $82$ and $122$. (T4, Section 6.3, @thm:ecff-hasse.)
8. The bit $c$ is $1$ when $m = 1$, $k = 0$ or $m = 0$, $k = 1$. These events have the probabilities $0.3 \cdot 0.6 = 0.18$ and $0.7 \cdot 0.4 = 0.28$. So the answer is $0.18/0.46 = 0.391304$. Before you saw $c$, the probability was $0.3$, so this pad gives something away. (P1, Section 2.2, @thm:bayes.)
9. $X$ has the mean $50$ and the variance $100 \cdot \frac14 = 25$. So the bound is $25/10^2 = \frac14$. (P1, Section 4.6, @thm:chebyshev-inequality.)
10. It is half the sum of the differences, $\frac12 \left( \frac16 + \frac1{12} + \frac1{12} \right) = \frac16$. (P1, Section 12.7, @prop:markov-tv-formula.)
11. The number of runs has the geometric distribution with the parameter $\frac14$, so its mean is $4$. The first $8$ runs all fail with probability $(3/4)^8 = 0.100113$. (P1, Section 5.2, @prop:dl-geometric-mean-variance.)
12. $\alpha(\alpha + 1) = \alpha^2 + \alpha = (\alpha + 1) + \alpha = 1$, since $\alpha + \alpha = 0$. Also $(\alpha + 1)^2 = \alpha^2 + 1 = \alpha$. (A5, Section 5.2, @thm:ffld-existence.)
13. It has the four roots $1, 3, 5$ and $7$. In a field, and in any domain, a polynomial of degree $2$ has at most $2$ roots. $\mathbb{Z}/8\mathbb{Z}$ is not a domain, since $2 \cdot 4 = 0$. (A4, Section 3.1, @prop:idom-roots.)
14. The index is the absolute value of the determinant, $4 \cdot 3 - 1 \cdot 1 = 11$. (A3, Section 8.4, @prop:fab-index-det.)
15. The projection is $\frac{7}{17}(4, 1)$, since the inner product is $7$ and $4^2 + 1^2 = 17$. The result is $\left( -\frac{11}{17}, \frac{44}{17} \right)$, of length $\frac{11}{17}\sqrt{17} = 2.667892$. The product with $\sqrt{17}$ is $11$, the determinant of question 14. (A1, Section 10.5, @alg:gram-schmidt.)
