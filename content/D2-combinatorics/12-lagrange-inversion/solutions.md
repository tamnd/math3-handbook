---
title: Solutions
---

## Check yourself

::: answer chk:lgi-equations
1. $t_1 = 1$, $t_2 = 2$, $t_3 = 5$ and $t_4 = 14$, the Catalan numbers $C_1, \dots, C_4$.
2. $G(x) = x/(1 - x)$. Then $G(F(x)) = \frac{x/(1 + x)}{1 - x/(1 + x)} = \frac{x/(1 + x)}{1/(1 + x)} = x$.
3. The series $w + w^2$ and $e^w - 1$ have the constant term 0 and a nonzero term in $w$, so they have inverses. The series $w^2 + w^3$ has no term in $w$, so it has none.
:::

::: answer chk:lgi-formula
1. $[x^n] \, T = \frac{1}{n} [w^{n-1}] \, (1 + w)^{2n} = \frac{1}{n} \binom{2n}{n - 1} = C_n$. This gives $1, 2, 5, 14$, as in @chk:lgi-equations.
2. $\frac{2}{5} \binom{7}{4} = 14$. In the square, the terms of $x^5$ come from the pairs of degrees $(1, 4), (2, 3), (3, 2), (4, 1)$, and $5 + 2 + 2 + 5 = 14$.
3. The first is $[w^2] \, (1 + w)^5 = 10$. The second is 0 by @prop:lgi-residue, since a derivative has no term $w^{-1}$.
:::

::: answer chk:lgi-plane-trees
1. $2\,0\,3\,0\,0\,0$.
2. $3\,0\,1\,0\,0$. The partial sums of the letters minus 1 are $2, 1, 1, 0, -1$.
3. There are 4 leaves, and @eq:lgi-degrees gives $\frac{1}{7} \cdot \frac{7!}{1! \, 1! \, 1! \, 4!} = 30$.
:::

::: answer chk:lgi-cayley
1. $5^4 = 625$ rooted labelled trees and $5^3 = 125$ trees.
2. $2 \cdot 5^2 = 50$ forests have the roots 1 and 2, and $\binom{5}{2} \cdot 50 = 500$ have two trees.
3. $\frac{4!}{2! \, 2!} = 6$.
:::

::: answer chk:lgi-burmann
1. By @cor:lgi-mappings with $b = 2$, $[x^3] \, e^{2T} = 2 \cdot 5^2/3! = 25/3$. From the series, $e^{2T} = 1 + 2T + 2T^2 + \frac43 T^3 + \dots$, and the terms of $x^3$ are $2 \cdot \frac32 + 2 \cdot 2 + \frac43 = \frac{25}{3}$.
2. The term $k = 0$ is $b + 1$ and the term $k = 1$ is $a$, with the sum $a + b + 1$.
3. The inverse $T$ satisfies $T = x \, e^{-2T}$, so $[x^n] \, T = \frac{1}{n} \cdot \frac{(-2n)^{n-1}}{(n - 1)!}$. The first terms are $x - 2x^2 + 6x^3$.
:::

::: answer chk:lgi-random-trees-link
1. $S_n$ is twice a binomial variable with the parameters $n$ and $\frac12$, so $S_n = n - 1$ needs an odd $n = 2m + 1$, and then $\mathbb{P}(N = 2m + 1) = \frac{1}{2m + 1} \binom{2m + 1}{m} 2^{-2m-1} = C_m \, 2^{-2m-1}$. Each node has 0 or 2 children, so the number of edges is even and the number of nodes is odd.
2. $\mathbb{P}(N = 3) = 3^2 e^{-3}/3! = 1.5 \, e^{-3} \approx 0.0747$, and $3^{-3/2}/\sqrt{2\pi} \approx 0.0768$.
3. $\mathbb{E}[N] = \sum_n \mathbb{E}[Z_n] = \sum_n \mu^n = 1/(1 - \mu)$, since $\mathbb{E}[Z_n] = \mu^n$ by P1. Equivalently, differentiate $T = x \, \phi(T)$ at $x = 1$, where $T(1) = 1$: $T'(1) = 1/(1 - \phi'(1))$.
:::

