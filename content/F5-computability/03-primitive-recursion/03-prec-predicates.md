---
title: "Primitive recursive predicates"
---

A test, such as "is $x$ prime?", is a function with the values $0$ and $1$. Chapter 1 called a set decidable when its indicator function is computable (@def:rgm-decidable). This section asks which tests are primitive recursive, and finds that the usual tests of number theory are, together with a bounded form of search.

::: definition def:prec-bounded-minimization (Primitive recursive predicate, bounded minimization)
A predicate $P \subseteq \mathbb{N}^k$ is a **primitive recursive predicate** when its indicator function $\chi_P$, with $\chi_P(x) = 1$ when $P(x)$ holds and $\chi_P(x) = 0$ otherwise, is primitive recursive.

For a predicate $P \subseteq \mathbb{N}^{k + 1}$, the **bounded minimization** of $P$ is the function
$$ \mu y \le z \, [P(x, y)] = \begin{cases} \text{the least } y \le z \text{ with } P(x, y) & \text{if there is one,} \\ z + 1 & \text{otherwise,} \end{cases} $$
of the $k + 1$ arguments $x$ and $z$.
:::

::: lean def:prec-bounded-minimization
:::

Bounded minimization is a search that stops at $z$ at the latest, so it always has a value. The value $z + 1$ reports that the search failed. Chapter 4 drops the bound, and then a search may run for ever.

## The closure rules

::: theorem thm:prec-closure (Closure rules) {lean="none: the proof is long and is left to a later pass"}
Let $f \colon \mathbb{N}^{k + 1} \to \mathbb{N}$ and $b \colon \mathbb{N}^k \to \mathbb{N}$ be primitive recursive functions, and let $P, Q$ be primitive recursive predicates.

1. The bounded sum $\sum_{y < z} f(x, y)$ and the bounded product $\prod_{y < z} f(x, y)$ are primitive recursive functions of $x$ and $z$.
2. The predicates $\neg P$, $P \wedge Q$ and $P \vee Q$, and the relations $x = y$, $x < y$ and $x \le y$, are primitive recursive.
3. The predicates $\exists y < z \, P(x, y)$ and $\forall y < z \, P(x, y)$ of $x$ and $z$ are primitive recursive, and so are the forms with $y \le z$.
4. Definition by cases: if $P_1, \dots, P_n \subseteq \mathbb{N}^k$ are primitive recursive predicates, of which each $x$ satisfies exactly one, and $f_1, \dots, f_n$ are primitive recursive, then the function equal to $f_i(x)$ when $P_i(x)$ holds is primitive recursive.
5. The bounded minimization $\mu y \le z \, [P(x, y)]$ is primitive recursive, and so is $x \mapsto \mu y \le b(x) \, [P(x, y)]$.
:::

