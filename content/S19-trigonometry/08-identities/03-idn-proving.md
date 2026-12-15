---
title: "Proving identities"
---

In S11 an identity is an equation that every number satisfies, such as $2(x + 3) = 2x + 6$. Equations with the tangent or with fractions have a problem: some numbers are not in their domain. In this section we fix the meaning of a trigonometric identity, and we see how to prove one and how to show that an equation is not one.

## What an identity is

::: definition def:idn-identity (Trigonometric identity)
Consider an equation between two expressions in a variable $x$, built with the sine, the cosine, the tangent and the operations of algebra. It is a **trigonometric identity** if it holds for every real number $x$ at which both sides are defined.
:::

So $\sin^2 x + \cos^2 x = 1$ is a trigonometric identity, and both sides are defined for every $x$. The equation $1 + \tan^2 x = \frac{1}{\cos^2 x}$ is a trigonometric identity too. Both sides are defined exactly when $\cos x \ne 0$, and there it holds by @cor:idn-tangent. When we write an identity, we often add its domain: "for every $x$ with $\cos x \ne 0$".

An equation is not an identity if there is one number $x$ where both sides are defined and are different. Such a number is a counterexample. One counterexample is enough to refute an equation.

::: example ex:idn-not (Not an identity)
Is $\sin 2x = 2\sin x$ an identity?

At $x = \frac{\pi}{2}$ the left side is $\sin\pi = 0$ and the right side is $2\sin\frac{\pi}{2} = 2$. So it is not an identity. @fig:idn-sample shows the two graphs. They meet at 0, $\pi$ and $2\pi$, so a check at these three numbers would find no difference.
:::

::: figure fig:idn-sample {fig=s19-idn-sample width=0.7}
The graphs of $y = \sin 2x$ (solid) and $y = 2\sin x$ (dashed). They agree at $0$, $\pi$ and $2\pi$, and differ everywhere else in $(0, 2\pi)$.
:::

A check with a calculator at a few numbers can show that an equation is false. It can never show that an equation is an identity, because there are infinitely many numbers to check. But a check is useful before you start a proof: if the equation fails at $x = 1$, there is nothing to prove.

## How to prove an identity

A proof of an identity is a chain of equal expressions from one side to the other. Each step uses algebra or an identity that we already know, such as @eq:idn-pythagorean or a rule of @prop:rad-symmetry. There are three common plans:

1. start from the more complicated side and change it, step by step, into the other side;
2. change both sides, separately, into the same third expression;
3. show that the difference of the two sides is 0.

In each step, say which rule you use. Write fractions with a common denominator, and replace $\tan x$ by $\frac{\sin x}{\cos x}$ when you do not see another way.

::: example ex:idn-square (One side into the other)
Prove that $(\sin x + \cos x)^2 = 1 + 2\sin x\cos x$ for every $x$.

Start from the left side and use the square of a sum @thm:sp-square-sum:
$$ (\sin x + \cos x)^2 = \sin^2 x + 2\sin x\cos x + \cos^2 x = 1 + 2\sin x\cos x . $$
The last step is @eq:idn-pythagorean.
:::

::: example ex:idn-fourth-power (A difference of squares)
Prove that $\sin^4 x - \cos^4 x = \sin^2 x - \cos^2 x$ for every $x$.

By the difference of two squares, the left side is
$$ (\sin^2 x - \cos^2 x)(\sin^2 x + \cos^2 x) = (\sin^2 x - \cos^2 x) \cdot 1 . $$
:::

::: example ex:idn-fraction (Fractions and their domain)
Prove that
$$ \frac{1 - \cos x}{\sin x} = \frac{\sin x}{1 + \cos x} $$
for every $x$ with $\sin x \ne 0$.

First the domain. The left side needs $\sin x \ne 0$. The right side needs $\cos x \ne -1$. If $\sin x \ne 0$, then $\cos^2 x = 1 - \sin^2 x < 1$, so $\cos x \ne -1$. Thus both sides are defined exactly when $\sin x \ne 0$. For such $x$, multiply the left side by $\frac{1 + \cos x}{1 + \cos x}$, which is 1:
$$ \frac{1 - \cos x}{\sin x} = \frac{(1 - \cos x)(1 + \cos x)}{\sin x\,(1 + \cos x)} = \frac{\sin^2 x}{\sin x\,(1 + \cos x)} = \frac{\sin x}{1 + \cos x} . $$
The middle step is the third form of the Pythagorean identity. The last step divides by $\sin x \ne 0$.
:::

::: example ex:idn-tan-sum (With the tangent)
Prove that $\tan x + \frac{1}{\tan x} = \frac{1}{\sin x\cos x}$ for every $x$ with $\sin x \ne 0$ and $\cos x \ne 0$.

Replace the tangent and use a common denominator:
$$ \frac{\sin x}{\cos x} + \frac{\cos x}{\sin x} = \frac{\sin^2 x + \cos^2 x}{\sin x\cos x} = \frac{1}{\sin x\cos x} . $$
:::

::: pitfall pit:idn-backwards (Do not start from the claim)
A wrong proof of $\sin x = \sqrt{1 - \cos^2 x}$: square both sides, get $\sin^2 x = 1 - \cos^2 x$, which is true, so the claim is true. But the claim is false at $x = -\frac{\pi}{2}$, where the left side is $-1$ and the right side is 1. Squaring is not reversible, and a chain that ends in a true statement proves nothing about its start. Start from one side, and end at the other.
:::

::: check chk:idn-proving
1. Is $\cos(x + \pi) = \cos x + 1$ an identity? Find a counterexample or prove it.
2. Prove that $\cos^2 x - \sin^2 x = 1 - 2\sin^2 x$ for every $x$.
3. What is the domain of the identity $\frac{\sin x}{\tan x} = \cos x$?
:::
