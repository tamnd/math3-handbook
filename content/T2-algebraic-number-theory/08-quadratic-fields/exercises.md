---
title: Exercises
---

::: exercise exr:qfld-list {level=1}
Find all fundamental discriminants $d$ with $\lvert d \rvert \leq 20$, and name the field of each.
:::

::: exercise exr:qfld-split-23 {level=1}
How do the primes $2$, $3$, $5$ and $7$ split in $\mathbb{Q}(\sqrt{-23})$? For each prime that splits, give the form of a prime ideal above it.
:::

::: exercise exr:qfld-reduce {level=1}
Reduce the form $7x^2 + 11xy + 5y^2$. Find integers $x, y$ for which it has the value $1$.
:::

::: exercise exr:qfld-39 {level=1}
Find the class number of discriminant $-39$ and the structure of the group.
:::

::: exercise exr:qfld-norm-nine {level=2}
Find all integer solutions of $x^2 - 10y^2 = 9$ with the ideals of norm $9$ in $\mathbb{Z}[\sqrt{10}]$.
:::

::: exercise exr:qfld-six {level=2}
Let $p$ be a prime that does not divide $24$. Show that $p = x^2 + 6y^2$ has a solution exactly when $p \equiv 1$ or $7 \pmod{24}$. Which primes have the form $2x^2 + 3y^2$?
:::

::: exercise exr:qfld-sqrt-three {level=2}
Prove that $\mathbb{Q}(\sqrt 3)$ is a norm-Euclidean field.
:::

::: exercise exr:qfld-cycles-60 {level=2}
Find all reduced forms of discriminant $60$ and their cycles. What are $h^+(60)$ and $h(60)$? How many genera are there?
:::

::: exercise exr:qfld-narrow {level=2}
Prove @prop:qfld-narrow.
:::

::: exercise exr:qfld-lucky {level=2}
Prove with @thm:qfld-reduced that $h(-43) = h(-67) = h(-163) = 1$. What does @thm:qfld-rabinowitsch say for $q = 11$, $17$ and $41$?
:::

::: exercise exr:qfld-composition {level=3}
Prove @prop:qfld-composition. Hint: write the four products of the basis elements as $r + s\frac{\sqrt d}{2}$ and use @prop:idfn-quadratic-ideals.
:::

::: exercise exr:qfld-order-two {level=3}
Let $d < 0$ be a fundamental discriminant. Show that the class of a reduced form $[a, b, c]$ has order at most $2$ exactly when $b = 0$, $a = b$ or $a = c$.
:::

::: exercise exr:qfld-negative-unit {level=3}
Let $p \equiv 1 \pmod 4$ be a prime. Show that the fundamental unit of $\mathbb{Q}(\sqrt p)$ has norm $-1$, and that $h(p) = h^+(p)$ is odd.
:::

::: exercise exr:qfld-principal-genus {level=3}
Show that a prime $p$ is a value of a form of the principal genus of discriminant $-56$ exactly when $p = 2$, $p = 7$ or $p \equiv 1, 9, 15, 23, 25, 39 \pmod{56}$.
:::

::: exercise exr:qfld-5460 {level=3}
Let $d = -5460 = -4 \cdot 3 \cdot 5 \cdot 7 \cdot 13$. Show that every class of ideals has order at most $2$, and that $h(d) = 16$. Conclude that each genus has one class. Hint: use @prop:idfn-class-bound and look at the primes $p \leq 42$.
:::

::: exercise exr:qfld-real-euclidean {level=4 source=chatlanddavenport1950}
The norm-Euclidean real quadratic fields are the fields $\mathbb{Q}(\sqrt m)$ with
$$ m = 2, 3, 5, 6, 7, 11, 13, 17, 19, 21, 29, 33, 37, 41, 57, 73 . $$ {#eq:qfld-euclidean-list}
The proof is the work of many authors. Chatland and Davenport treated one of the last ranges of discriminants [@chatlanddavenport1950]. In 1952 Barnes and Swinnerton-Dyer removed $m = 97$ from the list, as Lemmermeyer tells in his history [@lemmermeyer1995]. Here we prove a part.

1. Let $m \equiv 3 \pmod 4$ be squarefree, and let $t$ be an odd integer with $5m < t^2 < 6m$. Show that $\mathbb{Q}(\sqrt m)$ is not norm-Euclidean. Hint: take $\xi = \frac tm\sqrt m$ and work modulo $8$.
2. Let $m \equiv 2 \pmod 4$ be squarefree, and let $t$ be an odd integer with $2m < t^2 < 3m$. Show that $\mathbb{Q}(\sqrt m)$ is not norm-Euclidean.
3. Conclude that a norm-Euclidean field $\mathbb{Q}(\sqrt m)$ with $m > 0$ and $m \equiv 2, 3 \pmod 4$ has $m \in \{2, 3, 6, 7, 11, 14, 19, 26, 35, 47, 59\}$.
:::

::: exercise exr:qfld-table {level=2 compute=true}
Write a program that computes the class numbers of all fundamental discriminants with $-10000 < d < 0$. How many discriminants are there? Which class numbers $1$, $2$ and $3$ occur, and how often? Which $d$ has the largest class number?
:::

::: exercise exr:qfld-lean {level=2 lean=true}
Prove that the units of $\mathbb{Z}[\sqrt{-5}]$ are $1$ and $-1$. In Mathlib the ring is `ℤ√(-5)`, and `Zsqrtd.norm_eq_one_iff'` connects units with the norm.

```lean
import Mathlib.NumberTheory.Zsqrtd.Basic
import Mathlib.Tactic.Linarith

example (x : ℤ√(-5)) : IsUnit x ↔ x = 1 ∨ x = -1 := by
  sorry
```
:::
