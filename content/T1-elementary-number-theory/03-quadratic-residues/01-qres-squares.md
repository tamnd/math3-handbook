---
title: Squares modulo a prime
---

Throughout the chapter, $p$ is an odd prime. The prime 2 is simple, since every integer is $\equiv 0$ or $1 \equiv 1^2$ modulo 2.

::: definition def:qres-residue (Quadratic residue)
Let $p$ be an odd prime and $a$ an integer with $p \nmid a$. Then $a$ is a **quadratic residue** modulo $p$ if the congruence $x^2 \equiv a \pmod p$ has a solution, and a **quadratic nonresidue** modulo $p$ if it has none.
:::

::: lean def:qres-residue
:::

The multiples of $p$ are neither residues nor nonresidues. Whether $a$ is a residue depends only on its class modulo $p$, so we list the classes $1, \dots, p - 1$. Modulo 13 the residues are 1, 3, 4, 9, 10, 12, as in @fig:qres-opening. Modulo 17 the squares of $1, \dots, 8$ are $1, 4, 9, 16, 8, 2, 15, 13$, so the residues are
$$
1, 2, 4, 8, 9, 13, 15, 16,
$$
and the nonresidues are 3, 5, 6, 7, 10, 11, 12, 14. In both cases half of the units are residues.

::: proposition prop:qres-half (Half of the units are squares)
Let $p$ be an odd prime. Among $1, \dots, p - 1$ there are exactly $(p - 1)/2$ quadratic residues, the classes of $1^2, 2^2, \dots, \bigl(\frac{p-1}{2}\bigr)^2$. Each residue $a$ has exactly two square roots modulo $p$, of the form $x$ and $-x$.
:::

::: proof
If $x^2 \equiv y^2 \pmod p$, then $p \mid (x - y)(x + y)$, so $y \equiv x$ or $y \equiv -x$ by Euclid's lemma. Since $p$ is odd, $x \not\equiv -x$ for $p \nmid x$, so each residue has exactly the two roots $\pm x$. Every unit is $\equiv \pm x$ for one $x$ with $1 \leq x \leq (p - 1)/2$. So the residues are the squares of these $x$, and they are different, since $x \not\equiv \pm y$ for two different $x, y$ in this range.
:::

The proof also says why the table of squares modulo 13 reads the same from both ends: $(p - x)^2 \equiv x^2$. To list the residues modulo $p$, square only $1, \dots, (p - 1)/2$.

## Residues and primitive roots

A primitive root sorts the units into residues and nonresidues at once. Let $g$ be a primitive root modulo $p$ (@thm:ord-primitive-p). Every unit is $g^k$ for one $k$ with $0 \leq k < p - 1$, its index.

::: proposition prop:qres-even-index (Residues are the even powers)
Let $g$ be a primitive root modulo the odd prime $p$. The unit $g^k$ is a quadratic residue exactly when $k$ is even. As a consequence:

1. the product of two residues is a residue;
2. the product of a residue and a nonresidue is a nonresidue;
3. the product of two nonresidues is a residue.
:::

::: proof
The even powers $g^0, g^2, \dots, g^{p-3}$ are squares, and there are $(p - 1)/2$ of them. They are different, since $g$ has order $p - 1$. By @prop:qres-half there are exactly $(p - 1)/2$ residues, so these are all of them, and the odd powers are the nonresidues. Indices add when units are multiplied (@prop:ord-index-rules), and the sum of two indices is even exactly when both are even or both are odd.
:::

This is the case $k = 2$ of @thm:ord-power-residue. Modulo 13, 2 is a primitive root, and its powers are $1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7$. The even places give $1, 4, 3, 12, 9, 10$, the residues again. The third rule surprises at first: the nonresidues 2 and 5 modulo 13 have the product 10, a residue, since $6^2 = 36 \equiv 10$.

::: pitfall pit:qres-composite (The third rule needs a prime)
Modulo a composite number the third rule can fail. Modulo 15, the squares of the units are only 1 and 4. So 2 and 7 are not squares of units, and neither is their product 14. The rules hold modulo $p$ because the units are the powers of one primitive root, and half of them are squares.
:::

@fig:qres-pattern shows the residues for the primes below 60. Each row is half dark. For $p \equiv 1 \pmod 4$ each row reads the same from both ends, so $a$ and $p - a$ are both residues or both nonresidues. For $p \equiv 3 \pmod 4$ the two ends are opposite. @sec:qres-minus-one-two explains this: $-1$ is a residue exactly when $p \equiv 1 \pmod 4$, and $p - a \equiv (-1) \cdot a$. Apart from this symmetry, no pattern appears, and @sec:qres-sums returns to this.

::: figure fig:qres-pattern {fig=t1-qres-pattern width=0.95}
The quadratic residues modulo the odd primes $p < 60$. Row $p$ has a cell for each $a = 1, \dots, p - 1$, dark for a residue and pale for a nonresidue. The primes $p \equiv 1 \pmod 4$ are orange, and their rows are symmetric about the middle.
:::

::: check chk:qres-squares
1. List the quadratic residues modulo 11 and modulo 19.
2. Modulo 17, 3 is a primitive root. Which of 3, 9, 10 and 13 are residues? Use the powers $3^2 = 9$, $3^3 \equiv 10$ and $3^4 \equiv 13$.
3. Modulo 23, 5 is a nonresidue and 2 is a residue. Is 10 a residue? Is 25?
:::
