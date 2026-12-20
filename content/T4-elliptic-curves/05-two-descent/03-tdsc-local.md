---
title: Local tests
---

A rational point of $C_{d_1, d_2}$ is also a real point, and a point over each field $\mathbb{Q}_p$ of $p$-adic numbers. So a covering with no real point, or no point over some $\mathbb{Q}_p$, has no rational point. These tests are finite computations, and they rule out most candidates.

## Locally soluble coverings

::: definition def:tdsc-locally-soluble (Locally soluble)
A curve given by polynomial equations with rational coefficients is **locally soluble** if it has a point over $\mathbb{R}$ and a point over $\mathbb{Q}_p$ for every prime $p$.
:::

The proofs of @thm:tdsc-descent-hom and @prop:tdsc-covering-point use only the field operations. So they hold over $\mathbb{R}$ and over $\mathbb{Q}_p$. The covering $C_{d_1, d_2}$ has a point over $K = \mathbb{R}$ or $K = \mathbb{Q}_p$ exactly when $(d_1, d_2)$ lies in $\delta(E(K))$, the image of the descent map over $K$. Each such image is a group.

## The real test

Over $\mathbb{R}$ a class is a sign, so the real test asks for a real point $x$ with the signs of $x - e_1$ and $x - e_2$ given by $d_1$ and $d_2$. Take the curve $E_n : y^2 = x^3 - n^2x$ with $n > 0$, $e_1 = 0$, $e_2 = n$ and $e_3 = -n$. Its real points have $x \geq n$, on the branch, or $-n \leq x \leq 0$, on the oval, since $f(x) = x(x - n)(x + n) \geq 0$ exactly there. On the branch $x > 0$ and $x - n \geq 0$, so the signs are $(+, +)$, and $\delta(T_2) = (n, 2n^2)$ is positive too. On the oval $x \leq 0$ and $x - n < 0$, so the signs are $(-, -)$, as at $T_1$ and $T_3$.

So $C_{d_1, d_2}$ has a real point exactly when $d_1d_2 > 0$. This rules out half of the candidates of $E_n$ at once. @fig:tdsc-real-test shows why the other half fail. For signs $(+, -)$ or $(-, +)$ the three conditions on $x - e_1$, $x - e_2$ and $x - e_3$ ask for $x$ in an empty set.

::: figure fig:tdsc-real-test {fig=t4-tdsc-real-test width=0.95}
The real test on $y^2 = x^3 - 36x$. Top: the oval over $[-6, 0]$ and the branch over $[6, \infty)$. Below: for each sign pair $(d_1, d_2)$, the set of real $x$ where $x$, $x - 6$ and $x + 6$ have the signs of $d_1$, $d_2$ and $d_1d_2$. The pair $(+, +)$ gives $x > 6$, under the branch, and $(-, -)$ gives $-6 < x < 0$, under the oval. The pairs $(+, -)$ and $(-, +)$ give the empty set, so their coverings have no real point.
:::

## Squares in the $p$-adic numbers

We use four facts about $\mathbb{Q}_p$ [@gouvea1997, Chapter 3]. The valuation $v_p$ extends to $\mathbb{Q}_p$, with $v_p(\xi\eta) = v_p(\xi) + v_p(\eta)$. The $p$-adic integers $\mathbb{Z}_p$ are the $\xi$ with $v_p(\xi) \geq 0$, and the units $\mathbb{Z}_p^\times$ are those with $v_p(\xi) = 0$. Every $\xi \neq 0$ is $p^k\epsilon$ with $k = v_p(\xi)$ and $\epsilon$ a unit. Reduction modulo $p^j$ is a ring homomorphism $\mathbb{Z}_p \to \mathbb{Z}/p^j\mathbb{Z}$, with kernel $p^j\mathbb{Z}_p$.

::: proposition prop:tdsc-local-test (Squares in $\mathbb{Q}_p$)
Let $\xi = p^k\epsilon$ with $\epsilon \in \mathbb{Z}_p^\times$.