## Exercises

::: solution exr:lgi-motzkin-iteration
1. The iteration gives $T_1 = x$, $T_2 = x + x^3$, $T_3 = x + x^3 + 2x^5 + x^7$ and $T_4 = x + x^3 + 2x^5 + 5x^7 + \dots$. Further steps change only the terms beyond $x^7$, so $T = x + x^3 + 2x^5 + 5x^7 + \dots$.
2. $[x^n] \, T = \frac{1}{n} [w^{n-1}] \, (1 + w^2)^n$. This is 0 for even $n$, and for $n = 2m + 1$ it is $\frac{1}{2m + 1} \binom{2m + 1}{m} = C_m$.
3. The plane trees in which each node has 0 or 2 children, counted by all their nodes. Such a tree with $2m + 1$ nodes has $m$ internal nodes.
:::

::: solution exr:lgi-fuss-small
1. $C^{(3)}_n = 1, 1, 3, 12, 55, 273$ for $n = 0, \dots, 5$, and $C^{(4)}_n = 1, 1, 4, 22, 140$ for $n = 0, \dots, 4$.
2. In both cases the root has $m$ children, and exactly one of them is internal. This gives $m$ trees.
3. $C^{(2)}_n = \frac{1}{n + 1} \binom{2n}{n} = C_n$, and $C^{(1)}_n = \binom{n}{n} = 1$. For $m = 1$ each internal node has one child, so the tree is a path with $n + 1$ nodes.
:::

::: solution exr:lgi-rooted-small
1. The 3 trees on $\{1, 2, 3\}$ are paths, each with 3 choices of a root.
2. A permutation of the labels maps the trees with the root 1 onto those with the root $i$, so $64/4 = 16$ have the root 1. A root with three children is the centre of a star, so there are 4 such trees.
3. $T = x + x^2 + \frac32 x^3 + \frac83 x^4 + \dots$, and $n^{n-1}/n!$ is $1, 1, \frac32, \frac83$ for $n = 1, 2, 3, 4$.
:::

::: solution exr:lgi-inverses
1. The inverse is $\arcsin x = x + \frac16 x^3 + \frac{3}{40} x^5 + \frac{5}{112} x^7 + \dots$. For example $\phi(w) = w/\sin w = 1 + \frac16 w^2 + \dots$ and $[x^3] \, T = \frac13 [w^2] \, \phi^3 = \frac16$.
2. $\phi(w) = w/\log(1 + w)$, and the inverse is $x + \frac12 x^2 + \frac16 x^3 + \frac{1}{24} x^4 + \dots = e^x - 1$.
3. $\phi(w) = e^{w^2}$, so $[x^{2m+1}] \, T = \frac{1}{2m + 1} \cdot \frac{(2m + 1)^m}{m!}$. The inverse is $x + x^3 + \frac52 x^5 + \frac{49}{6} x^7 + \dots$.
:::

::: solution exr:lgi-powers
1. $[x^n] \, P^k = \frac{k}{n} \binom{2n - k - 1}{n - 1}$. For $k = 2$ and $n = 2, \dots, 5$ this is $1, 2, 5, 14$, and $P^2 = x^2 + 2x^3 + 5x^4 + 14x^5 + \dots$.
2. $P(1 - P) = x$ is the equation multiplied by $1 - P$. The root with $P(0) = 0$ is $(1 - \sqrt{1 - 4x})/2$. So $[x^n] \, P^2 = [x^n] \, P = C_{n-1}$ for $n \ge 2$, and indeed $\frac{2}{n}\binom{2n - 3}{n - 1} = C_{n-1}$.
3. A path with $k$ returns is a sequence of $k$ prime Dyck paths, each of the form $U p D$ with a Dyck path $p$. A prime path of length $2m$ is the contour of a plane tree with $m$ nodes, as in Chapter 1. So the number is $[x^n] \, P^k = \frac{k}{n} \binom{2n - k - 1}{n - 1} = \frac{k}{2n - k} \binom{2n - k}{n}$.
:::

