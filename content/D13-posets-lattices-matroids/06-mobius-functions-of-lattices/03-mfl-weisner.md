---
title: Weisner's theorem
---

The sum with five terms in @sec:mfl-opening is an instance of a rule that holds in every finite lattice. We state it for every target $z$ and not only for $\hat{1}$, since the proof gives this form at no cost, and @sec:mfl-crapo needs it.

## The theorem and its proof

::: theorem thm:mfl-weisner (Weisner's theorem) {lean="none: Mathlib has `IncidenceAlgebra.mu` and `IncidenceAlgebra.mu_toDual`, but not this theorem; planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Let $L$ be a finite lattice.

1. Let $a \in L$ with $a > \hat{0}$. Then for each $z \in L$,

    $$ \sum_{x \,:\, x \vee a = z} \mu(\hat{0}, x) = 0 . $$ {#eq:mfl-weisner}

2. Let $a \in L$ with $a < \hat{1}$. Then for each $w \in L$,

    $$ \sum_{x \,:\, x \wedge a = w} \mu(x, \hat{1}) = 0 . $$ {#eq:mfl-weisner-dual}
:::

The case $z = \hat{1}$ of part 1 is the form that people usually call **Weisner's theorem**: the values $\mu(\hat{0}, x)$ over the elements $x$ with $x \vee a = \hat{1}$ have the sum $0$. When $z \not\ge a$, no $x$ has $x \vee a = z$, and the sum in @eq:mfl-weisner is empty. The lattice with one element has no $a > \hat{0}$, so part 1 says nothing about it. The condition $a > \hat{0}$ is needed. For $a = \hat{0}$ and $z = \hat{0}$, the only $x$ with $x \vee \hat{0} = \hat{0}$ is $\hat{0}$, and the sum is $\mu(\hat{0}, \hat{0}) = 1$.

::: proof
Part 1. We compute in the dual Möbius algebra $A^{\vee}(L)$ of @def:mfl-mobius-algebra, where the product of two elements of $L$ is their join. Take the idempotent of @eq:mfl-idempotent-join for $x = \hat{0}$:

$$ f_{\hat{0}} = \sum_{x \in L} \mu(\hat{0}, x) \, x . $$

We compute the product $a \cdot f_{\hat{0}}$ in two ways. First, by the definition of the product,

$$ a \cdot f_{\hat{0}} = \sum_{x \in L} \mu(\hat{0}, x) \, (a \vee x) = \sum_{z \in L} \Bigl( \sum_{x \,:\, x \vee a = z} \mu(\hat{0}, x) \Bigr) z . $$

Second, $a = \sum_{y \ge a} f_y$ by the dual of part 2 of @prop:mfl-idempotents. So $a \cdot f_{\hat{0}} = \sum_{y \ge a} f_y \cdot f_{\hat{0}}$. Each $y \ge a$ is not $\hat{0}$, since $a > \hat{0}$. So each term $f_y \cdot f_{\hat{0}}$ is $0$, by orthogonality, and $a \cdot f_{\hat{0}} = 0$. The elements of $L$ form a basis of $A^{\vee}(L)$. So each coefficient in the first expression is $0$, and this is @eq:mfl-weisner.

Part 2. Apply part 1 to the dual lattice $L^{*}$. Its least element is $\hat{1}$, so the condition $a > \hat{0}$ in $L^{*}$ says $a < \hat{1}$ in $L$. The join in $L^{*}$ is the meet in $L$. By @eq:mfl-dual-mu, $\mu_{L^{*}}(\hat{1}, x) = \mu_L(x, \hat{1})$. So @eq:mfl-weisner for $L^{*}$ and $z = w$ is @eq:mfl-weisner-dual.
:::

The proof shows what happens. In the coordinates of the dual form of @prop:mfl-idempotents, for $A^{\vee}(L)$, the element $f_{\hat{0}}$ lives only at the coordinate $\hat{0}$, and each $a \ne \hat{0}$ is $0$ there. So their product is $0$, and the product is the sum in @eq:mfl-weisner.

## Computing with the theorem

To compute $\mu(\hat{0}, z)$ for $z > \hat{0}$, choose an atom $a \le z$. In @eq:mfl-weisner the term $x = z$ appears, since $z \vee a = z$, and every other $x$ with $x \vee a = z$ lies strictly below $z$. So

$$ \mu(\hat{0}, z) = - \sum_{x < z \,:\, x \vee a = z} \mu(\hat{0}, x) . $$ {#eq:mfl-weisner-recursion}

This is a recursion like @eq:mob-recursion, with fewer terms. The function `MuWeisner` of `examples/D13/mobiuslat` uses it. It goes through the elements $z$ in a linear extension, picks an atom $a$ below $z$, and sums:

```go file=examples/D13/mobiuslat/mobiuslat.go region=weisner
var sum int64
for y := range L.N {
    if y != x && L.Leq[y][x] && L.Join[y][a] == x {
        sum += m[y]
    }
}
m[x] = -sum
```

Here `x` is the element $z$ of @eq:mfl-weisner-recursion and `m[y]` holds $\mu(\hat{0}, y)$. The tests check part 1 of @thm:mfl-weisner for each $a > \hat{0}$ and each $z$, and part 2 for each $a < \hat{1}$ and each $w$, on all lattices with at most 7 elements.

::: example ex:mfl-boolean-weisner (Subsets)
Let $n \ge 1$, and take the Boolean lattice $B_n$ of the subsets of $[n]$, with the atom $a = \{n\}$. A set $x$ has $x \cup \{n\} = [n]$ exactly when $x = [n]$ or $x = [n - 1]$. So @eq:mfl-weisner-recursion has one term:

$$ \mu(\varnothing, [n]) = -\mu(\varnothing, [n - 1]) . $$

The interval $[\varnothing, [n - 1]]$ is the lattice $B_{n-1}$, and $\mu(\varnothing, \varnothing) = 1$. By induction $\mu(\varnothing, [n]) = (-1)^n$, as in @thm:mob-boolean.
:::

::: example ex:mfl-divisor-weisner (Divisors)
Let $m > 1$, take the divisor lattice $D_m$, and choose a prime $p$ that divides $m$. The join is the least common multiple, and the condition $x \vee p = m$ reads $\operatorname{lcm}(x, p) = m$. If $p^2$ divides $m$, then this forces $x$ to have the same exponent of each prime as $m$, and so $x = m$. Then @eq:mfl-weisner-recursion has no term, and $\mu(1, m) = 0$. If $p^2$ does not divide $m$, then $x = m$ or $x = m/p$, and $\mu(1, m) = -\mu(1, m/p)$. By induction $\mu(1, m) = (-1)^r$ when $m$ is a product of $r$ different primes, as in @thm:mob-divisor.
:::

For the partition lattice $\Pi_4$ and $a = 12$, @eq:mfl-weisner-recursion is the sum with five terms of @sec:mfl-opening. @exr:mfl-partitions and @exr:mfl-subspaces find $\mu$ of $\Pi_n$ and of the subspaces of $\mathbb{F}_p^n$ in the same way.

Part 2 works from the top down. In $N_5$, with the names of @ex:mfl-pentagon-algebra, take $a = b$ and $w = \hat{0}$. The elements $x$ with $x \wedge b = \hat{0}$ are $\hat{0}$, $a$ and $c$, so @eq:mfl-weisner-dual says $\mu(\hat{0}, \hat{1}) + \mu(a, \hat{1}) + \mu(c, \hat{1}) = 1 + 0 - 1 = 0$.

::: check chk:mfl-weisner

1. Use part 1 of @thm:mfl-weisner in $N_5$ with the atom $b$ to find $\mu(\hat{0}, \hat{1})$.
2. Use @eq:mfl-weisner-recursion in the divisor lattice $D_{12}$ with the atom $2$ and with the atom $3$. Do the two choices give the same value?
3. Check part 2 of @thm:mfl-weisner in $N_5$ with $a = c$ and $w = \hat{0}$.
:::
