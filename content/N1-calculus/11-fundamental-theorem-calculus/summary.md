---
title: Summary
---

- The integral function $F(x) = \int_a^x f$ of an integrable $f$ is continuous, with $|F(y) - F(x)| \le B |y - x|$ when $|f| \le B$ (@def:integral-function, @prop:integral-function-continuous).
- First form: if $f$ is continuous at $c$, then $F'(c) = f(c)$ (@thm:ftc-first). The proof bounds the thin strip of width $h$ by rectangles. At a jump of $f$ the function $F$ has a corner, and a change of $f$ at one point does not change $F$.
- With the chain rule, $\frac{d}{dx} \int_0^{u(x)} f = f(u(x)) \, u'(x)$ for continuous $f$.
- An antiderivative of $f$ on an interval is a function $G$ with $G' = f$ (@def:antiderivative). Each continuous function has one, and two antiderivatives on an interval differ by a constant (@prop:antiderivatives-differ-by-constant).
- Second form: if $G$ is differentiable on $[a, b]$ and $G'$ is integrable, then $\int_a^b G' = [G]_a^b = G(b) - G(a)$ (@thm:ftc-second). The proof uses the mean value theorem on each piece of a partition. Check that $G$ is differentiable on the whole closed interval.
- Integration by parts: $\int_a^b f g' = [fg]_a^b - \int_a^b f' g$ (@thm:integration-by-parts). In a picture, two areas fill a rectangle.
- Substitution: $\int_a^b f(g(x)) \, g'(x) \, dx = \int_{g(a)}^{g(b)} f(u) \, du$ for $g$ with a continuous derivative and continuous $f$ (@thm:substitution). The function $g$ need not be injective.
- The function $\ell(x) = \int_1^x dt/t$ satisfies $\ell(ab) = \ell(a) + \ell(b)$, increases, and maps $(0, \infty)$ onto $\mathbb{R}$ (@prop:ftc-log-properties). Lower and upper sums give $0.69289 < \ell(2) < 0.69340$. Chapter 16 shows that $\ell = \ln$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $[G]_{a}^{b}$ | the change $G(b) - G(a)$ of a function $G$, usually an antiderivative, from $a$ to $b$ | @sec:ftc-second |
