---
title: Answers to the test
---

## Are you ready?

These are the answers to @sec:a3-are-you-ready at the start of the book. After each answer, the brackets name the section of F1 or A1 that teaches the skill. If you missed a question, read that section, and then do the question again.

1. $(f \circ g)(x) = f(x^2) = 2x^2 + 1$ and $(g \circ f)(x) = (2x + 1)^2 = 4x^2 + 4x + 1$. They are not equal: at $x = 1$ the first is 3 and the second is 9. The function $f$ is a bijection with inverse $f^{-1}(y) = (y - 1)/2$, since $f(f^{-1}(y)) = y$ and $f^{-1}(f(x)) = x$ for all real $x$ and $y$. (F1, Sections 5.3 and 5.5.)
2. Let $f : A \to B$ and $g : B \to C$ be injective, and let $g(f(a)) = g(f(a'))$. Since $g$ is injective, $f(a) = f(a')$. Since $f$ is injective, $a = a'$. So $g \circ f$ is injective. (F1, Section 5.4.)
3. $x - x = 0$ is an integer, so $\sim$ is reflexive. If $x - y$ is an integer, so is $y - x = -(x - y)$, so $\sim$ is symmetric. If $x - y$ and $y - z$ are integers, so is their sum $x - z$, so $\sim$ is transitive. The class of $x$ contains $x - \lfloor x \rfloor$, which is in $[0, 1)$. Two numbers in $[0, 1)$ differ by less than 1, so if their difference is an integer, it is 0. So the class has exactly one element in $[0, 1)$. (F1, Section 6.3.)
4. The first rule is well defined: if $a \equiv b \pmod 6$, then 6 divides $a - b$, so 6 divides $2a - 2b$, and $[2a] = [2b]$. The second rule is not well defined: $[0] = [6]$ in $\mathbb{Z}_6$, but $[0] \ne [6] = [2]$ in $\mathbb{Z}_4$. (F1, Section 6.5.)
5. For $n = 1$ there is one bijection, and $1! = 1$. Assume the claim for $n$, and let $X$ and $Y$ have $n + 1$ elements. Fix $x$ in $X$. A bijection $X \to Y$ sends $x$ to one of the $n + 1$ elements $y$ of $Y$, and then restricts to a bijection from $X \setminus \{x\}$ onto $Y \setminus \{y\}$. By the assumption there are $n!$ of these for each $y$, so there are $(n + 1) \cdot n! = (n + 1)!$ bijections in all. (F1, Sections 7.2 and 7.5.)
6. $k! \, (p - k)! \binom{p}{k} = p!$, and $p$ divides $p!$. Each factor of $k!$ and of $(p - k)!$ is less than $p$, so $p$ divides none of them, and by Euclid's lemma $p$ does not divide $k! \, (p - k)!$. Euclid's lemma again gives that $p$ divides $\binom{p}{k}$. Also $\binom{6}{3} = 20 \equiv 2 \pmod 3$. (F1, Sections 7.6 and 9.1.)
7. $252 = 1 \cdot 198 + 54$, $198 = 3 \cdot 54 + 36$, $54 = 1 \cdot 36 + 18$ and $36 = 2 \cdot 18$, so $d = 18$. Back substitution gives $18 = 54 - 36 = 4 \cdot 54 - 198 = 4 \cdot 252 - 5 \cdot 198$, so $u = 4$ and $v = -5$. (F1, Sections 8.4 and 8.5.)
8. After $\operatorname{lcm}(4, 6, 10) = 60$ steps. (F1, Section 8.5.)
9. $5 \cdot 7 = 35 = 2 \cdot 17 + 1$, so the inverse is 7. A residue $a$ has an inverse modulo 12 exactly when $\gcd(a, 12) = 1$, so the residues are 1, 5, 7 and 11. (F1, Section 9.5.)
10. $3^6 \equiv 1 \pmod 7$ by Fermat's little theorem, and $100 = 16 \cdot 6 + 4$, so $3^{100} \equiv 3^4 = 81 \equiv 4 \pmod 7$. Also $36 = 2^2 \cdot 3^2$, so $\varphi(36) = 36 \cdot \tfrac{1}{2} \cdot \tfrac{2}{3} = 12$. (F1, Section 9.5.)
11. $x = 8$ is a solution, since $8 = 2 \cdot 3 + 2$ and $8 = 5 + 3$. By the Chinese remainder theorem, the solutions are the integers $x \equiv 8 \pmod{15}$. (F1, Section 9.6.)
12. $AB = \begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix}$ and $BA = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}$, so $AB \ne BA$. $A^2 = I$, so $A^{-1} = A$, and $B^{-1} = \begin{bmatrix} 1 & -1 \\ 0 & 1 \end{bmatrix}$. (A1, Sections 3.2 and 3.3.)
13. $\det(AB) = \det A \det B = 1 \cdot 1 = 1$. Also $\det A \det A^{-1} = \det I = 1$, so $\det A^{-1} = 1$. (A1, Section 7.6.)
14. The inversions are the pairs of positions $(1, 2)$, $(1, 5)$, $(3, 5)$ and $(4, 5)$, where a larger entry comes before a smaller one. There are 4, so the sign is $(-1)^4 = 1$. After two entries change places the sign is $-1$. (A1, Section 7.4.)
15. $R^{\mathsf T} R = I$, since $\cos^2\theta + \sin^2\theta = 1$ and the two columns are orthogonal. If $P^{\mathsf T} P = I$ and $Q^{\mathsf T} Q = I$, then $(PQ)^{\mathsf T} PQ = Q^{\mathsf T} P^{\mathsf T} P Q = I$. For the rotation by $90°$, $R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$, $SR = \begin{bmatrix} 0 & -1 \\ -1 & 0 \end{bmatrix}$ and $RS = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$. They are different: $SR$ is the reflection in the line $y = -x$ and $RS$ is the reflection in the line $y = x$. (A1, Section 10.6.)
