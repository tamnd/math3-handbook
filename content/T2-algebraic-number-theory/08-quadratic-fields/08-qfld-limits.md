---
title: Where congruences stop
---

For $n = 5$ the primes $x^2 + ny^2$ are given by a congruence. For $n = 14$ the principal genus has two classes, those of $x^2 + 14y^2$ and $2x^2 + 7y^2$. Can a finer congruence separate them?

## The same residues

::: proposition prop:qfld-same-residues (Forms of one genus take the same residues) {lean="none: the proposition uses the genera of binary quadratic forms, which Mathlib does not have"}
Let $f$ and $g$ be forms in the same genus, and let $N \geq 1$. For each value $f(x, y)$ there is a value $g(x_1, y_1) \equiv f(x, y) \pmod N$.
:::

::: proof
Let $f$ be the form of the ideal $\mathfrak{a}$. By @thm:qfld-genus the class of $g$ is $[\mathfrak{a}]^+([\mathfrak{c}]^+)^2$ for some ideal $\mathfrak{c}$. The form of $\mathfrak{c}$ has a positive value prime to $N$, by the argument for $d$ in @sec:qfld-genus. So by @lem:qfld-values we may take $\mathfrak{c} \subseteq \mathcal{O}_K$ with $k = \operatorname{N}\mathfrak{c}$ prime to $N$. The class of $\mathfrak{c}$ is inverse to that of $\mathfrak{c}'$, so $g$ is equivalent to the form of $\mathfrak{b} = \mathfrak{a}\mathfrak{c}/\mathfrak{c}'$. This ideal has the norm $\operatorname{N}\mathfrak{a}$, and it contains $\mathfrak{a}\mathfrak{c} \supseteq \mathfrak{a}\mathfrak{c}\mathfrak{c}' = k\mathfrak{a}$.

Let $kl \equiv 1 \pmod N$ and let $\xi \in \mathfrak{a}$ be the element with $f(x, y) = \operatorname{N}(\xi)/\operatorname{N}\mathfrak{a}$. Then $kl\xi$ is in $\mathfrak{b}$. So $g$ takes the value $\operatorname{N}(kl\xi)/\operatorname{N}\mathfrak{b} = (kl)^2f(x, y) \equiv f(x, y) \pmod N$.
:::

So if a congruence shows that some value of $f$ is not a value of $g$, then $f$ and $g$ are in different genera. In this sense genus theory is the whole answer of congruences.

## Primes in the same class modulo 56

The proposition speaks about all values. For primes and the modulus $56$ a table is enough. Each residue of the principal genus belongs to primes of both forms.

| $p$ modulo $56$ | $1$ | $9$ | $15$ | $23$ | $25$ | $39$ |
|---|---|---|---|---|---|---|
| least prime $x^2 + 14y^2$ | $281$ | $233$ | $127$ | $23$ | $137$ | $151$ |
| least prime $2x^2 + 7y^2$ | $113$ | $401$ | $71$ | $79$ | $193$ | $263$ |

So no congruence modulo $56$ separates the primes of the two forms. No prime has both forms, because the classes of the two forms are different and each is its own inverse (@lem:qfld-values).

Something else does separate them. A prime $p \neq 2, 7$ has the form $x^2 + 14y^2$ exactly when
$$ \left(\frac{-14}{p}\right) = 1 \quad\text{and}\quad (x^2 + 1)^2 \equiv 8 \pmod p \ \text{ has a solution.} $$ {#eq:qfld-fourteen}
The first condition says that $p$ splits in $K$. The second one asks for a root of a polynomial of degree $4$ modulo $p$. This is a theorem of class field theory, and we state it without a proof [@cox2013]. We only test it. For $p = 23$ we have $8 \equiv 10^2$ and $10 - 1 = 3^2$, so $x = 3$ is a solution. For $p = 79$ the square roots of $8$ are $\pm 18$. The numbers $17$ and $-19$ are not squares modulo $79$, so there is no solution. This agrees with $23 = 3^2 + 14$ and $79 = 2 \cdot 6^2 + 7$.

::: check chk:qfld-limits
1. The primes $71$ and $127$ are in the same class modulo $56$. Find their forms.
2. Test @eq:qfld-fourteen for $p = 71$.
3. For $d = -20$ show that two forms in different genera take no common residue modulo $20$ that is prime to $20$. Why does this not contradict @prop:qfld-same-residues?
:::
