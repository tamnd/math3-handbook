---
title: "De Moivre's formula"
---

How much is $(1 + i)^{20}$? Twenty multiplications by hand take a long time, and one slip spoils the result. Chapter 8 gives a shorter way. Each factor $1 + i$ turns the plane through $\pi/4$ and stretches it by $\sqrt{2}$. So the powers of $1 + i$ lie on a spiral (@fig:moivre-opening), and the twentieth power has the modulus $(\sqrt{2})^{20} = 1024$ and the argument $20 \cdot \pi/4 = 5\pi$. The angle $5\pi$ points in the direction of $\pi$, so $(1 + i)^{20} = -1024$.

::: figure fig:moivre-opening {fig=s23-moivre-opening width=0.75}
The powers $(1 + i)^n$ for $n = 0, 1, \dots, 8$. Each step turns through $\pi/4$ and stretches by $\sqrt{2}$, so the points lie on a spiral. After eight steps the turn is $2\pi$, and $(1 + i)^8 = 16$.
:::

This rule for powers is De Moivre's formula. In this chapter we prove it, and we use it to find formulas for $\cos n\theta$ and $\sin n\theta$ and to add many cosines at once. At the end we write $\cos\theta + i\sin\theta$ as $e^{i\theta}$, and the rules of the chapter become the rules of powers.

## Goals

After this chapter you can:

1. compute powers of a complex number with De Moivre's formula, also with negative exponents;
2. find formulas for $\cos n\theta$ and $\sin n\theta$, and write powers of $\cos\theta$ with cosines of multiples of $\theta$;
3. add sums such as $\cos\theta + \cos 2\theta + \dots + \cos n\theta$ in closed form;
4. write a complex number in exponential form $re^{i\theta}$, and compute with this form;
5. explain why the formula holds only for whole exponents, and why $e^{i\alpha} = e^{i\beta}$ does not give $\alpha = \beta$.

## What you need

You need Chapter 8: the polar form, the product rule @thm:polar-product and the quotient rule @prop:polar-quotient. From earlier volumes you need proofs by induction, the expansions of $(a + b)^n$ for small $n$, and the sum of a geometric series. In Section 4 a remark uses the derivatives of $\sin$ and $\cos$.

::: note {for=teachers}
Section 1 proves the formula by induction for $n \ge 0$, and then for negative $n$ with the quotient rule. Many students try to use the formula for $n = 1/2$, so @pit:moivre-integer-only shows the two values of a square root, and Chapter 10 treats roots in full. Sections 2 and 3 are practice in algebra, and the class can choose between them. Section 4 introduces $e^{i\theta}$ by a definition, and says so. The limit of $(1 + i\pi/n)^n$ and the velocity of $e^{it}$ are reasons for the notation, not proofs.
:::
