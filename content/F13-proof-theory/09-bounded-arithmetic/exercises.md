---
title: Exercises
---

::: exercise exr:barm-five-lengths {level=1}
Find $|x|$ for $x = 0, 1, 17, 31, 1000$. Which of these numbers have the same value of $x \mathbin{\#} 1$?
:::

::: exercise exr:barm-seven {level=1}
Compute $7 \mathbin{\#} 7$ and its length. For which $y$ is $7 \mathbin{\#} y$ the same number?
:::

::: exercise exr:barm-four-growths {level=1}
For which of these functions $f$ is there a term $t(x)$ with the signs $0, S, +, \cdot, \#$ such that $f(x) \le t(x)$ for all $x$? Give the term, or say why there is none.

1. $(x + 1)^5$
2. $2^{|x|^3}$
3. $x^{|x|}$
4. $2^y$, where $y$ is the integer square root of $x$
:::

::: exercise exr:barm-thousand {level=1}
Write down the numbers through which polynomial induction goes on its way from 0 to 1000. How many steps are there? Which steps add one after the doubling?
:::

::: exercise exr:barm-smash-digit {level=2}
Show that $x \mathbin{\#} (2y + 1) = (x \mathbin{\#} y) \cdot (x \mathbin{\#} 1)$ for all $x$ and $y$. For which $x$ and $y$ is the same true with $2y$ in the place of $2y + 1$?
:::

::: exercise exr:barm-multiplication {level=2}
Define $x \cdot z$ by bounded recursion on notation from addition and basic functions. Give a bound with $\#$ and show that the cut-off never acts. Compute $6 \cdot 5$ with your definition.
:::

::: exercise exr:barm-no-smash {level=2}
Let $t(x)$ be a term with the signs $0, S, +, \cdot$ only.

1. Show that there is a number $c$ with $|t(x)| \le c \cdot |x| + c$ for all $x$.
2. Show that $t(x) < x \mathbin{\#} x$ for all $x$ that are large enough.
3. There is a bounded formula of $\mathsf{I}\Delta_0$ that says $y = x \mathbin{\#} x$ (you need not prove this). Does $\mathsf{I}\Delta_0$ prove that such a $y$ exists for each $x$?
:::

::: exercise exr:barm-mod-three {level=2}
Show in $\mathsf{I}\Delta_0$ that for each $x$ there are $q$ and $r \le 2$ with $x = 3q + r$. Write down a bounded formula for the induction. Then show that $q$ and $r$ are unique.
:::

::: exercise exr:barm-two-variables {level=2}
Let $\theta(x_1, x_2, y)$ be a bounded formula, and let $\mathsf{I}\Delta_0$ prove $\forall x_1 \, \forall x_2 \, \exists y \, \theta$. Show that there is a number $k$ such that for all natural numbers $a$ and $b$ some $y \le (a + b + 2)^k$ satisfies $\theta(a, b, y)$. Can the bound depend on $a$ only?
:::

::: exercise exr:barm-prime {level=2}

1. Write "$x$ is a prime number" as a $\Pi^b_1$ formula, with $\mathrm{rem}$. Check it for $x = 0$, $1$ and $2$.
2. Write "$x$ is a product of two prime numbers" as a bounded formula, with the formula of part 1. In which class is it by its form? In which class is it if there is a function sign for the test of primes?
:::

::: exercise exr:barm-one-quantifier {level=2}
Write each condition as a $\Sigma^b_1$ formula with one quantifier, by the method of @lem:barm-closure. Give the bound and a witness for the numbers in brackets.

1. $x$ is a square and $y$ is a cube ($x = 36$, $y = 27$).
2. $x$ is a square or $y$ is a cube ($x = 35$, $y = 27$).
3. There are $u \le x$ and $v \le u$ with $u^3 + v^3 = x$ ($x = 35$).
:::

::: exercise exr:barm-other-proofs {level=2}
Let $A$ be in $\Sigma^b_i$ with $i \ge 1$.

1. We want to prove polynomial induction for $A$ by ordinary induction on $y$ for the formula $\forall x \le y \, A(x)$. Write the proof down. In which class is this formula, and which theory $\mathsf{T}^j_2$ does the proof need?
2. Show that $\mathsf{T}^i_2$ also proves polynomial induction for each formula $C$ in $\Pi^b_i$. *Hint.* Suppose that $C(a)$ is false and go down.
:::

::: exercise exr:barm-needs-smash {level=3}
Let $\mathcal{C}_0$ be the set of functions that one gets as in @def:barm-bounded-recursion if one replaces the basic function $\#$ by $+$ and $\cdot$.

1. Show that for each $f$ in $\mathcal{C}_0$ there is a $c$ with $|f(\vec{x})| \le c \cdot (|x_1| + \dots + |x_k|) + c$.
2. Conclude that $\mathcal{C}_0 \ne \mathsf{FP}$. Where does your proof use the bound in the recursion?
3. Is each function in $\mathsf{FP}$ that has only the values 0 and 1 in $\mathcal{C}_0$? Why does part 1 not answer this question?
:::

::: exercise exr:barm-parikh-cuts {level=3}
Here is a second proof of @thm:barm-parikh. Take the calculus of @sec:frag-free-cut with the signs $0, S, +, \cdot$ and the induction rule for bounded formulas. Let the basic axioms have bounds for their quantifiers, and let $\Phi$ be the set of bounded formulas. We may write $\exists u \le s \, B$ as $\exists u \, (u \le s \wedge B)$.

1. Use @thm:frag-free-cut to get a derivation of $\exists y \, \theta(\vec{x}, y)$ in which each formula is $\exists y \, \theta(\vec{x}, y)$ or a bounded formula.
2. Show for each sequent $\Delta, \exists y \, \theta(\vec{x}, y)$ of this derivation that there is a term $t$ in its free variables such that $\mathsf{I}\Delta_0$ proves $\Delta, \exists y \le t \, \theta(\vec{x}, y)$. Go through the rules. What do you do with a variable that disappears in a rule for $\forall$ or in an induction?
:::

::: exercise exr:barm-shortest-witness {level=3}
Let $B(y)$ be an open formula, with parameters, and $t$ a term. Show in $\mathsf{S}^1_2$: if there is a $y \le t$ with $B(y)$, then there is one whose length is smallest, that is, $|y| \le |z|$ for all $z \le t$ with $B(z)$. *Hint.* Use polynomial induction on $w$ for a formula that says that there is a witness $y$ with $|y| \le |t| \mathbin{\dot{-}} |w|$. Why does your proof not give the smallest witness itself?
:::

::: exercise exr:barm-linear-memory {level=4}
Let $\varphi(x)$ be a bounded formula of $\mathsf{I}\Delta_0$. We show that a machine can decide whether $\varphi(x)$ is true with $O(n)$ cells of memory, where $n = |x| + 1$.

1. Show that there is a $k$, which depends only on $\varphi$, such that all values of variables and of terms that one meets in the evaluation of $\varphi(x)$ are at most $(x + 2)^k$. How many digits do they have?
2. Show that sums, products and comparisons of numbers with $m$ digits need only $O(m)$ cells.
3. Describe by induction on the formula a machine that finds the truth value. How many numbers must it remember at the same time?
4. Show that the machine makes at most $2^{d n}$ steps for some $d$.
5. What changes in parts 1 and 3 if $\varphi$ may contain the sign $\#$?
:::

::: exercise exr:barm-gcd-steps {level=2 compute=true}

1. Compute by hand the pairs $(r, s)$ of @ex:barm-gcd for $a = 99$ and $b = 37$, and the final equation $q' a = q b + g$ or $q b = q' a + g$.
2. Compute with the package `bounded` the rounds, the divisions and the steps for $99, 37$ and for $4181, 2584$. How far is the number of divisions from the bound $|a \cdot b|$?
:::

::: exercise exr:barm-lean-binary {level=2 lean=true}
Let `A` be a predicate on `ℕ` with `A 0`, and suppose that `A (x / 2)` implies `A x` for each `x`. Prove `∀ a, A a` in Lean by an ordinary induction, as in the proof of @prop:barm-s-in-t. Do not use strong induction or `Nat.binaryRec`. *Hint.* Use the numbers `a / 2 ^ (a - u)`.
:::