::: solution exr:lgi-leaves
1. The root has no child, with the weight $u$, or $c \ge 1$ children. So the series $T(x, u)$ satisfies $T = x \, \phi(T)$ with this $\phi$, and $[x^n u^j] \, T = \frac{1}{n} [u^j w^{n-1}] \, \bigl(u + w/(1 - w)\bigr)^n$.
2. Choose $j$ factors $u$, so the coefficient is $\frac{1}{n} \binom{n}{j} [w^{n-1}] \, w^{n-j}(1 - w)^{-(n-j)} = \frac{1}{n} \binom{n}{j} \binom{n - 2}{j - 1}$. Writing both sides with factorials shows that it equals $\frac{1}{n - 1} \binom{n - 1}{j} \binom{n - 1}{j - 1} = N(n - 1, j)$.
3. For $n = 5$ the counts are $1, 6, 6, 1$ for $j = 1, 2, 3, 4$. For $j = 2$, for example, the degree sequences have $n_0 = 2$ and are $(n_1, n_2) = (2, 1)$ with $\frac15 \cdot \frac{5!}{2! \, 2! \, 1!} = 6$ trees, the only choice.
:::

::: solution exr:lgi-forests-count
1. The vertex 3 is a child of 1 or of 2, so there are $2 = 2 \cdot 3^0$ forests.
2. Join a new vertex $0$ to the roots. This gives a bijection with the trees on $\{0, 1, \dots, n\}$, and there are $(n + 1)^{n-1}$ of them.
3. A rooted forest is a set of rooted trees, so the series is $e^T$. By @eq:lgi-burmann with $H = \phi = e^w$, $[x^n] \, e^T = \frac{1}{n} [w^{n-1}] \, e^{(n + 1) w} = \frac{(n + 1)^{n-1}}{n!}$.
:::

::: solution exr:lgi-abel-small
1. For $n = 1$ see @chk:lgi-burmann. For $n = 2$ the left side is $(b + 2)^2 + 2a(b + 1) + a(a + 2) = a^2 + 2ab + b^2 + 4a + 4b + 4$.
2. For $n = 3$ the left side is $27 + 3 \cdot 4 + 3 \cdot 3 + 16 = 64 = 4^3$. The term $k$ counts the maps of $[3]$ to $[4]$ in which exactly $k$ points reach 4.
3. $e^{aT}$ and $e^{bT}$ have the coefficients $a(a + k)^{k-1}$ and $b(b + m)^{m-1}$, and $e^{(a+b)T}$ has $(a + b)(a + b + n)^{n-1}$. The binomial convolution gives the identity after dividing by $ab$.
:::

::: solution exr:lgi-degree-counts
1. $\frac{1}{10} \cdot \frac{10!}{4! \, 3! \, 3!} = 420$.
2. $\frac{6!}{2! \, 2! \, 1! \, 1!} = 180$.
3. A path has two ends of degree 1, and the other vertices have the degree 2. For each pair of ends @eq:lgi-labelled-degrees gives $(n - 2)!$, so there are $\binom{n}{2}(n - 2)! = n!/2$ paths for $n \ge 2$.
:::

::: solution exr:lgi-schroeder
1. The Łukasiewicz words have $j$ letters 0 and $i$ letters $c \ge 2$ with the sum $i + j - 1$. Choose the places of the $i$ letters in $\binom{i + j}{i}$ ways. The numbers $c - 2$ have the sum $j - 1 - i$, which gives $\binom{j - 2}{i - 1}$ choices. The rotations of a word are words of the same kind, and by @prop:lgi-lukasiewicz one in $i + j$ is a tree word, as in the proof of @thm:lgi-plane-trees-degrees.
2. For $j = 5$ the terms for $i = 1, 2, 3, 4$ are $1, 9, 21, 14$, with the sum 45. For $j = 6$ they are $1, 14, 56, 84, 42$, with the sum 197.
:::

