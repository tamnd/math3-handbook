---
title: Lattices, forms and j
---

A form $f$ of Section 10.3 gives the lattice $\Lambda_{\tau_f}$, and so a curve over $\mathbb{C}$ with complex multiplication.

::: lemma lem:cmul-form-order (The order of a form)
Let $f = [a, b, c]$ be a primitive positive definite form of discriminant $D$. Then $R(\Lambda_{\tau_f}) = \mathbb{Z} + \mathbb{Z}a\tau_f = \mathcal{O}_D$.
:::

::: proof
Write $\tau = \tau_f$. Since $a\tau = (-b + \sqrt{D})/2 = \beta_D - (b + D)/2$ and $b \equiv D \pmod 2$, we have $\mathbb{Z} + \mathbb{Z}a\tau = \mathcal{O}_D$. It lies in $R(\Lambda_\tau)$ by @lem:cmul-quadratic-tau. Conversely let $\alpha \in R(\Lambda_\tau)$, so $\alpha = m + n\tau$ and $\alpha\tau = k + l\tau$ with integers $k, l, m, n$. Then $n\tau^2 + (m - l)\tau - k = 0$. So $(n, m - l, -k)$ is a rational multiple $(p/q)(a, b, c)$ of the coefficients of the minimal equation, with $\gcd(p, q) = 1$. Then $q$ divides $pa$, $pb$ and $pc$, so it divides $\gcd(a, b, c) = 1$. Hence $a \mid n$, and $\alpha = m + (n/a)a\tau \in \mathbb{Z} + \mathbb{Z}a\tau$.
:::

So the order of $\Lambda_{\tau_f}$ depends only on the discriminant of $f$.

::: proposition prop:cmul-forms-curves (Forms and CM curves)
Let $D < 0$ with $D \equiv 0, 1 \pmod 4$. Sending $f$ to the curve $E_f = \mathbb{C}/\Lambda_{\tau_f}$ is a bijection from the reduced forms of discriminant $D$ to the isomorphism classes of elliptic curves $E$ over $\mathbb{C}$ with $\operatorname{End}(E) \cong \mathcal{O}_D$. So there are exactly $h(D)$ such classes, and their j-invariants are the $h(D)$ distinct numbers $j(\tau_f)$.
:::

::: proof
By @lem:cmul-form-order and @eq:cmul-end-lattice, $\operatorname{End}(E_f) \cong \mathcal{O}_D$. If $E_f \cong E_{f'}$, the lattices are homothetic by @prop:ctor-homothetic-iso. Then $\tau_{f'} = g\tau_f$ for some $g \in \mathrm{SL}_2(\mathbb{Z})$ by @prop:ell-similar-lattices. So $f$ and $f'$ are equivalent by @eq:cmul-tau-action, and equal by @thm:cmul-reduced-unique.

Let $E$ have $\operatorname{End}(E) \cong \mathcal{O}_D$, with a lattice homothetic to $\Lambda_\tau$. Then $R(\Lambda_\tau)$ is an order in $\mathbb{C}$ isomorphic to $\mathcal{O}_D$. A ring isomorphism keeps the minimal polynomial of a generator, so the discriminant is $D$, and $R(\Lambda_\tau) = \mathcal{O}_D$ by part 3 of @thm:cmul-orders. The number $\tau$ is imaginary quadratic by @lem:cmul-quadratic-tau, so $\tau = \tau_g$ for a primitive form $g$. Its discriminant is $D$ by @lem:cmul-form-order. If $f$ is the reduced form equivalent to $g$, then $\Lambda_\tau$ is homothetic to $\Lambda_{\tau_f}$, and $E \cong E_f$. The j-invariants are $j(E_f) = j(\tau_f)$ by @thm:ctor-j-agree. They are distinct by @thm:ell-uniformization, since the $\tau_f$ are not equivalent.
:::

