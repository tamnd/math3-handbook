---
title: Summary
---

- The exponential function is $\exp x = \sum x^n/n!$ (@def:exp). The series converges absolutely for all $x$. The Cauchy product gives $\exp(x + y) = \exp x \exp y$ (@thm:exp-add), and termwise differentiation gives $\exp' = \exp$ (@thm:exp-derivative). $\exp$ is positive and strictly increasing, $\exp x \ge 1 + x$, $\exp 1 = e$, and $\exp r = e^r$ for rational $r$.
- The natural logarithm is the inverse of $\exp : \mathbb{R} \to (0, \infty)$ (@def:log). It turns products into sums (@prop:log-rules), $\ln' x = 1/x$, and $\ln x = \int_1^x dt/t$ (@prop:elem-log-integral).
- For $a > 0$ the real power is $a^x = \exp(x \ln a)$ (@def:real-power). It satisfies the rules of exponents (@prop:power-rules), and $(x^r)' = r x^{r-1}$ for real $r$ and $x > 0$.
- $\exp$ grows faster than each power and $\ln$ slower than each positive power (@prop:exp-dominates-polynomials, @prop:elem-log-slow); $(1 + x/n)^n \to e^x$ (@prop:elem-exp-limit).
- A computer finds $e^x$ as $2^k e^r$ with $|r| \le (\ln 2)/2$ and a short series for $e^r$ (@alg:exp-series), and $\sin x$ in the same way with $|r| \le \pi/4$ (@alg:sin-series).
- Sine and cosine are the sums of their series (@def:sin, @def:cos). $\sin' = \cos$, $\cos' = -\sin$ (@thm:sin-cos-derivatives), $\sin^2 + \cos^2 = 1$ (@prop:sin-sq-add-cos-sq), and the addition formulas hold (@prop:elem-addition).
- The cosine has a least positive zero, between $\sqrt2$ and $1.5925$ (@thm:pi-well-defined), and $\pi$ is twice this zero (@def:pi). $\sin$ and $\cos$ have the period $2\pi$, their zeros are where school puts them (@prop:elem-periodic), and $t \mapsto (\cos t, \sin t)$ runs once around the unit circle on $[0, 2\pi)$ (@prop:elem-circle).
- $\tan = \sin/\cos$ has $\tan' = 1 + \tan^2$ (@def:tan); its inverse on $(-\pi/2, \pi/2)$ is $\arctan$ (@def:arctan), with $\arctan' x = 1/(1 + x^2)$. Integration of a finite geometric sum gives $\pi/4 = 1 - 1/3 + 1/5 - \cdots$ (@prop:leibniz-pi), with error at most $1/(2n + 1)$.
- $\sinh$ and $\cosh$ are the odd and even parts of $\exp$ (@def:sinh, @def:cosh). They satisfy $\cosh^2 - \sinh^2 = 1$ and trace a hyperbola (@prop:elem-hyperbolic).
- $\sum_{k \le n} 1/k! < e < \sum_{k \le n} 1/k! + 1/(n!\,n)$, and $e$ is irrational (@prop:e-irrational). From $\sin x < x < \tan x$ (@prop:elem-sin-x-tan), $n \sin(\pi/n) < \pi < n \tan(\pi/n)$, and $\pi$ is irrational (@thm:pi-irrational).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\exp x$ | the exponential function, the sum of the series of $x^n/n!$ | @sec:elem-exp |
| $\ln x$ | the natural logarithm, the inverse of exp | @sec:elem-log |
| $a^x$ | the real power $\exp(x \ln a)$, for $a > 0$ and real $x$ | @sec:elem-powers |
| $\sin x$ | the sine, the sum of its power series | @sec:elem-sin-cos |
| $\cos x$ | the cosine, the sum of its power series | @sec:elem-sin-cos |
| $\pi$ | the number $\pi$, twice the least positive zero of $\cos$, about 3.14159 | @sec:elem-pi |
| $\tan x$ | the tangent, $\sin x/\cos x$ | @sec:elem-tan-arctan |
| $\arctan x$ | the arctangent, the inverse of $\tan$ on $(-\pi/2, \pi/2)$ | @sec:elem-tan-arctan |
| $\sinh x$ | the hyperbolic sine, $(e^x - e^{-x})/2$ | @sec:elem-hyperbolic |
| $\cosh x$ | the hyperbolic cosine, $(e^x + e^{-x})/2$ | @sec:elem-hyperbolic |
