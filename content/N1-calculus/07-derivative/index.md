---
title: The derivative
---

A stone falls from rest. After $t$ seconds it has fallen about $s(t) = 5t^2$ metres. Between the times $1$ and $1 + h$ it falls $s(1 + h) - s(1) = 10h + 5h^2$ metres, so its average speed on this time interval is $10 + 5h$ metres per second. For $h = 0.1$ this is $10.5$, and for $h = 0.001$ it is $10.005$. As $h$ tends to 0 the average speeds tend to 10, and we call 10 the speed of the stone at the time 1. The same limit has a picture. The average speed is the slope of the line through two points of the graph of $s$, and as the second point moves to the first, this line turns into the tangent line. @fig:der-secant-to-tangent shows this for another function.

::: figure fig:der-secant-to-tangent {fig=n1-secant-to-tangent width=0.8}
The graph of $f(x) = x^2/4 + \tfrac12$ and the lines through $P = (1, f(1))$ and $Q_h = (1 + h, f(1 + h))$ for $h = 2, 1, \tfrac12$. Their slopes are $\tfrac12 + h/4$, that is $1$, $\tfrac34$ and $\tfrac58$. As $h \to 0$ the slopes tend to $\tfrac12$, and the lines turn into the tangent line at $P$, drawn in colour.
:::

The speed and the slope are both limits of the kind of Chapter 5, at a point where the quotient is not defined. This chapter defines the derivative as such a limit and computes it for powers, polynomials, rational functions and roots. It then shows that a differentiable function is close to its tangent line, with an error that is small compared with the step $h$. Later volumes extend this form of the derivative to functions of several variables. The rules for sums, products, quotients and compositions follow, with a full proof of the chain rule, and then the rule for the derivative of an inverse function. The chapter ends with derivatives of higher order and the classes $C^k$ of functions with $k$ continuous derivatives. The derivatives of $\exp$, $\sin$ and $\cos$ need the definitions of Chapter 16; here these functions appear only in marked examples.

## Goals

After this chapter you can:

- compute a derivative from the definition, and decide at which points a function such as $|x|$ has no derivative;
- write a differentiable function near a point as its tangent line plus an error that is small compared with the step, and use this to estimate values;
- prove and use the rules for sums, products, quotients and compositions, and the rule for the derivative of an inverse function;
- compute higher derivatives, and decide in which class $C^k$ a function such as $x|x|$ lies.

## Prerequisites

You need the limit of a function (@def:function-limit), one-sided limits (@def:one-sided-limit) and the rules for limits of sums, products and quotients (@prop:cont-limit-algebra), with the squeeze theorem for functions (@prop:cont-squeeze), all from Chapter 5. From the same chapter you need continuity (@def:continuous-at), its form with sequences (@thm:sequential-criterion), and the fact that a continuous function keeps its sign near a point (@prop:cont-sign). From Chapter 6 you need strictly monotone functions (@def:strictly-monotone) and the continuity of their inverses (@thm:continuous-inverse). Square roots and $n$-th roots are those of Chapter 1 (@thm:reals-nth-root). Proofs by induction and the binomial theorem are those of F1, Chapter 7.
