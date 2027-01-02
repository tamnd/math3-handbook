---
title: Exercises
---

::: exercise exr:ancl-quartic {level=1 source=smithlatham1925}
Check that $x^4 - 4x^3 - 19x^2 + 106x - 120 = (x - 2)(x - 3)(x - 4)(x + 5)$. Then count the changes of sign of $f(x)$ and of $f(-x)$, and compare the counts with the true and the false roots of Descartes.
:::

::: exercise exr:ancl-constructions {level=1}
Take a unit segment and the segments $a = 3$ and $b = 2$. Follow the constructions of @prop:ancl-segment-product, and find by similar triangles and by the half circle the lengths of the segments $ab$, $a/b$ and $\sqrt a$.
:::

::: exercise exr:ancl-line-b {level=1 source=fermat1679}
A line $B$ is cut at a point into the parts $A$ and $B - A$. Use adequality to show that the product $A(B - A)$ is largest at $A = B/2$. Then prove without the calculus that $A(B - A) \le B^2/4$ for every $A$.
:::

::: exercise exr:ancl-second-step {level=1 source=commercium1712}
Put $p = 0.1 + q$ in $p^3 + 6p^2 + 10p - 1$, and check the second line of @eq:ancl-newton-table. Then drop $q^3$, put $q = -0.0054 + r$, and check the third line.
:::

::: exercise exr:ancl-sqrt-series {level=1}
Use @eq:ancl-newton-rule with $P = 1$, $Q = x$, $m = 1$ and $n = 2$. Show that the coefficients of $(1 + x)^{1/2}$ up to $x^4$ are $1$, $\frac12$, $-\frac18$, $\frac{1}{16}$ and $-\frac{5}{128}$.
:::

::: exercise exr:ancl-bound-not-reached {level=1}
Show that $x^2 - x + 1$ has two changes of sign and no positive root. So the bound of @thm:ancl-rule-of-signs need not be reached.
:::

::: exercise exr:ancl-real-roots-exact {level=2}
Let $f$ be a real polynomial of degree $n$ with $f(0) \ne 0$. First prove that $V(f(x)) + V(f(-x)) \le n$. Then assume that all roots of $f$ are real. Use @thm:ancl-rule-of-signs to prove that $Z(f) = V(f)$. Apply the result to the quartic of @exr:ancl-quartic.
:::

::: exercise exr:ancl-tan-sec {level=2 source=commercium1712}
Use @eq:ancl-division to find the series of the tangent up to $x^7$ and the series of the secant up to $x^6$. Show that they are $x + \frac{x^3}{3} + \frac{2x^5}{15} + \frac{17x^7}{315}$ and $1 + \frac{x^2}{2} + \frac{5x^4}{24} + \frac{61x^6}{720}$. Compare them with the letter of Gregory on p. 25 of the Commercium.
:::

::: exercise exr:ancl-newton-doubling {level=2}
Compute. Use the modern form of Newton's method, $y \mapsto y - f(y)/f^{\prime}(y)$, on $f(y) = y^3 - 2y - 5$ from $y = 2$. Show that the first four steps give $2.1$, $2.0945681211$, $2.0945514817$ and $2.0945514815423$, and find the errors. Show that the number of correct places about doubles at each step, and explain this with @thm:newton-quadratic.
:::

::: exercise exr:ancl-square-limit {level=2}
Prove that $1^2 + 2^2 + \dots + n^2 = n(n + 1)(2n + 1)/6$ from the identity $(k + 1)^3 - k^3 = 3k^2 + 3k + 1$. Then compute the ratio $\sum_{k=1}^{n} k^2 / n^3$ for $n = 10$, $100$ and $1000$, and prove that it tends to $\frac13$.
:::

::: exercise exr:ancl-adequality-limits {level=2}
Use adequality to find the smallest value of $f(A) = A + 1/A$ for $A > 0$. Then try the method on $f(A) = \lvert A \rvert$ at $A = 0$, where $f$ has a minimum. Say which step fails, and which property of polynomials @prop:ancl-adequality uses at that step.
:::

::: exercise exr:ancl-anagram-et {level=2 source=commercium1712}
Compute. The footnote on p. 72 prints the sentence with the sign "&", not the word "et". Count the letters of the sentence without "et", in the way of @sec:ancl-newton. Which counts differ from the string 6accdæ13eff7i3l9n4o4qrr4s9t12vx?
:::

::: exercise exr:ancl-wallis-ten {level=2 source=wallis1656}
Prove the identity $1/P_n = W_n (n + 1)/(2n + 1)$ of @sec:ancl-quadrature by induction on $n$. Then compute $W_{10}$, $P_{10}$ and Wallis's two bounds for $n = 10$, and compare the errors of $W_{10}$ and of the bounds.
:::

::: exercise exr:ancl-thin-triangles {level=3 source=commercium1712}
Prove @prop:ancl-transmutation in the way of the letter of 1676, with thin triangles in the place of integration by parts. Cut $[b, a]$ at the points $b = x_0 < x_1 < \dots < x_N = a$, and let $P_i$ be the point $(x_i, f(x_i))$. Compare the trapezium under the chord $P_i P_{i+1}$ with the triangle $O P_i P_{i+1}$, and let the pieces become small. Then apply the result to the circle $y^2 = 2rx - x^2$ of radius $r$, and show that the radius cancels from the series of Leibniz.
:::

::: exercise exr:ancl-fermat-integers {level=3}
Prove @thm:ancl-fermat-quadrature for $n = 3$ in Fermat's way, with the sum of a geometric series and no derivative. Then prove it in the same way for every integer $n \ge 0$, with the factors of $1 - r^{n+1}$.
:::

::: exercise exr:ancl-harriot {level=4 source=harriot1631}
Open problem. The footnote of Smith and Latham on p. 160 says that Harriot gave the rule of signs in his Artis analyticae praxis of 1631. Open the book beyond the pages that @sec:ancl-signs read. Decide whether the rule is there, in what form, and with what proof. If you cannot open the book, say so, and say what the claim of the footnote rests on.
:::