1. If $p$ is odd, $\xi$ is a square in $\mathbb{Q}_p$ if and only if $k$ is even and $\epsilon$ is a square modulo $p$.
2. If $p = 2$, $\xi$ is a square in $\mathbb{Q}_2$ if and only if $k$ is even and $\epsilon \equiv 1 \pmod 8$.

So $\mathbb{Q}_p^\times/\mathbb{Q}_p^{\times 2}$ has four elements for odd $p$ and eight for $p = 2$.
:::

::: proof
If $\xi = \eta^2$, then $k = 2v_p(\eta)$ is even, and $\epsilon$ is the square of the unit $\eta/p^{k/2}$. Reducing modulo $p$, or modulo 8, shows that $\epsilon$ is a square there. An odd square is $1$ modulo 8 by @prop:qres-mod-2k.

Conversely, let $k$ be even. It is enough to find a square root of $\epsilon$. For odd $p$, let $a$ be an integer with $a^2 \equiv \epsilon \pmod p$. Apply @thm:zn-hensel to $X^2 - c_j$, where $c_j$ is an integer with $c_j \equiv \epsilon \pmod{p^j}$. Since $p \nmid 2a$, this gives integers $a_j$ with $a_j^2 \equiv \epsilon \pmod{p^j}$. By the uniqueness in @thm:zn-hensel the lifts are compatible, so $a_{j+1} \equiv a_j \pmod{p^j}$. The $a_j$ form a Cauchy sequence for the $p$-adic distance, and its limit $\eta$ has $\eta^2 = \epsilon$.

For $p = 2$ and $\epsilon \equiv 1 \pmod 8$ start with $a_3 = 1$. If $a_j^2 \equiv \epsilon \pmod{2^j}$ with $j \geq 3$, then $a_j$ or $a_j + 2^{j-1}$ is a root modulo $2^{j+1}$, since $(a_j + 2^{j-1})^2 \equiv a_j^2 + 2^j \pmod{2^{j+1}}$. The limit is again a square root.

For the count: a class is fixed by $k \bmod 2$ and by the class of $\epsilon$. Modulo an odd $p$ there are two classes of units, squares and non-squares. Modulo 8 there are four, 1, 3, 5 and 7.
:::

For odd $p$ the class of $\epsilon$ is the Legendre symbol $\left(\frac{\epsilon}{p}\right)$ (@def:qres-legendre), and Euler's criterion computes it. For $p = 2$ it is $\epsilon \bmod 8$.

## Congruences that block a covering

To show that $C_{d_1, d_2}$ has no point over $\mathbb{Q}_p$, take a point $[u : v : w : t]$ and multiply the coordinates by a power of $p$. Then they lie in $\mathbb{Z}_p$ and not all of them are divisible by $p$. Call such a solution primitive. Its reduction modulo $p^j$ is a solution of the congruences with not all of $u, v, w, t$ divisible by $p$. So if the congruences modulo $p^j$ have no such solution, the covering has no $p$-adic point.

Here is the case that settles $n = 2$. The curve $E_2 : y^2 = x^3 - 4x$ has $e_1 = 0$, $e_2 = 2$, $e_3 = -2$, and the covering $C_{1,2}$ is
$$ u^2 - 2v^2 = 2t^2 , \qquad u^2 - 2w^2 = -2t^2 . $$
Take a primitive solution over $\mathbb{Z}_2$. The first equation makes $u^2$ even, so $u$ is even and $4 \mid u^2$. If $t$ were even, then $4 \mid 2v^2$ and $4 \mid 2w^2$, so $v$ and $w$ would be even, and the solution would not be primitive. So $t$ is odd. Then $2(t^2 + v^2) = u^2 \equiv 0 \pmod 4$ makes $v$ odd, and likewise $w$ is odd.

