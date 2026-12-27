---
title: Exercises
---

::: exercise exr:acfm-resultant-values {level=1}
Let $K$ be a field of characteristic $\neq 2$ and $t \in K$. Use @prop:acfm-common-root to show that $x^2 - 1$ and $x^2 + t x + 1$ have a common root in $K$ exactly when $t^2 = 4$. Find the common root for $t = 2$ and for $t = -2$.
:::

::: exercise exr:acfm-neither {level=1}
Let $S = \{(x, y) \in \mathbb{C}^2 : x = 0 \vee y \neq 0\}$. Show that $S$ is definable, that $S$ is not the zero set of a set of polynomials, and that its complement is not such a zero set either.
:::

::: exercise exr:acfm-integers {level=1}
Show that $\mathbb{Z}$ is not a definable subset of the field $\mathbb{C}$, even with parameters.
:::

::: exercise exr:acfm-all-but-two {level=1}
1. Find a sentence $\sigma$ such that $\operatorname{ACF}_p \models \sigma$ for each prime $p \neq 2$ and $\operatorname{ACF}_2 \models \neg \sigma$. Is $\sigma$ true in $\mathbb{C}$?
2. Show that for each sentence $\sigma$ the set of primes $p$ with $\operatorname{ACF}_p \models \sigma$ is finite or cofinite.
:::

::: exercise exr:acfm-two-curves {level=2}
Eliminate $y$ from $\exists y \, (x^2 + y^2 = 1 \wedge x y = 1)$ over $\mathbb{C}$. Which real numbers $x$ satisfy the formula in $\mathbb{R}$?
:::

::: exercise exr:acfm-real-squares {level=2}
Show that the set of squares in $\mathbb{R}$ is definable and infinite with an infinite complement. Conclude that the theory of the field $\mathbb{R}$ does not eliminate quantifiers.
:::

::: exercise exr:acfm-one-variable {level=2}
Let $K$ be algebraically closed and $f, g_1, \dots, g_m \in K[x]$. Suppose that $f$ is $0$ at each common zero of the $g_i$. Prove without @thm:acfm-nullstellensatz that $f^e \in (g_1, \dots, g_m)$ for some $e$, and find the least $e$ that works for all such $f$, in terms of the roots of a greatest common divisor of the $g_i$.
:::

::: exercise exr:acfm-prime-points {level=2}
Let $k$ be a field and $P$ a prime ideal of $k[x_1, \dots, x_n]$. Show that there are an algebraically closed field $L \supseteq k$ and a point $a \in L^n$ with $P = \{f : f(a) = 0\}$.
:::

::: exercise exr:acfm-no-root-function {level=2}
Show that no function $s \colon \mathbb{C} \to \mathbb{C}$ with $s(x)^2 = x$ for all $x$ is definable, even with parameters.
:::

::: exercise exr:acfm-automorphisms {level=2}
Let $\sigma$ be an automorphism of the field $\mathbb{C}$ that is definable with parameters. Show that $\sigma$ is the identity. Hint: use @thm:acfm-functions and the rules $\sigma(x + 1) = \sigma(x) + 1$ and $\sigma(x^2) = \sigma(x)^2$.
:::

::: exercise exr:acfm-lines {level=2}
Let $K$ be algebraically closed. Each $v \in K^2 \setminus \{0\}$ gives the line $K v$ through $0$. Let $E$ relate two tuples $(v_1, \dots, v_n)$ and $(w_1, \dots, w_n)$ of points of $K^2$ if both give $n$ different lines and the same set of lines, or if neither does. Find a code in $K^{n + 1}$ for each class of $E$, and prove that it is a code.
:::

::: exercise exr:acfm-rational-cube {level=2}
Show that $x \mapsto x^3$ is a one to one map of $\mathbb{Q}$ that is not onto. Which step of the proof of @thm:acfm-ax-grothendieck needs an algebraically closed field?
:::

::: exercise exr:acfm-real-line {level=2}
Let $f \in \mathbb{R}[x]$ be such that $x \mapsto f(x)$ is one to one on $\mathbb{R}$. Show that $f$ is onto. Does the same hold for $\mathbb{Q}$?
:::

::: exercise exr:acfm-five {level=2 compute=true}
Use the package `acf`. For which primes $p < 50$ is $x \mapsto x^5 + x$ a bijection of $\mathbb{F}_p$? Then show by hand that this map is not one to one on $\overline{\mathbb{F}_p}$ for any $p$.
:::

::: exercise exr:acfm-onto-only {level=3}
Show that $x \mapsto x^2$ is onto $\mathbb{C}$ and not one to one. For $p$ odd it is onto $\overline{\mathbb{F}_p}$ and not one to one. Find the step where the proof of @thm:acfm-ax-grothendieck fails for "onto implies one to one".
:::

::: exercise exr:acfm-degree-one {level=3}
Let $f_1, \dots, f_r \in K[x]$ have degree at most $d \geq 1$ and no common zero in $\overline{K}$.

1. Show that there are $g_i \in K[x]$ of degree at most $d - 1$ with $\sum_i g_i f_i = 1$. Hint: divide by an $f_i$ of the largest degree.
2. Show that $d - 1$ is needed for $x^d$ and $x - 1$.
:::

::: exercise exr:acfm-fixed-point {level=3}
Let $G$ be a finite group of order $p^m$ with $p$ prime, and let $K$ be an algebraically closed field of characteristic $\neq p$. Let $G$ act on $K^n$ so that each $u \mapsto g u$ is a polynomial map. Show that some point of $K^n$ is fixed by all of $G$. Hint: count fixed points in $\mathbb{F}_q^n$ for some $q \equiv 1 \pmod p$.
:::

::: exercise exr:acfm-inverse-p {level=4}
Let $K$ be algebraically closed of characteristic $p > 0$, and let $f \colon K^n \to K^n$ be a one to one polynomial map with inverse $g$.

1. Show that there is $e \geq 0$ such that each map $y \mapsto g_j(y)^{p^e}$ is a polynomial map.
2. Find $e$ and $g$ for $f(x, y) = (x, y^p + x)$.
:::

::: exercise exr:acfm-lean {level=2 lean=true}
Prove in Lean the case $n = 1$ of @thm:acfm-ax-grothendieck. Start from this statement.

```lean
theorem surjective_of_injective_eval {K : Type*} [Field K] [IsAlgClosed K]
    (f : Polynomial K) (hf : Function.Injective fun x => f.eval x) :
    Function.Surjective fun x => f.eval x
```

*Hint.* For $c \in K$ show that $f - c$ has degree $\neq 0$, since otherwise $f(0) = f(1)$. Then use `IsAlgClosed.exists_root` and `Polynomial.eq_C_of_degree_eq_zero`.
:::

## Talk about it

- Your friend says: "A sentence true in $\mathbb{C}$ is true in all fields of large characteristic." What must the friend add? Look at @thm:acfm-lefschetz.
- Why does "one to one" pass from $\overline{\mathbb{F}_p}$ to the finite fields $F$ inside it, while "onto" does not?
- *Teach it.* Draw the cube tables of @fig:acfm-cubes, and explain to a friend how finite fields prove a theorem about $\mathbb{C}$.
- Project: Extend the package `acf` so that it eliminates a block of quantifiers $\exists x_1 \cdots \exists x_m$, and time it on random systems.
