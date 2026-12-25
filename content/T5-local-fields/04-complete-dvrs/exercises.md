---
title: Exercises
---

::: exercise exr:lcdv-teichmuller-seven {level=1}
Compute the Teichmüller representative $[3]$ in $\mathbb{Z}_7$ modulo $7^3$, and its first three digits. What is $[3]^3$?
:::

::: exercise exr:lcdv-ten {level=1}
What is the exponent of $3$ in $10^{3^n} - 1$ for each $n \geq 0$? What does this say about the digits of $\frac1{3^{n + 2}}$ in base ten?
:::

::: exercise exr:lcdv-squares-five {level=1}
Find representatives of $\mathbb{Q}_5^\times$ modulo squares. In which classes are $-1$, $3$, $30$ and $\frac{4}{45}$?
:::

::: exercise exr:lcdv-cubes-seven {level=1}
What is the index of the cubes in $\mathbb{Q}_7^\times$? Give representatives of all classes.
:::

::: exercise exr:lcdv-log-two {level=2}
1. Show that the logarithm of $\mathbb{Q}_2$ maps $1 + 4\mathbb{Z}_2$ bijectively onto $4\mathbb{Z}_2$.
2. What is the image of $1 + 2\mathbb{Z}_2$, and how many elements has the preimage of a point?
:::

::: exercise exr:lcdv-exp-p {level=2}
Show that $\exp(p) \equiv 1 + p + \frac{p^2}2 \pmod{p^3}$ for each prime $p \geq 5$. What is $\exp(3)$ in $\mathbb{Q}_3$ modulo $27$?
:::

::: exercise exr:lcdv-roots-of-unity {level=2}
Find all roots of unity in $\mathbb{Q}_2$ and in $\mathbb{Q}_3$. For which primes $p$ and $l$ does $\mathbb{Q}_p$ contain an element of order $l$ in $\mathbb{Q}_p^\times$?
:::

::: exercise exr:lcdv-teichmuller-sum {level=2}
Let $K$ be a local field of characteristic $0$ with $p$ odd, and let $a, b \in k$ be such that $a$, $b$ and $a + b$ are not $0$.

1. Show that $[-a] = -[a]$, and that $[1] + [2] \neq [3]$ in $\mathbb{Z}_5$.
2. Show that $[1] + [2] = [3]$ in $\mathbb{Z}_7$.
3. Show that $[a] + [b] = [a + b]$ holds if and only if $b/a$ has the order $3$ in $k^\times$. Compare complex absolute values.
:::

::: exercise exr:lcdv-binomial {level=2}
Let $u \in U_K^{(1)}$ with $k$ of characteristic $p$, and let $a \in \mathbb{Z}_p$. Put $\binom an = \frac{a(a - 1) \cdots (a - n + 1)}{n!}$.

1. Show that $\binom an \in \mathbb{Z}_p$ and that $u^a = \sum_{n \geq 0} \binom an(u - 1)^n$.
2. Compute $6^{1/2}$ in $\mathbb{Z}_5$ modulo $125$ with this series, and test the result.
:::

::: exercise exr:lcdv-finite-index {level=2}
Let $K$ be a local field of characteristic $0$. Show that each subgroup of finite index in $U_K$ is open, and that the same holds for $K^\times$.
:::

::: exercise exr:lcdv-finite-index-p {level=3}
Let $K = \mathbb{F}_q((t))$. Show that $U_K^{(1)}$ has a subgroup of index $p$ that is not open. Use linear algebra over $\mathbb{F}_p$ for the quotient by the $p$-th powers.
:::

::: exercise exr:lcdv-iwasawa-log {level=3}
Let $K$ be a local field of characteristic $0$, and let $\lambda \in K$.

1. Show that there is exactly one homomorphism $\log_\lambda: K^\times \to K$ that is the logarithm on $U_K^{(1)}$ and has $\log_\lambda(p) = \lambda$.
2. Find the kernel of $\log_0$.
3. Compute $\log_0(10)$ in $\mathbb{Q}_5$ modulo $25$.
:::

::: exercise exr:lcdv-degree-p {level=3}
Let $p$ be an odd prime, and let $\alpha$ and $\beta$ be elements of an extension of $\mathbb{Q}_p$ with $\alpha^p = 1 + p$ and $\beta^p = p$.

