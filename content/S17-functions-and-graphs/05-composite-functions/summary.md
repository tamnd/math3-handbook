---
title: Summary
---

1. The composition $g \circ f$ has the rule $(g \circ f)(x) = g(f(x))$. The inner function $f$ acts first. The domain contains the $x$ in the domain of $f$ with $f(x)$ in the domain of $g$.
2. To compose from tables, arrows or graphs, follow $f$ first and then $g$, one input at a time.
3. Moves of the outputs put a machine after $f$: $f(x) + k = (s_k \circ f)(x)$. Moves of the inputs put a machine before $f$: $f(x - h) = (f \circ s_{-h})(x)$.
4. In general $g \circ f \ne f \circ g$. The linear functions $ax + b$ and $cx + d$ commute exactly when $b(c - 1) = d(a - 1)$.
5. The associative law: $h \circ (g \circ f) = (h \circ g) \circ f$. The identity $\mathrm{id}(x) = x$ satisfies $f \circ \mathrm{id} = \mathrm{id} \circ f = f$.
6. Find the domain of $g \circ f$ before you simplify the formula. For example, $(\sqrt x)^2 = x$ only for $x \ge 0$, while $\sqrt{x^2} = |x|$ for all $x$.
7. The range of $g \circ f$ consists of the values of $g$ on the outputs of $f$. The vertex of the outer function counts only when the inner function reaches it.
8. To split a function, ask which operation comes last. Every combined move $a f(b(x - h)) + k$ is $A \circ f \circ B$ with linear $A$ and $B$.
9. To solve $g(f(x)) = c$, solve $g(u) = c$ first, and then $f(x) = u$ for each $u$ that lies in the range of $f$.
10. The iterates are $f^1 = f$ and $f^{n + 1} = f \circ f^n$. The iterate $f^2(x) = f(f(x))$ is not the square $\big(f(x)\big)^2$.
11. A fixed point satisfies $f(p) = p$. The fixed points are where the graph of $f$ meets the line $y = x$.
12. For $f(x) = ax + b$ with $a \ne 1$, the fixed point is $p = \frac{b}{1 - a}$ and $f^n(x) - p = a^n (x - p)$. For $|a| < 1$ the iterates approach $p$; for $|a| > 1$ they move away.
13. A cobweb diagram shows the iterates: go vertically to the graph of $f$, then horizontally to the line $y = x$, and repeat.
