---
title: Exercises
---

::: exercise exr:pring-degree-z6 {level=1}
Work in $(\mathbb{Z}/6)[x]$.

1. Compute $(2x + 1)(3x + 2)$ and $(3x^2 + 1)(2x + 3)$, and compare the degree of each product with the sum of the degrees of the factors.
2. Find two polynomials $f$ and $g$ of degree $1$ with $fg = 0$.
3. Which part of @prop:pring-degree fails here, and why?
:::

::: exercise exr:pring-divide-monic {level=1}
1. Divide $x^5 - 3x^3 + 2x + 7$ by $x^2 + 2x - 1$ in $\mathbb{Z}[x]$, and check the answer by multiplying out.
2. Divide $x^4 + 1$ by $x^2 + 2$ in $(\mathbb{Z}/5)[x]$. What does the remainder tell you about $x^4 + 1$ over $\mathbb{F}_5$?
:::

::: exercise exr:pring-content-compute {level=1}
1. Find the content and the primitive part of $18x^4 - 12x^2 + 30$, of $-14x^3 + 21x - 35$ and of $20x^3 - 30x^2 + 45x$ in $\mathbb{Z}[x]$, with the sign convention of @sec:pring-content.
2. Write $\tfrac34 x^2 - \tfrac12 x + \tfrac56$ as $c f_1$ with $c \in \mathbb{Q}$ and $f_1$ primitive in $\mathbb{Z}[x]$.
:::

::: exercise exr:pring-rational-roots-find {level=1}
Use @alg:pring-rational-roots to find all rational roots of $2x^4 - x^3 - 8x^2 + x + 6$ and of $3x^3 - x^2 + 3x - 1$. Then factor both polynomials into irreducible elements of $\mathbb{Z}[x]$.
:::

::: exercise exr:pring-units-z4 {level=2}
Work in $(\mathbb{Z}/4)[x]$.

1. Show that $1 + 2x$ is a unit, and find its inverse.
2. Show that every polynomial $a_0 + a_1 x + a_2 x^2$ with $a_0 \in \{1, 3\}$ and $a_1, a_2 \in \{0, 2\}$ is a unit. How many units of degree at most $2$ does this give?
3. Explain why this does not contradict @prop:pring-units.
:::

::: exercise exr:pring-roots-z15 {level=2}
1. Find all roots of $x^2 - 1$ in $\mathbb{Z}/15$, and write $x^2 - 1$ as a product of two monic factors of degree $1$ in two different ways.
2. Explain the four roots by the roots of $x^2 - 1$ modulo $3$ and modulo $5$.
3. Which hypothesis of @thm:pring-roots fails for $\mathbb{Z}/15$?
:::

::: exercise exr:pring-content-product {level=2}
1. Let $f = 4x^2 + 6x + 2$ and $g = 9x + 6$. Compute $fg$, and check that $\operatorname{cont}(fg) = \operatorname{cont}(f) \operatorname{cont}(g)$.
2. Let $R$ be a UFD. Show that if $fg$ is primitive, then $f$ and $g$ are primitive.
3. Show that if $f$ is primitive and $g$ is monic, then $fg$ is primitive, without Gauss's lemma. Hint: look at the leading coefficient and at the first coefficient of $f$ that a given prime does not divide.
:::

::: exercise exr:pring-x4-plus-1 {level=2}
Show that $x^4 + 1$ is irreducible in $\mathbb{Z}[x]$ and in $\mathbb{Q}[x]$.

1. Show that it has no rational root.
2. Use @prop:pring-irreducible-over-fraction-field to reduce a factorization into two quadratics over $\mathbb{Q}$ to one of the form $(x^2 + ax + b)(x^2 + cx + d)$ with integers $a, b, c, d$.
3. Compare coefficients, and show that no integers satisfy the equations.
:::

::: exercise exr:pring-two-x {level=2}
1. Show that the ideal $(2, x)$ of $\mathbb{Z}[x]$ is the set of the polynomials with an even constant term.
2. Show that $(2, x)$ is not principal. Hint: a generator would divide $2$, so it would be a constant.
3. Show that $\mathbb{Z}[x]/(2, x) \cong \mathbb{F}_2$, so $(2, x)$ is maximal.
:::

::: exercise exr:pring-evaluation-kernel {level=2}
Find the kernel of each homomorphism, and prove your answer with division by a monic polynomial.

1. $\mathbb{Z}[x] \to \mathbb{Z}$, $f \mapsto f(3)$.
2. $\mathbb{Z}[x] \to \mathbb{Z}[i]$, $f \mapsto f(i)$.
3. $\mathbb{Q}[x] \to \mathbb{R}$, $f \mapsto f(\sqrt 2)$.

Which of the three images is a field?
:::