::: hint exr:lgi-cycle-lemma-proof
The weight of a word is the product of $\phi_{c_i}$, and rotations have the same weight. Each class of rotations of a word with the sum $n - k$ contains $k$ forest words for each $n$ rotations, counted with the multiplicity of the class. The total weight of the words is $[w^{n-k}] \, \phi(w)^n$.
:::

::: hint exr:lgi-residue-powers
1. Take the residue of $H'(w) \, \psi(w)^{-n}$, and write $H'(T(\psi(w)))$ as a series in $\psi$.
2. This is the proof in @sec:lgi-burmann; check each step.
3. With $\phi = (1 + w)^2$ and $H = 1$, the left side is $1/(1 - 2x(1 + T))$, and $1 + T = (1 - \sqrt{1 - 4x})/(2x)$.
:::

::: hint exr:lgi-labelled-proof
If the vertex $n$ is a leaf with the neighbour $j$, the tree without $n$ has the degrees $d_i$, except that $j$ has $d_j - 1$. By induction, the number is the multinomial with $d_j - 2$ in place of $d_j - 1$. Sum over $j$, and use $\binom{m}{a_1, \dots, a_r} = \sum_j \binom{m - 1}{a_1, \dots, a_j - 1, \dots, a_r}$.
:::

::: hint exr:lgi-dwass-proof
1. The family tree with $n$ nodes is fixed by its word of numbers of children. Its probability is the product of the $p_{c_i}$, and rotations have the same probability.
2. $\mathbb{P}(N = 2m + 1) = C_m \, p^m (1 - p)^{m+1}$. Sum with the Catalan series and $\sqrt{1 - 4p(1 - p)} = \lvert 1 - 2p \rvert$.
3. Use Stirling's formula on $e^{-n\lambda}(n\lambda)^{n-1}/n!$.
:::

::: hint exr:lgi-lagrange-paper
His series is $\psi(x) = \psi(\alpha) + \varphi(\alpha)\psi'(\alpha) + \frac{1}{2} \frac{d}{d\alpha}\bigl(\varphi(\alpha)^2 \psi'(\alpha)\bigr) + \dots$. Put $x = \alpha + T$, and compare with @eq:lgi-burmann. For Kepler's equation, $u = M + e \sin M + \frac{e^2}{2} \sin 2M + \dots$.
:::

::: hint exr:lgi-raney
The coefficient of $x^n$ in $B_m^r$ counts the sequences of $r$ trees. Use @eq:lgi-burmann with $H(w) = (1 + w)^r$, as in @ex:lgi-raney-numbers.
:::

::: hint exr:lgi-gessel
Let $R$ and $B$ be the series of the trees with a red and a blue root. Then $R = x_r/(1 - B)$ and $B = x_b/(1 - R - B)$. Apply the formula in two variables to this system.
:::

::: hint exr:lgi-lambert-branches
The terms of the series are $(-n)^{n-1} x^n/n!$, and Stirling's formula gives the radius. Near the branch point, put $w = -1 + v$ in $w e^w = x$, expand to $-1/e + \frac{1}{2e}v^2 + \dots$, and invert. The result is $W = -1 + p - \frac13 p^2 + \frac{11}{72} p^3 + \dots$.
:::

::: hint exr:lgi-progeny
For the second part, write $\phi(qw)/q$ and check that it is a pgf with the mean $\phi'(q) < 1$. The probability of a finite tree $t$ in the conditioned process is $\prod_v p_{c(v)} / q$, and $q^{\lvert t \rvert - 1} = \prod_v q^{c(v)}$.
:::
