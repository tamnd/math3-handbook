---
title: The three height lemmas
---

This section proves properties (b) and (c) of the descent theorem for the naive height, together with an upper bound for $h(2P)$ that Section 4.7 needs. The proofs read the addition and doubling formulas as maps between fractions and count digits.

## An integral model

Every elliptic curve over $\mathbb{Q}$ has a model of a convenient shape. Scale first by $[1/N, 0, 0, 0]$ with a suitable integer $N$, which multiplies each $a_i$ by $N^i$ and makes all $a_i$ integers. Then put
$$ X = 4x , \qquad Y = 4(2y + a_1x + a_3) . $$
Multiplying @eq:glaw-square by 16 gives
$$ Y^2 = X^3 + b_2X^2 + 8b_4X + 16b_6 . $$
This is the admissible change $[\tfrac12, 0, -\tfrac{a_1}{2}, -\tfrac{a_3}{2}]$, so it gives an isomorphism of groups (@def:glaw-change). On $y^2 + y = x^3 - x$ it gives $Y^2 = X^3 - 16X + 16$, the model of Section 4.1.

So we may assume that $E$ is
$$ y^2 = f(x) = x^3 + ax^2 + bx + c , \qquad a, b, c \in \mathbb{Z} , $$ {#eq:mord-integral}
with $f$ free of repeated roots. The descent theorem concerns the group, so a model with its own naive height is enough for Mordell's theorem.

The naive height does change with the model, but only by a bounded amount. An admissible change has $x = u^2x' + r$ with rational $u \neq 0$ and $r$. Write $u^2 = s/t$ and $r = s'/t$ with integers $s, s', t$. For $x' = p/q$ in lowest terms, $x = (sp + s'q)/(tq)$, so $H(x) \leq (|s| + |s'| + |t|)H(x')$. The inverse change has the same shape. So $|h(x) - h(x')|$ is bounded by a constant that depends on $u$ and $r$ only. For the change above, $H(x)/4 \leq H(4x) \leq 4H(x)$.

## The shape of a rational point

::: lemma lem:mord-shape (The denominators of a rational point)
Let $P = (x, y)$ be a point of @eq:mord-integral with rational coordinates. Then there are integers $m$, $n$, $e$ with $e > 0$ and $\gcd(m, e) = 1$ such that
$$ x = \frac{m}{e^2} , \qquad y = \frac{n}{e^3} . $$
Moreover $H(x) = \max(|m|, e^2)$, and $|n| \leq K H(x)^{3/2}$ with $K = \sqrt{1 + |a| + |b| + |c|}$.
:::

::: proof
Let $p$ be a prime and $v$ the exponent of $p$ in a rational number. If $v(x) < 0$, the term $x^3$ dominates: $v(ax^2 + bx + c) \geq 2v(x) > 3v(x)$, so $v(f(x)) = 3v(x)$. Then $2v(y) = 3v(x)$, so $v(x) = -2\nu$ and $v(y) = -3\nu$ for some $\nu \geq 1$. If $v(x) \geq 0$, then $v(y^2) \geq 0$ and $v(y) \geq 0$. Taking $e = \prod_p p^{\nu_p}$ over the primes with $v(x) < 0$ gives the shape.

The fraction $m/e^2$ is in lowest terms, so $H(x) = \max(|m|, e^2)$. Multiplying the equation by $e^6$ gives
$$ n^2 = m^3 + am^2e^2 + bme^4 + ce^6 , $$
and each term is at most $H(x)^3$ times a coefficient. So $n^2 \leq K^2H(x)^3$.
:::

So the numerator and the denominator of $y$ are at most a constant times $H(x)^{3/2}$, and the $x$-coordinate controls the whole point. This is why the naive height looks at $x$ only.

## The lemmas

::: theorem thm:mord-height-lemmas (The height lemmas)
Let $E$ be the curve @eq:mord-integral, with the naive height $h$.

(a) For every $Q \in E(\mathbb{Q})$ there is a constant $\kappa_Q$ with $h(P + Q) \leq 2h(P) + \kappa_Q$ for all $P \in E(\mathbb{Q})$.

(b) There is a constant $\kappa$ with $h(2P) \geq 4h(P) - \kappa$ for all $P \in E(\mathbb{Q})$.

(c) There is a constant $\kappa''$ with $h(2P) \leq 4h(P) + \kappa''$ for all $P \in E(\mathbb{Q})$.

The constants depend on $a$, $b$, $c$, and $\kappa_Q$ depends also on $Q$. The proof gives explicit values.
:::

With @prop:mord-finite-height, parts (a) and (b) are properties (a) to (c) of the descent theorem.

::: proof
*Part (a).* For $Q = O$ take $\kappa_O = 0$. Let $Q = (x_0, y_0)$, written as $x_0 = m_0/e_0^2$ and $y_0 = n_0/e_0^3$ by @lem:mord-shape. Let $P = (x, y) = (m/e^2, n/e^3)$ with $P \neq \pm Q$. The chord through $P$ and $Q$ has slope $\lambda = (y - y_0)/(x - x_0)$, and $x(P + Q) = \lambda^2 - a - x - x_0$ by @prop:glaw-formulas. Clear the denominator and use $y^2 = f(x)$ and $y_0^2 = f(x_0)$. This gives
$$ x(P + Q) = \frac{-2y_0y + x_0x^2 + (b + 2ax_0 + x_0^2)x + bx_0 + 2c}{(x - x_0)^2} . $$ {#eq:mord-add-x}
Multiply the top and the bottom by $e^4e_0^4$. The bottom becomes $(e_0^2m - m_0e^2)^2$, and the top becomes
$$ -2n_0e_0\,ne + m_0e_0^2\,m^2 + (be_0^4 + 2am_0e_0^2 + m_0^2)\,me^2 + (bm_0e_0^2 + 2ce_0^4)\,e^4 . $$
Both are integers. Write $H = H(P)$, so $|m| \leq H$, $e^2 \leq H$ and $|n| \leq KH^{3/2}$. Each monomial in $m$, $e^2$ and $ne$ is then at most $H^2$ times its coefficient. The height of a fraction is at most the larger of any numerator and denominator that represent it, so $H(P + Q) \leq C_QH^2$ with
$$ C_Q = \max\bigl(2|n_0|e_0K + |m_0|e_0^2 + |be_0^4 + 2am_0e_0^2 + m_0^2| + |bm_0e_0^2 + 2ce_0^4| ,\ (e_0^2 + |m_0|)^2\bigr) . $$
Three points remain: $P = O$, $P = Q$ and $P = -Q$, where $h(P + Q)$ is $h(Q)$, $h(2Q)$ and 0. So
$$ \kappa_Q = \max\bigl(\log C_Q,\ h(Q),\ h(2Q) - 2h(Q)\bigr) $$
works for every $P$.

*Part (b).* Let $P = (x, y)$ with $y \neq 0$, so that $2P \neq O$. The tangent has slope $\lambda = f'(x)/(2y)$, and $x(2P) = \lambda^2 - a - 2x$. With $4y^2 = 4f(x)$ in the denominator this is
$$ x(2P) = \frac{f'(x)^2 - (8x + 4a)f(x)}{4f(x)} = \frac{\Phi(x, 1)}{\Psi(x, 1)} , $$
where $\Phi$ and $\Psi$ are the binary quartic forms
$$ \Phi(X, Z) = X^4 - 2bX^2Z^2 - 8cXZ^3 + (b^2 - 4ac)Z^4 , \qquad \Psi(X, Z) = 4Z(X^3 + aX^2Z + bXZ^2 + cZ^3) . $$ {#eq:mord-phi-psi}
For $x = m/e^2$ the forms are homogeneous of degree 4, so $x(2P) = \Phi(m, e^2)/\Psi(m, e^2)$, a fraction of integers.

First, $\Phi$ and $\Psi$ have no common factor. Over the field generated by the roots $e_1, e_2, e_3$ of $f$, the factors of $\Psi$ are $Z$ and the $X - e_iZ$. But $\Phi(1, 0) = 1$ and $\Phi(e_i, 1) = f'(e_i)^2 \neq 0$, since $f$ has no repeated root.

Next, consider the linear map $L(u, v) = u\Phi + v\Psi$, from pairs of binary cubic forms to binary forms of degree 7. Both spaces have dimension 8 over $\mathbb{Q}$. If $u\Phi = -v\Psi$, then $\Phi$ divides $v\Psi$, so $\Phi$ divides $v$, and $v = 0$ by degree. So $L$ is injective, and its integer $8 \times 8$ matrix $S$ has determinant $R \neq 0$. Up to transposition this is the Sylvester matrix of A5 (@exr:splf-sylvester), and $R$ is the resultant of $\Phi$ and $\Psi$ as forms. The adjugate matrix of $S$ has integer entries and satisfies $\operatorname{adj}(S)S = R \cdot I$. So there are binary cubic forms $f_1, g_1, f_2, g_2$ with integer coefficients and
$$ f_1\Phi + g_1\Psi = R\,Z^7 , \qquad f_2\Phi + g_2\Psi = R\,X^7 . $$ {#eq:mord-sylvester}
Put $X = m$ and $Z = e^2$. A common divisor $g$ of $\Phi(m, e^2)$ and $\Psi(m, e^2)$ divides $Re^{14}$ and $Rm^7$, hence $R$, since $\gcd(m, e) = 1$. On the other hand, let $s(F)$ be the sum of the absolute values of the coefficients of a form $F$. Then @eq:mord-sylvester gives
$$ |R|\,H^7 = |R|\max(|m|^7, e^{14}) \leq C\,H^3\max\bigl(|\Phi(m, e^2)|, |\Psi(m, e^2)|\bigr) , $$
with $C = \max(s(f_1) + s(g_1), s(f_2) + s(g_2))$. Dividing by $g \leq |R|$ gives $H(2P) \geq H^4/C$, that is, $h(2P) \geq 4h(P) - \log C$.

The points with $y = 0$ are $O$ and the points $T$ of order 2, where $h(2T) = 0$. So
$$ \kappa = \max\bigl(\log C,\ 4h(T) \text{ for the rational points } T \text{ of order } 2\bigr) $$
works for every $P$.

*Part (c).* For $y \neq 0$ the same fraction bounds $H(2P)$ from above: $|\Phi(m, e^2)| \leq (1 + 2|b| + 8|c| + |b^2 - 4ac|)H^4$ and $|\Psi(m, e^2)| \leq 4(1 + |a| + |b| + |c|)H^4$. So $\kappa''$ can be the logarithm of the larger coefficient. For $y = 0$ we have $h(2P) = 0$.
:::

The proof of (b) is the heart of the chapter. It says that doubling cannot cancel much. A factor common to the numerator and the denominator of $x(2P)$ divides a fixed integer $R$, however large $P$ is.

::: example ex:mord-double-three-five (Doubling on the curve y^2 = x^3 - 2)
Here $a = b = 0$ and $c = -2$, so $\Phi = X^4 + 16XZ^3$ and $\Psi = 4X^3Z - 8Z^4$. For $P = (3, 5)$, $\Phi(3, 1) = 129$ and $\Psi(3, 1) = 100$, so $2P$ has $x = \tfrac{129}{100}$, as in @prop:cubc-fermat-tangent. The determinant is $R = 2985984 = 1728^2$, and $\Delta = -1728$ for this curve. The bound of (c) is $\kappa'' = \log 17$.
:::

In general $R = \Delta^2$ for the model @eq:mord-integral, with $\Delta = 16\operatorname{disc}(f)$, but the proof uses only $R \neq 0$. For $y^2 = x^3 - x$ one finds $R = 4096 = 64^2$.

Both lemmas count digits in the same way. Doubling raises $H$ to about the fourth power, and adding a fixed point at most squares it, up to a constant.

::: check chk:mord-height-lemmas
1. Use @eq:mord-add-x to find $x(P + Q)$ on $y^2 = x^3 - 2$ for $Q = (3, 5)$, as a function of $x$ and $y$.
2. Why is $\Phi(1, 0) = 1$ needed in the proof that $\Phi$ and $\Psi$ have no common factor?
3. Why does $\kappa$ include the values $4h(T)$ for the points $T$ of order 2?
:::