::: exercise exr:pring-gauss-proof {level=3}
Prove @thm:pring-gauss-lemma for $R = \mathbb{Z}$ without the quotient ring. Let $f = \sum a_i x^i$ and $g = \sum b_j x^j$ be primitive, and let $p$ be a prime. Let $i$ be the least index with $p \nmid a_i$, and let $j$ be the least index with $p \nmid b_j$. Show that $p$ does not divide the coefficient of $x^{i + j}$ in $fg$. Which property of $p$ does the proof use, and where does the proof of @sec:pring-gauss-lemma use the same property?
:::

::: exercise exr:pring-ufd-proof {level=3}
1. Write out the proof of @thm:pring-ufd for $R = \mathbb{Z}$, and point to each place where it uses Gauss's lemma.
2. In $F[x, y] = F[x][y]$, show that $y^2 - x^3$ is irreducible. Hint: a root $r$ in $F(x)$ would lie in $F[x]$, and then $2 \deg r = 3$.
3. Factor $x^3 y - x y^3$ into irreducible elements of $\mathbb{Q}[x, y]$.
:::

::: exercise exr:pring-pid-field {level=3}
Let $R$ be a domain.

1. Show that $R[x]/(x) \cong R$.
2. Show that if $R[x]$ is a PID, then $(x)$ is a maximal ideal, so $R$ is a field. Use @prop:ufd-pid-irreducible-maximal.
3. Conclude that $R[x]$ is a PID exactly when $R$ is a field.
4. Let $a \in R$ be nonzero and not a unit. Find an ideal of $R[x]$ that is not principal.
:::

::: exercise exr:pring-nilpotent-units {level=3}
Let $R$ be a commutative ring, and let $f = a_0 + a_1 x + \dots + a_n x^n$ in $R[x]$.

1. Show that if $a$ is nilpotent, then $1 + a$ is a unit of $R$. Hint: $(1 + a)(1 - a + a^2 - \cdots)$.
2. Show that if $a_0$ is a unit and $a_1, \dots, a_n$ are nilpotent, then $f$ is a unit of $R[x]$.
3. Conversely, let $f$ be a unit, with $fg = 1$. Show that $a_0$ is a unit. Then show by induction on $r$ that $a_n^{r + 1}$ times the coefficient of $x^{m - r}$ in $g$ is $0$, where $m = \deg g$. Deduce that $a_n$ is nilpotent, and finish by induction on $n$.
4. Check the result against @exr:pring-units-z4.
:::

::: exercise exr:pring-gauss-art42 {level=4 source=gauss1801}
In article 42 of the *Disquisitiones Arithmeticae*, Gauss proves the following. If two monic polynomials with rational coefficients have a product with integer coefficients, then both have integer coefficients. Read the article in a translation.

1. Deduce Gauss's statement from @thm:pring-gauss-lemma.
2. Deduce @thm:pring-gauss-lemma for $R = \mathbb{Z}$ from Gauss's statement.
3. Gauss's proof works with the powers of a prime in the denominators. Compare it with the proof of @exr:pring-gauss-proof.
:::

::: exercise exr:pring-lagrange {level=4 source=gauss1801}
In article 43 of the *Disquisitiones Arithmeticae*, Gauss proves that a congruence of degree $m$ modulo a prime $p$ has at most $m$ roots, and he credits the theorem to Lagrange.

1. Compare his proof with the proof of @thm:pring-roots for $R = \mathbb{F}_p$.
2. Use @eq:pring-fermat-product to prove Wilson's theorem: $(p - 1)! \equiv -1 \pmod p$.
3. Show that the bound fails modulo $8$ and modulo $15$, and say which step of the proof breaks.
:::

::: exercise exr:pring-content-compute-go {level=2 compute=true}
Use the package `zpoly` of @alg:pring-content and @alg:pring-rational-roots.

1. Take 1000 random pairs of polynomials of degree at most $6$ with coefficients between $-20$ and $20$. For each pair, check that $\operatorname{cont}(fg) = \operatorname{cont}(f) \operatorname{cont}(g)$.
2. Count how often a random polynomial of degree $4$ with coefficients between $-N$ and $N$ is primitive, for $N = 10$, $100$ and $1000$. Compare the counts with $0.964$, which is close to the chance that five random integers have no common prime factor.
3. Find all rational roots of $\prod_{k=1}^{8} (kx - (k + 1))$, and time the search.
:::

## Talk about it

- Over a field, the constants in a factorization are units, and nobody counts them. Over $\mathbb{Z}$ they are part of the factorization. Discuss with a friend why the content is needed in $\mathbb{Z}[x]$ but not in $\mathbb{Q}[x]$.
- The proof of Gauss's lemma reads a product modulo a prime. Explain to a friend why it is enough that $(R/(p))[x]$ is a domain, and why the proof fails modulo a number that is not prime.
- The rings $\mathbb{Z}[x]$ and $F[x, y]$ have unique factorization, but Bézout's identity fails in them. Talk about which proofs of F1 still work in these rings, and which need Bézout.
- A small project: list the monic polynomials of degree $2$ and $3$ over $\mathbb{Z}$ with coefficients between $-3$ and $3$, and sort them by the number of rational roots.