The numbers $j(\tau_f)$, for $f$ a primitive positive definite form, are the **singular moduli**. For $D = -3$ and $-4$ the reduced forms $[1, 1, 1]$ and $[1, 0, 1]$ have the roots $\omega$ and $i$. So the curves with $\operatorname{End}(E) \cong \mathbb{Z}[\omega]$ or $\mathbb{Z}[i]$ are, up to isomorphism, $y^2 = x^3 + 1$ and $y^2 = x^3 - x$, with $j(\omega) = 0$ and $j(i) = 1728$ (@def:ell-j-invariant).

## Computing j

The lattice sums of N5 converge slowly, and $q = e^{2\pi i\tau}$ gives a faster formula:
$$ j(\tau) = \frac{1}{q} + 744 + \sum_{n \ge 1} c_n q^n = \frac{1}{q} + 744 + 196884q + 21493760q^2 + 864299970q^3 + \cdots . $$ {#eq:cmul-q-expansion}
It comes from $j = E_4^3/\Delta$ with $E_4 = 1 + 240\sum_{n \ge 1} \sigma_3(n)q^n$ and $\Delta = q\prod_{n \ge 1}(1 - q^n)^{24}$ [@serre1973, Chapter VII]. Here $\sigma_3(n)$ is the sum of the cubes of the divisors of $n$. We take these formulas on credit. Both $E_4^3$ and $\prod(1 - q^n)^{-24} = \prod(1 + q^n + q^{2n} + \cdots)^{24}$ have positive coefficients, so every $c_n$ is a positive integer.

For a reduced form, $\operatorname{Im}\tau_f = \sqrt{|D|}/(2a) \ge \sqrt3/2$, so
$$ q = e^{2\pi i\tau_f} = e^{-\pi\sqrt{|D|}/a} \, e^{-\pi i b/a} , \qquad |q| \le e^{-\pi\sqrt3} \approx 0.00433 . $$ {#eq:cmul-q-tau}

::: algorithm alg:cmul-j (j by the q-expansion)
Input: a reduced form $[a, b, c]$ of discriminant $D$; a number $N$ of terms; a precision in bits.
1. $q \gets e^{-\pi\sqrt{|D|}/a} \, e^{-\pi i b/a}$
2. compute $c_1, \dots, c_N$ from the series of $E_4^3$ and $\Delta$
3. $j \gets 1/q + 744$
4. for $n = 1, \dots, N$: $j \gets j + c_nq^n$
5. return $j$
:::

The function `J` works in `math/big` floats. It uses 90 terms, which is enough for 256 bits, since $c_n|q|^n < 2^{-400}$ for $n \ge 80$.

```go file=examples/T4/cm/j.go region=j
// J returns j(tau_f) for a reduced form f by the q-expansion, with prec bits.
func J(f Form, prec uint) (Complex, error) {
    if f.A <= 0 || Reduce(f) != f {
        return Complex{}, ErrNotReduced
    }
    w := prec + 64 // guard bits
    p := pi(w)
    r := newF(w).Sqrt(newF(w).SetInt64(-f.Disc()))
    r.Quo(r.Mul(r, p), newF(w).SetInt64(f.A))
    r.Quo(newF(w).SetInt64(1), expPos(r, w)) // |q|
    theta := newF(w).Quo(newF(w).Mul(p, newF(w).SetInt64(-f.B)), newF(w).SetInt64(f.A))
    c, s := cosSin(theta, w)
    q := Complex{newF(w).Mul(r, c), newF(w).Mul(r, s)}
    coef := JCoefficients(nTerms)
    sum := cInv(q, w) // the term 1/q
    sum.Re.Add(sum.Re, newF(w).SetInt(coef[1]))
    qn := q
    for n := 2; n < nTerms; n++ {
        sum = cAdd(sum, cScale(qn, newF(w).SetInt(coef[n]), w), w)
        qn = cMul(qn, q, w)
    }
    return Complex{newF(prec).Set(sum.Re), newF(prec).Set(sum.Im)}, nil
}

```

At 256 bits, `J` gives $j(\sqrt{-2}) \approx 8000$ and $j((-1 + \sqrt{-7})/2) \approx -3375$. The next result proves these values.

::: proposition prop:cmul-j-values (Two singular moduli)
$j(\sqrt{-2}) = 8000$ and $j((1 + \sqrt{-7})/2) = -3375$.
:::

::: proof
We find two curves of degree 2 endomorphisms. For $y^2 = x^3 + ax^2 + bx$, Chapter 2 gives $c_4 = 16(a^2 - 3b)$ and $\Delta = 16b^2(a^2 - 4b)$, so $j = 256(a^2 - 3b)^3/(b^2(a^2 - 4b))$ by @eq:glaw-j.

Let $E_1$ be $y^2 = x^3 + 4x^2 + 2x$, with $j(E_1) = 256 \cdot 1000/(4 \cdot 8) = 8000$. By @prop:isog-two-isogeny it has a 2-isogeny onto $y^2 = x^3 - 8x^2 + 8x$. The substitution $x = -2X$, $y = \sqrt{-8}\,Y$ turns this into $-8Y^2 = -8(X^3 + 4X^2 + 2X)$, which is $E_1$ again. So $E_1$ has an endomorphism $\alpha$ of degree 2. It is not in $\mathbb{Z}$, since $\deg[n] = n^2$.

Let $E_2$ be $y^2 = x^3 - 35x - 98 = (x - 7)(x^2 + 7x + 14)$. Here $c_4 = 1680$ and $\Delta = -1404928$, so $j(E_2) = 1680^3/(-1404928) = -3375$. The point $(x_0, 0)$ with $x_0 = (-7 + \sqrt{-7})/2$ has order 2. The shift $x \mapsto x + x_0$ gives $y^2 = x^3 + Ax^2 + Bx$ with $A = 3x_0$ and $B = 3x_0^2 - 35$. Its 2-isogeny goes to a curve with $j = -3375$ (@exr:cmul-seven-isogeny). That curve is isomorphic to $E_2$ over $\mathbb{C}$ by @thm:glaw-j-classifies. So $E_2$ also has an endomorphism $\alpha$ of degree 2, not in $\mathbb{Z}$.

In both cases part 1 of @thm:isog-endomorphism-classification gives $\alpha^2 - t\alpha + 2 = 0$ with $t^2 < 8$. So $\mathbb{Z}[\alpha] = \mathcal{O}_{t^2 - 8}$, of discriminant $-8$, $-7$ or $-4$. These three orders have conductor 1, so $\operatorname{End}(E_k) = \mathbb{Z}[\alpha]$ by part 2 of @thm:cmul-orders. Since $h(-4) = 1$, the only curve with endomorphism ring $\mathbb{Z}[i]$ has $j = 1728$, by @prop:cmul-forms-curves. So each $E_k$ has endomorphism ring $\mathcal{O}_{-8}$ or $\mathcal{O}_{-7}$.

As $h(-8) = h(-7) = 1$, the two curves with these rings have $j(\sqrt{-2})$ and $j((-1 + \sqrt{-7})/2)$, the roots of $[1, 0, 2]$ and $[1, 1, 2]$. The curves $E_1$ and $E_2$ are not isomorphic, so $\{8000, -3375\} = \{j(\sqrt{-2}), j((-1 + \sqrt{-7})/2)\}$. For $\tau = \sqrt{-2}$, $q = e^{-2\pi\sqrt2}$ is positive, and every term of @eq:cmul-q-expansion is positive. So $j(\sqrt{-2}) > 0$, which gives $j(\sqrt{-2}) = 8000$. Last, $j((1 + \sqrt{-7})/2) = j((-1 + \sqrt{-7})/2)$, since $j(\tau + 1) = j(\tau)$.
:::

## Class number one

Gauss's tables of forms suggested that the list @eq:cmul-class-one-list is complete.

::: theorem thm:cmul-class-one (Class number one)
Let $D < 0$ with $D \equiv 0, 1 \pmod 4$. Then $h(D) = 1$ if and only if $D$ is one of the 13 discriminants $-3$, $-4$, $-7$, $-8$, $-11$, $-12$, $-16$, $-19$, $-27$, $-28$, $-43$, $-67$ and $-163$.
:::

We do not prove this theorem. One direction is the finite check of Section 10.3. Heegner [@heegner1952], Baker [@baker1966] and Stark [@stark1967] proved the other, as the Notes tell.

| $D$ | $\tau_f$ | $j(\tau_f)$ |
| --- | --- | --- |
| $-3$ | $(-1 + \sqrt{-3})/2$ | $0$ |
| $-4$ | $i$ | $1728 = 12^3$ |
| $-7$ | $(-1 + \sqrt{-7})/2$ | $-3375 = -15^3$ |
| $-8$ | $\sqrt{-2}$ | $8000 = 20^3$ |
| $-11$ | $(-1 + \sqrt{-11})/2$ | $-32768 = -32^3$ |
| $-12$ | $\sqrt{-3}$ | $54000 = 2 \cdot 30^3$ |
| $-16$ | $2i$ | $287496 = 66^3$ |
| $-19$ | $(-1 + \sqrt{-19})/2$ | $-884736 = -96^3$ |
| $-27$ | $(-1 + \sqrt{-27})/2$ | $-12288000 = -3 \cdot 160^3$ |
| $-28$ | $\sqrt{-7}$ | $16581375 = 255^3$ |
| $-43$ | $(-1 + \sqrt{-43})/2$ | $-884736000 = -960^3$ |
| $-67$ | $(-1 + \sqrt{-67})/2$ | $-147197952000 = -5280^3$ |
| $-163$ | $(-1 + \sqrt{-163})/2$ | $-262537412640768000 = -640320^3$ |

The table lists the 13 singular moduli with $h(D) = 1$, computed by `J` at 256 bits. Each is within $10^{-30}$ of the integer shown. @fig:cmul-class-one places their roots in $F$, and @fig:cmul-j-values compares them with $e^{\pi\sqrt{|D|}}$.

::: figure fig:cmul-class-one {fig=t4-cmul-class-one width=0.6}
The roots $\tau_f$ of the 13 reduced forms with $h(D) = 1$, in the fundamental domain $F$ (shaded). The eight with $D$ odd lie on the left edge $\operatorname{Re}\tau = -1/2$, from $\omega$ for $D = -3$ up to $(-1 + \sqrt{-163})/2$ at height $\sqrt{163}/2 \approx 6.38$. The five with $D$ even lie on the imaginary axis, from $i$ up to $\sqrt{-7}$.
:::

::: figure fig:cmul-j-values {fig=t4-cmul-j-values width=0.85}
The values $|j((1 + \sqrt{-d})/2)|$ for the seven odd $d = 7, 11, 19, 27, 43, 67, 163$ with $h(-d) = 1$ (dots), on a log scale against $\sqrt d$, with the curve $e^{\pi\sqrt d}$ (solid). Each of these j-values is negative. The ratio $|j|/e^{\pi\sqrt d}$ is about $0.83$ for $d = 7$, and differs from 1 by less than $10^{-14}$ for $d = 163$. The case $d = 3$, with $j = 0$, is left out.
:::

::: check chk:cmul-j-values
1. Which reduced form gives the curve with endomorphism ring $\mathbb{Z}[\sqrt{-3}]$, and what is its j-invariant?
2. Why is $j(\tau_f)$ real when $b = 0$ or $b = a$?
3. How many isomorphism classes of curves over $\mathbb{C}$ have endomorphism ring $\mathbb{Z}[\sqrt{-5}]$?
:::
