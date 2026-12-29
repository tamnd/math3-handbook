---
title: Three lines
---

Take three numbers, say $a = 12$, $b = 8$ and $c = 18$. Then $\operatorname{lcm}(b, c) = 72$ and $\gcd(a, 72) = 12$. On the other side, $\gcd(a, b) = 4$, $\gcd(a, c) = 6$, and $\operatorname{lcm}(4, 6) = 12$. The two results agree, and they agree for all positive integers:

$$ \gcd(a, \operatorname{lcm}(b, c)) = \operatorname{lcm}(\gcd(a, b), \gcd(a, c)) . $$ {#eq:dml-gcd}

The reason is in the exponents. For one prime $p$, let $a$, $b$, $c$ hold $p$ to the powers $\alpha$, $\beta$, $\gamma$. Then the left side holds $p$ to the power $\min(\alpha, \max(\beta, \gamma))$, and the right side to the power $\max(\min(\alpha, \beta), \min(\alpha, \gamma))$. For numbers on a line these two values are equal. Check the cases $\alpha \le \beta \le \gamma$, $\beta \le \alpha \le \gamma$ and so on.

In the language of D2 Chapter 9, the divisors of $n$ form the [[divisor-lattice|divisor lattice]] $D_n$, with the join $a \vee b = \operatorname{lcm}(a, b)$ and the meet $a \wedge b = \gcd(a, b)$. Then @eq:dml-gcd is the law

$$ x \wedge (y \vee z) = (x \wedge y) \vee (x \wedge z) , $$ {#eq:dml-distributive}

the same law that intersection and union obey for sets.

## Three lines in the plane

Now take the lattice $L_2(\mathbb{R})$ of the subspaces of the plane $\mathbb{R}^2$, with $U \vee W = U + W$ and $U \wedge W = U \cap W$. Its elements are the zero subspace $\{\mathbf{0}\}$, the lines through the origin and the plane itself. Take three different lines $U$, $W$ and $Z$, as in @fig:dml-lines. Then $W + Z = \mathbb{R}^2$, so

$$ U \cap (W + Z) = U , \qquad (U \cap W) + (U \cap Z) = \{\mathbf{0}\} + \{\mathbf{0}\} = \{\mathbf{0}\} . $$

So @eq:dml-distributive fails for subspaces. The three lines, with $\{\mathbf{0}\}$ and $\mathbb{R}^2$, form a lattice with five elements, the diamond $M_3$ on the right of the figure.

::: figure fig:dml-lines {fig=d13-dml-lines width=0.85}
Left: three lines $U$, $W$, $Z$ through the origin of the plane. The sum of each two lines is the whole plane, and the intersection of each two lines is the origin. Right: the five subspaces $\{\mathbf{0}\}$, $U$, $W$, $Z$, $\mathbb{R}^2$ as a Hasse diagram. This lattice is the diamond $M_3$.
:::

Which part of the law is left? Look again at @eq:dml-distributive in the dual form $x \vee (y \wedge z) = (x \vee y) \wedge (x \vee z)$, and ask it only when $x \le z$. Then $x \vee z = z$, and the law becomes

$$ x \vee (y \wedge z) = (x \vee y) \wedge z \qquad \text{for } x \le z . $$ {#eq:dml-modular}

For subspaces this is $X + (Y \cap Z) = (X + Y) \cap Z$ when $X \subseteq Z$. In the diamond it holds, since there each pair $x < z$ has $x = \{\mathbf{0}\}$ or $z = \mathbb{R}^2$, and then both sides are equal by a short check. For $X = Z$ both sides are $X$. In @sec:dml-modular we prove that it holds for all subspaces of all vector spaces. A lattice with this law is *modular*.

## The plan of the chapter

The two laws @eq:dml-distributive and @eq:dml-modular, and a third law on ranks, sort the lattices of this chapter.

1. @sec:dml-operations treats a lattice as a set with two operations, and @sec:dml-closure gets lattices from families of closed sets.
2. @sec:dml-modular proves that the pentagon $N_5$ of @fig:dml-five is the only obstacle to the modular law. @sec:dml-distributive proves that $N_5$ and $M_3$ are the only obstacles to the distributive law.
3. @sec:dml-semimodular proves that a finite lattice with a condition on covers is graded, with a rank inequality. The partition lattices are the main example.
4. @sec:dml-decompositions writes elements as joins of join-irreducible elements, and finds which lattices have complements.
5. @sec:dml-free counts what three elements generate under each law.

::: check chk:dml-opening

1. Check @eq:dml-gcd for $a = 10$, $b = 4$, $c = 25$.
2. In the diamond $M_3$ of @fig:dml-lines, compute both sides of @eq:dml-modular for $x = \{\mathbf{0}\}$, $y = W$, $z = U$.
3. Find three subsets $X \subseteq Z$ and $Y$ of $\{1, 2, 3\}$ such that $X \cup Y$ is not a subset of $Z$, and check @eq:dml-modular for them.
:::