1. Show that $\mathbb{Q}_p(\alpha)$ and $\mathbb{Q}_p(\beta)$ have degree $p$ over $\mathbb{Q}_p$.
2. Show that these fields are not isomorphic over $\mathbb{Q}_p$. Adjoin the $p$-th roots of unity, use Kummer theory, and take a norm.
:::

::: exercise exr:lcdv-gaussian-units {level=3}
Let $K = \mathbb{Q}_2(i)$ with the uniformizer $\pi = 1 + i$.

1. Show that $U_K = U_K^{(1)} \cong \mathbb{Z}/4 \times \mathbb{Z}_2^2$.
2. Show that the squares of units have the index $8$ in $U_K$, and that $U_K^{(5)}$ consists of squares.
3. Show that each unit is $i^a(2 + i)^b5^c$ with exactly one $a \in \mathbb{Z}/4$ and exactly one pair $b, c \in \mathbb{Z}_2$.
:::

::: exercise exr:lcdv-other-coefficient-field {level=3}
1. Let $k = \mathbb{Q}(s)$ with an indeterminate $s$. Find a coefficient field of $k[[t]]$ that is not the field of constant series.
2. Let $k$ be algebraic over $\mathbb{Q}$. Show that $k[[t]]$ has only one coefficient field.
:::

::: exercise exr:lcdv-leopoldt {level=4 source=washington1997}
Let $F$ be a real quadratic number field, $E$ the group of units of its ring of integers, and $p$ a prime. Let $E_1 \subseteq E$ be the subgroup of the units that lie in $U_v^{(1)} = U_{F_v}^{(1)}$ for each place $v$ of $F$ over $p$. Leopoldt's conjecture for $F$ and $p$ says that the closure of $E_1$ in the $\mathbb{Z}_p$-module $\prod_{v \mid p} U_v^{(1)}$ has the same rank over $\mathbb{Z}_p$ as $E$ has over $\mathbb{Z}$.

1. Show that $E_1$ has finite index in $E$.
2. Let $\varepsilon \in E_1$ with $\varepsilon \neq \pm1$. Show that $\log\varepsilon \neq 0$ in $F_v$, and prove the conjecture in this case.
3. For a number field with $E$ of rank $2$, which statement on $\varepsilon_1, \varepsilon_2 \in E_1$ would you have to prove? Why does the argument of part 2 not give it?
:::

::: exercise exr:lcdv-compute-index {level=2 compute=true}
Make a table of the index of the $m$-th powers in $K^\times$ for $m = 2, \dots, 6$ and the ten fields
$$ \mathbb{Q}_2 , \; \mathbb{Q}_3 , \; \mathbb{Q}_5 , \; \mathbb{Q}_7 , \; \mathbb{Q}_2(i) , \; \mathbb{Q}_2(\sqrt5) , \; \mathbb{Q}_3(\sqrt{-3}) , \; \mathbb{Q}_3(\sqrt3) , \; \mathbb{F}_4((t)) , \; \mathbb{F}_9((t)) . $$
Which data of $K$ do you need? Test the rows of $\mathbb{Q}_p$ by a count of the powers modulo $p^N$. How large must $N$ be?
:::

::: exercise exr:lcdv-lean-dvr {level=2 lean=true}
In Lean with Mathlib, prove that each nonzero `x : ℤ_[p]` has the form `u * p ^ n` with a unit `u`, and conclude that `ℤ_[p]` is a discrete valuation ring. Use `PadicInt.unitCoeff_spec` and `IsDiscreteValuationRing.ofHasUnitMulPowIrreducibleFactorization`.
:::

::: lean exr:lcdv-lean-dvr
:::

## Talk about it

- Explain to a friend why $\log(-1) = 0$ in $\mathbb{Q}_2$ gives a statement on ordinary fractions. Test it for the first ten partial sums.
- The fields $\mathbb{Q}_p$ and $\mathbb{F}_p((t))$ have the same tree of discs. Name three differences that you can see in the group of units.
- Which digits of $\mathbb{Z}_p$ would you choose for a computer, and which for a proof? What does each choice make easy?
- Project: draw the map $u \mapsto u^p$ on the units of $\mathbb{Z}_p$ modulo $p^4$ as a graph with arrows, for $p = 2, 3, 5$. Where do you see the roots of unity, the levels and the index of the $p$-th powers?
