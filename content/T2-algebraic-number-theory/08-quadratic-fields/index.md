---
title: Quadratic fields
---

Which primes have the form $x^2 + 5y^2$? The prime $29 = 3^2 + 5 \cdot 2^2$ has it, and so do $41$, $61$, $89$ and $101$. The primes $3$, $7$, $23$, $43$ and $47$ do not, although $-5$ is a square modulo each of them. They have another form, $2x^2 + 2xy + 3y^2$. For example $7 = 2 + 2 + 3$ and $23 = 2 \cdot 4 - 2 \cdot 2 \cdot 3 + 3 \cdot 9$. @fig:qfld-opening shows the primes in the classes modulo $20$, and the two kinds never share a column.

::: figure fig:qfld-opening {fig=t2-qfld-opening width=0.95}
The primes below $200$ that are prime to $20$, each in the column of its residue modulo $20$. A filled point is a prime $x^2 + 5y^2$, a square is a prime $2x^2 + 2xy + 3y^2$, and a small cross is a prime of neither form.
:::

The field $\mathbb{Q}(\sqrt{-5})$ has two classes of ideals, and there are two forms. This is not an accident. In this chapter each class of ideals of a quadratic field gets a class of binary quadratic forms, and the forms can be listed by hand. So the class group becomes a finite table, for real fields too. The product of the table then explains the columns, and it also shows where congruences stop.

## Goals

After this chapter you can:

- say how every prime splits in a quadratic field, by a character that depends only on the residue of the prime modulo the discriminant;
- decide which imaginary quadratic fields have division with remainder for the norm;
- turn an ideal into a form and a form into an ideal, and find the class number by a count of reduced forms;
- multiply classes with the coefficients of the forms;
- compute the fundamental unit and the narrow class number of a real quadratic field from cycles of forms;
- decide with genus characters which primes the forms of one genus represent;
- explain why $n^2 + n + 41$ is prime for $n = 0, \dots, 39$.

## Prerequisites

From this volume you need the integers of quadratic fields (Chapter 1), the discriminant (Chapter 2), and the norm and the classes of ideals (Chapter 3). You also need the splitting of primes in quadratic fields (Chapter 4). The chapter does not use Chapters 5 to 7. From T1 you need [[quadratic-reciprocity|quadratic reciprocity]] with the [[jacobi-symbol|Jacobi symbol]] (Chapter 4), sums of two squares (Chapter 6), and [[pell-equation|Pell's equation]] (Chapter 8).

In this chapter $K$ is a quadratic field, $d$ is its discriminant, and $\alpha'$ is the conjugate of $\alpha \in K$. For $d < 0$ we write $\sqrt d$ for $i\sqrt{\lvert d \rvert}$, and for $d > 0$ it is the positive root. All forms are binary quadratic forms with integer coefficients.
