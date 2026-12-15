---
title: The fundamental theorem of calculus
---

Chapter 7 defined the derivative as a limit of difference quotients, and Chapter 10 defined the integral as a number between lower and upper sums. The two definitions have nothing in common. One is about a slope at a point, the other about an area over an interval. The fundamental theorem of calculus says that the two operations undo each other. This explains the school rule: to integrate $x^2$ from 0 to 1, find a function with the derivative $x^2$, such as $x^3/3$, and take the change $\tfrac13 - 0$.

::: figure fig:ftc-area-function {fig=n1-area-function width=1}
(a) The area $F(x)$ under the graph of $f(t) = 0.7 + 0.9t - 0.2t^2$ from $a = 0.5$ to $x = 2.2$, and the light strip that $F$ gains when $x$ moves to $x + h$ with $h = 0.6$. (b) The integral function $F$, with $F(a) = 0$. Its values at $x$ and $x + h$ are $F(x) \approx 2.554$ and $F(x + h) \approx 3.570$.
:::

@fig:ftc-area-function shows the idea. Let the upper end $x$ of the interval move. The area $F(x)$ under the graph from $a$ to $x$ is then a function of $x$. When $x$ moves by $h$, the area grows by a thin strip of width $h$ and height about $f(x)$. So the rate of change of $F$ is $f$: $F' = f$. We make this precise with ε and δ, and we prove both forms of the theorem. The first form says that $F' = f$ at each point where $f$ is continuous. The second form says that $\int_a^b G' = G(b) - G(a)$ for each differentiable function $G$ with an integrable derivative. From the second form we get the two main tools of computation, integration by parts and substitution. The chapter ends with the function $\ell(x) = \int_1^x dt/t$. With the integral and the rules of this chapter, we prove that it changes products into sums, as a logarithm does. Chapter 16 shows that it is the logarithm.

## Goals

After this chapter you can:

- prove that the integral function $x \mapsto \int_a^x f$ is continuous, and differentiable with the derivative $f(x)$ at each point where $f$ is continuous;
- compute integrals with antiderivatives, and explain why two antiderivatives on an interval differ by a constant;
- differentiate integrals whose limits depend on $x$;
- integrate by parts and by substitution, and state the conditions under which each rule holds;
- prove the rules of the logarithm for $\ell(x) = \int_1^x dt/t$, and bound $\ell(2)$ with sums.

## Prerequisites

You need the derivative from Chapter 7: the definition (@def:derivative) with one-sided derivatives at the ends of an interval (@def:differentiable-on), and the fact that a differentiable function is continuous (@thm:differentiable-continuous). You also need the sum, product and quotient rules (@thm:derivative-rules) and the chain rule (@thm:chain-rule). From Chapter 8 you need the mean value theorem (@thm:mean-value) and its consequence that a function with the derivative 0 on an interval is constant (@prop:zero-derivative-constant). From Chapter 10 you need the integral (@def:riemann-integral), the integrability of continuous functions (@thm:continuous-integrable), the properties of the integral (@thm:integral-properties) with the orientation convention (@eq:ri-additivity-any-order), and the bounds @eq:ri-integral-bounds.