Now an odd square is 1 modulo 8 and an even one is 0 or 4. Adding the two equations gives $2u^2 = 2v^2 + 2w^2$, so $u^2 = v^2 + w^2 \equiv 2 \pmod 8$. No square is 2 modulo 8. So $C_{1,2}$ has no point over $\mathbb{Q}_2$, and none over $\mathbb{Q}$. @fig:tdsc-padic-test shows the same obstruction as a table of residues.

::: figure fig:tdsc-padic-test {fig=t4-tdsc-padic-test width=0.65}
The covering $C_{1,2}$ of $y^2 = x^3 - 4x$ modulo 8. Each cell is a pair of residues of $(u^2, t^2)$ modulo 8, among the squares 0, 1 and 4. A cell is shaded when $u^2 - 2t^2$ and $u^2 + 2t^2$ both lie in $\{0, 2\}$, the residues of $2v^2$ and $2w^2$. Only the cells $(0, 0)$ and $(0, 4)$ are shaded. In both, $u$ and $t$ are even, and then $v$ and $w$ are even as well.
:::

## The Hasse principle

A family of equations satisfies the **Hasse principle** if each locally soluble member has a rational point. For conics it holds. Let $a$, $b$, $c$ be nonzero integers, squarefree and pairwise coprime. By Legendre's result @thm:dio-legendre, $ax^2 + by^2 + cz^2 = 0$ has a rational point exactly when two conditions hold. First, $a$, $b$, $c$ do not all have the same sign. Second, $-bc$, $-ca$, $-ab$ are squares modulo $|a|$, $|b|$, $|c|$. These conditions are the real point and the $p$-adic points, written as congruences.

A 2-covering is not a conic, but the intersection of two quadrics. For such curves the Hasse principle can fail. When it fails, the local tests leave a candidate whose covering has no rational point, and descent cannot decide the rank. @sec:tdsc-selmer measures this failure.

## The grid of candidates

The local tests fit into a loop over the candidates. One more fact keeps the loop finite. For a prime $p$ outside $S \cup \{2\}$, every candidate passes the test at $p$, so only the primes of $S$ and 2 need testing [@silverman2009, Chapter X]. The same reference gives the size of the local image: $\delta(E(\mathbb{Q}_p))$ has 4 elements for odd $p$, and 8 for $p = 2$.

::: algorithm alg:tdsc-grid (The grid of candidates)
Input: distinct integers $e_1$, $e_2$, $e_3$.

1. List the candidates $(d_1, d_2)$ of @thm:tdsc-image-finite, and the set $S$.
2. Real test. Keep $(d_1, d_2)$ if some real $x$ with $f(x) \geq 0$ gives the signs of $d_1$ and $d_2$ to $\phi_1$ and $\phi_2$.
3. For each $p \in S \cup \{2\}$, compute $\delta(E(\mathbb{Q}_p))$. Try points with $x = a p^j$ for small integers $a$ and $j$, and test $f(x)$ for a square by @prop:tdsc-local-test. Close the images under products until the group has 4 or 8 elements.
4. Keep $(d_1, d_2)$ if its classes in $\mathbb{Q}_p^\times/\mathbb{Q}_p^{\times 2}$ lie in $\delta(E(\mathbb{Q}_p))$ for every $p$ of step 3.
5. Return the kept pairs.
:::

Every pair that the grid drops has a covering with no rational point. Every pair it keeps has a locally soluble covering. Step 3 needs the cited size, to know when it has found the whole local image.

::: check chk:tdsc-local
1. Which of the classes $3$, $-1$, $6$, $17$ are squares in $\mathbb{Q}_2$? Which of $2$, $-1$, $3$ are squares in $\mathbb{Q}_3$?
2. Does $C_{-1,1}$ of $y^2 = x^3 - 4x$ have a real point?
3. Why may we assume that a $p$-adic point of a covering has $u, v, w, t \in \mathbb{Z}_p$, not all divisible by $p$?
:::
