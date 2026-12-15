---
title: Summary
---

- The derivative of $f$ at $a$ is the limit of the difference quotient: $f'(a) = \lim_{h \to 0} \big(f(a + h) - f(a)\big)/h$ (@def:derivative). It is the slope of the tangent line $y = f(a) + f'(a)(x - a)$ (@def:tangent-line) and the rate of change of $f$ at $a$.
- $f$ is differentiable at $a$ with $f'(a) = L$ if and only if $f(a + h) = f(a) + Lh + h\,\varepsilon(h)$ with $\varepsilon(h) \to 0 = \varepsilon(0)$ (@prop:linear-approximation). The tangent line is the only line through $(a, f(a))$ with an error small compared with $h$.
- A differentiable function is continuous (@thm:differentiable-continuous). The converse fails at a corner ($|x|$), at a vertical tangent ($\sqrt[3]{x}$) and at an oscillation ($x\sin(1/x)$).
- The rules: $(f + g)' = f' + g'$, $(cf)' = cf'$, $(fg)' = f'g + fg'$ and $(f/g)' = (f'g - fg')/g^2$ (@thm:derivative-rules); $(x^n)' = n x^{n - 1}$ (@prop:power-rule).
- The chain rule: $(f \circ g)'(a) = f'(g(a))\,g'(a)$ (@thm:chain-rule).
- If $f$ is continuous and strictly monotone and $f'(a) \ne 0$, then $(f^{-1})'(f(a)) = 1/f'(a)$ (@thm:inverse-derivative). With it, $(x^r)' = r x^{r - 1}$ for rational $r$ and $x > 0$ (@cor:der-rational-power).
- Higher derivatives: $f'' = (f')'$ and $f^{(n)} = (f^{(n - 1)})'$ (@def:higher-derivative). $f$ is of class $C^k$ when $f^{(k)}$ exists and is continuous (@def:class-ck); $x^k|x|$ is of class $C^k$ and not of class $C^{k+1}$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $f'$ | the derivative of $f$, with the value $f'(a)$ at $a$ | @sec:der-definition |
| $\frac{df}{dx}$ | the derivative of $f$, in the notation of Leibniz | @sec:der-definition |
| $f'_{+}$, $f'_{-}$ | the right and the left derivative of $f$ at $a$ | @sec:der-definition |
| $f''$, $f^{(n)}$ | the second derivative and the derivative of order $n$ | @sec:der-higher |
| $C^k$, $C^\infty$ | the functions with $k$ continuous derivatives, and the smooth functions | @sec:der-higher |