::: proof
1. Let $s(x, z) = \sum_{y < z} f(x, y)$. Then $s(x, 0) = 0$ and $s(x, z + 1) = s(x, z) + f(x, z)$, a primitive recursion. The product is the same with $1$ at the start and a product in the step.
2. $\chi_{\neg P} = 1 \mathbin{\dot -} \chi_P$, $\chi_{P \wedge Q} = \chi_P \cdot \chi_Q$, and $P \vee Q$ is $\neg(\neg P \wedge \neg Q)$. The relation $x = y$ has the indicator $\overline{\operatorname{sg}}(|x - y|)$, the relation $x < y$ has $\operatorname{sg}(y \mathbin{\dot -} x)$, and $x \le y$ is $x < y \vee x = y$. All of these are compositions of functions of @prop:prec-arithmetic.
3. $\exists y < z \, P(x, y)$ has the indicator $\operatorname{sg}\bigl(\sum_{y < z} \chi_P(x, y)\bigr)$, and $\forall y < z \, P(x, y)$ has the indicator $\prod_{y < z} \chi_P(x, y)$. For $y \le z$, replace $z$ by $z + 1$.
4. The function is $\sum_{i = 1}^{n} f_i(x) \cdot \chi_{P_i}(x)$, since $\chi_{P_i}(x)$ is $1$ for the one $i$ with $P_i(x)$ and $0$ for the others.
5. We claim that
$$ \mu y \le z \, [P(x, y)] = \sum_{w \le z} \prod_{y \le w} \bigl(1 \mathbin{\dot -} \chi_P(x, y)\bigr). $$ {#eq:prec-mu-sum}
The product for $w$ is $1$ when no $y \le w$ satisfies $P(x, y)$, and $0$ otherwise. If $y_0$ is the least $y \le z$ with $P(x, y)$, the product is $1$ exactly for $w < y_0$, so the sum is $y_0$. If there is no such $y$, every product is $1$ and the sum is $z + 1$. By parts 1 and 2 the right side is primitive recursive. For the bound $b(x)$, compose with $b$.
:::

The rules let us write primitive recursive definitions in the language of everyday mathematics: connectives, quantifiers with a bound, cases and "the least $y$ up to a bound such that". The bounded formulas of F2 (@def:pa-delta-zero) are built from the atomic formulas $s = t$ and $s < t$ by the connectives and the bounded quantifiers $\exists y < t$ and $\forall y < t$. A term $t$ of arithmetic denotes a composition of $0$, the successor, $+$ and $\cdot$, so it is primitive recursive, and a bound $t$ is a primitive recursive bound $b(x)$. So by parts 2 and 3, every set that a bounded formula defines in $\mathbb{N}$ is a primitive recursive predicate.

## Division and the primes

For $d \ge 1$, the quotient and the remainder of $x$ by $d$ are
$$ \operatorname{quot}(x, d) = \mu q \le x \, [\, x < (q + 1) \cdot d \,], \qquad \operatorname{rem}(x, d) = x \mathbin{\dot -} d \cdot \operatorname{quot}(x, d), $$
since $q = \operatorname{quot}(x, d)$ is the least $q$ with $x < (q + 1)d$, and it is at most $x$. For $d = 0$ these formulas give $x + 1$ and $x$; any fixed choice would do. With them, $d \ge 1$ divides $x$ exactly when $\operatorname{rem}(x, d) = 0$.

::: proposition prop:prec-nth-prime (Primes) {lean="none: Mathlib has no proof that the n-th prime is primitive recursive"}
The following are primitive recursive:

1. the predicate "$x$ is prime";
2. the function $n \mapsto p_n$, where $p_0 = 2$, $p_1 = 3$, $p_2 = 5, \dots$ lists the primes in increasing order;
3. the exponent $\operatorname{ex}(p, x)$ of $p$ in $x$, the largest $e$ such that $p^e$ divides $x$, for $p \ge 2$ and $x \ge 1$, and $0$ when $x = 0$ or $p \le 1$.
:::

::: proof
1. $x$ is prime exactly when $x \ge 2$ and $\forall d < x \, [\, d \le 1 \vee \operatorname{rem}(x, d) \ne 0 \,]$. This is a bounded quantifier over primitive recursive predicates.
2. Let $p$ be prime. Every prime $q \le p$ divides $p!$, so it leaves the remainder $1$ on $p! + 1$. The number $p! + 1 \ge 2$ has a prime factor, and it is not one of those, so it is a prime larger than $p$ and at most $p! + 1$. So the next prime after $p$ is
$$ \operatorname{next}(p) = \mu y \le p! + 1 \, [\, y > p \wedge y \text{ prime} \,], $$
a bounded minimization with a primitive recursive bound. Then $p_0 = 2$ and $p_{n + 1} = \operatorname{next}(p_n)$, the recursion $\operatorname{Rec}(2, g)$ with $g(n, p) = \operatorname{next}(p)$.
3. For $p \ge 2$ and $x \ge 1$, we have $p^e > e$, so $p^{x + 1}$ does not divide $x$, and the exponent is at most $x$. So $\operatorname{ex}(p, x) = \mu e \le x \, [\, \operatorname{rem}(x, p^{e + 1}) \ne 0 \,]$, and a definition by cases sets the value $0$ when $x = 0$ or $p \le 1$.
:::

@fig:prec-bounded draws the search for $\operatorname{next}(7)$. The bound $7! + 1 = 5041$ is far above the answer $11$, but the bound only has to exist: the search stops at the first hit.

::: figure fig:prec-bounded {fig=f5-prec-bounded width=1.0}
The bounded minimization $\mu y \le 7! + 1 \, [\, y > 7 \wedge y \text{ prime} \,]$ as a scan of $y = 0, 1, 2, \dots$. The primes $2$, $3$, $5$ and $7$ fail the test $y > 7$, the numbers $8$, $9$ and $10$ are not prime, and the scan stops at $11$. The scan would reach the bound $5041 = 71^2$ only if every smaller $y$ failed; its prime factor $71$ is larger than $7$, as the proof of @prop:prec-nth-prime promises.
:::

## Codes are primitive recursive

Chapter 1 coded a pair by $\pi(m, n) = T(m + n) + n$ (@eq:rgm-pairing), and a finite sequence by
$$ \operatorname{code}() = 0, \qquad \operatorname{code}(a_1, \dots, a_k) = 1 + \pi(a_1, \operatorname{code}(a_2, \dots, a_k)), $$
with the length $\operatorname{lh}(z)$ and the entries $\operatorname{entry}(z, i)$ (@thm:rgm-sequence-coding). Chapter 1 proved that these functions are computable. They are primitive recursive too, which is what Chapter 4 and Chapter 9 need.

::: proposition prop:prec-coding (Coding is primitive recursive) {lean="none: the proof needs the n-th prime as a primitive recursive function, which this library has not stated yet"}
The pairing $\pi$, its components $\pi_1$ and $\pi_2$, the function $\operatorname{cons}(a, z) = 1 + \pi(a, z)$, the functions $(a_1, \dots, a_k) \mapsto \operatorname{code}(a_1, \dots, a_k)$ for each $k \ge 1$, the length $\operatorname{lh}$ and the entries $\operatorname{entry}$ are primitive recursive.
:::

::: proof
$T(d) = \operatorname{quot}(d(d + 1), 2)$, so $\pi$ is primitive recursive. Since $T(m + n) \ge m + n$, both $m$ and $n$ are at most $\pi(m, n)$. So
$$ \pi_1(z) = \mu m \le z \, [\, \exists n \le z \;\, \pi(m, n) = z \,], \qquad \pi_2(z) = \mu n \le z \, [\, \exists m \le z \;\, \pi(m, n) = z \,]. $$
Then $\operatorname{cons}$ is a composition, and $\operatorname{code}(a_1, \dots, a_k) = \operatorname{cons}(a_1, \operatorname{cons}(a_2, \dots \operatorname{cons}(a_k, 0) \dots))$ is a composition of $k$ copies of $\operatorname{cons}$.

For the decoding, let $\operatorname{hd}(z) = \pi_1(z \mathbin{\dot -} 1)$ and $\operatorname{tl}(z) = \pi_2(z \mathbin{\dot -} 1)$. If $z = \operatorname{code}(a_1, \dots, a_k)$ with $k \ge 1$, then $z - 1 = \pi(a_1, \operatorname{code}(a_2, \dots, a_k))$, so $\operatorname{hd}(z) = a_1$ and $\operatorname{tl}(z) = \operatorname{code}(a_2, \dots, a_k)$. Let $\operatorname{tl}^{(i)}$ be $\operatorname{tl}$ applied $i$ times, the primitive recursion $t(z, 0) = z$, $t(z, i + 1) = \operatorname{tl}(t(z, i))$. For $i < k$, $\operatorname{tl}^{(i)}(z)$ is the code of the nonempty sequence $(a_{i + 1}, \dots, a_k)$, which is at least $1$, and $\operatorname{tl}^{(k)}(z) = 0$. Since $\operatorname{cons}(a, w) > w$, the code $z$ is at least $k$. So
$$ \operatorname{lh}(z) = \mu i \le z \, [\, \operatorname{tl}^{(i)}(z) = 0 \,], $$
and $\operatorname{entry}(z, i)$ is $\operatorname{hd}(\operatorname{tl}^{(i - 1)}(z))$ when $1 \le i \le \operatorname{lh}(z)$ and $0$ otherwise, a definition by cases.
:::

F2 numbered the formulas of arithmetic (@def:inc-godel-number), and checked by bounded loops whether a number codes a formula or a derivation. Its codes are products of powers of primes, with the primes counted from $p_1 = 2$ as in Chapter 1, one place later than here. With @thm:prec-closure, @prop:prec-nth-prime and @prop:prec-coding, each such check is a primitive recursive predicate. This is the form in which Gödel used it, and Chapter 9 comes back to it.

::: check chk:prec-predicates
1. Compute $\mu y \le 10 \, [\, y^2 > 30 \,]$ and $\mu y \le 4 \, [\, y^2 > 30 \,]$.
2. Use @eq:prec-mu-sum to compute $\mu y \le 3 \, [\, y \ge 2 \,]$ as a sum of products.
3. Compute $\pi_1(7)$, $\pi_2(7)$, and $\operatorname{lh}(z)$ for $z = \operatorname{code}(1, 0)$.
:::
