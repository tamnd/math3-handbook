---
title: Ideals and forms
---

The norm on the ideal $\mathfrak{p}_2$ gave the form $2x^2 + 2xy + 3y^2$ in @sec:qfld-opening. In this section every ideal gives a form, and every form comes from an ideal. Then we count forms.

## Forms and their classes

A *form* is a polynomial $f(x, y) = ax^2 + bxy + cy^2$ with $a, b, c \in \mathbb{Z}$. We write it $[a, b, c]$. Its discriminant is $b^2 - 4ac$. It is *primitive* if $\gcd(a, b, c) = 1$. From
$$ 4a f(x, y) = (2ax + by)^2 - (b^2 - 4ac)y^2 $$ {#eq:qfld-complete-square}
we see that a form of negative discriminant takes values of one sign. It is *positive definite* if this sign is positive, that is, if $a > 0$. A form of positive discriminant takes positive and negative values.

If $d$ is fundamental, every form of discriminant $d$ is primitive. If a prime $p$ divided $a$, $b$ and $c$, then $d/p^2 = (b/p)^2 - 4(a/p)(c/p)$ would be $0$ or $1$ modulo $4$. For odd $p$ this contradicts that $p^2 \nmid d$. For $p = 2$ it contradicts that $d/4 = m \equiv 2, 3 \pmod 4$.

We may change the variables by an integer matrix of determinant $1$. Two forms $f$ and $g$ are *properly equivalent*, $f \sim g$, if
$$ g(x, y) = f(px + qy, rx + sy), \qquad p, q, r, s \in \mathbb{Z}, \quad ps - qr = 1 . $$ {#eq:qfld-equivalence}
These matrices form the group $\mathrm{SL}_2(\mathbb{Z})$, so this is an equivalence relation. A *class of forms* is a class for proper equivalence. The discriminant is multiplied by $(ps - qr)^2 = 1$, and equivalent forms have the same values. Two steps are used all the time:
$$ [a, b, c] \sim [a, b + 2ak, ak^2 + bk + c], \qquad [a, b, c] \sim [c, -b, a] . $$ {#eq:qfld-steps}
The first one replaces $x$ by $x + ky$, and the second one replaces $(x, y)$ by $(-y, x)$. If the determinant $-1$ were allowed too, $[a, b, c]$ and $[a, -b, c]$ would always be equivalent. The group structure below would be lost.

## From ideals to forms

Let $\mathfrak{a}$ be a nonzero fractional ideal of $\mathcal{O}_K$. We put $\operatorname{N}\mathfrak{a} = \operatorname{N}(n\mathfrak{a})/n^2$, where $n$ is a positive integer with $n\mathfrak{a} \subseteq \mathcal{O}_K$. By @thm:idfn-norm-multiplicative this does not depend on $n$, and the norm stays multiplicative. By @prop:idfn-norm-principal we have $\operatorname{N}(\lambda\mathcal{O}_K) = \lvert \operatorname{N}(\lambda) \rvert$.

Let $\alpha, \beta$ be a basis of $\mathfrak{a}$ over $\mathbb{Z}$. By @prop:nrmd-change and @prop:idfn-norm-determinant, after multiplication by $n$, $(\alpha\beta' - \alpha'\beta)^2 = \operatorname{disc}(\alpha, \beta) = (\operatorname{N}\mathfrak{a})^2 d$. So $\alpha'\beta - \alpha\beta' = \pm\operatorname{N}\mathfrak{a}\sqrt d$. We call the basis *oriented* if the sign is $+$. For $d < 0$ this means that $\beta/\alpha$ lies in the upper half plane. One of $(\alpha, \beta)$ and $(\alpha, -\beta)$ is oriented, and two oriented bases differ by a matrix of $\mathrm{SL}_2(\mathbb{Z})$. The form of an oriented basis is
$$ f_{\mathfrak{a}}(x, y) = \frac{\operatorname{N}(\alpha x + \beta y)}{\operatorname{N}\mathfrak{a}} . $$ {#eq:qfld-form-of-ideal}

::: example ex:qfld-form-of-ideal (The ideals with a rational integer as a basis element)
By @prop:idfn-quadratic-ideals every ideal of $\mathcal{O}_K$ is a rational multiple of
$$ \mathfrak{a} = \mathbb{Z}a + \mathbb{Z}\frac{b + \sqrt d}{2}, \qquad a \geq 1, \quad b^2 - d = 4ac \text{ with } c \in \mathbb{Z} , $$ {#eq:qfld-standard-ideal}
where $b$ is a number modulo $2a$, and $\operatorname{N}\mathfrak{a} = a$. The basis is oriented, since $\alpha'\beta - \alpha\beta' = a\sqrt d$. Its form is
$$ \frac1a\Bigl(a^2x^2 + abxy + \frac{b^2 - d}{4}y^2\Bigr) = ax^2 + bxy + cy^2 . $$
So $[a, b, c]$ and the ideal @eq:qfld-standard-ideal belong together. For $\mathcal{O}_K$ we take $a = 1$ and $b = 0$ or $1$. The form is the *principal form* $x^2 - \frac d4y^2$ or $x^2 + xy + \frac{1 - d}{4}y^2$.
:::

Which ideals give equivalent forms? An element $\lambda$ of negative norm changes the sign in @eq:qfld-form-of-ideal, so the usual classes are too large. Two ideals are in the same *narrow class* if $\mathfrak{a} = \lambda\mathfrak{b}$ with $\operatorname{N}(\lambda) > 0$. We write $[\mathfrak{a}]^+$ for the narrow class.

::: definition def:qfld-narrow (Narrow class group)
The **narrow class group** $\operatorname{Cl}^+(K)$ is the group of nonzero fractional ideals of $\mathcal{O}_K$ modulo the group of the principal ideals $\lambda\mathcal{O}_K$ with $\operatorname{N}(\lambda) > 0$. Its order is $h^+(d)$, and the order of $\operatorname{Cl}(K)$ is $h(d)$, the class number.
:::

::: lean def:qfld-narrow
:::

For $d < 0$ every norm of a nonzero element is positive, so $\operatorname{Cl}^+(K) = \operatorname{Cl}(K)$. For $d > 0$ the group $\operatorname{Cl}(K)$ is a quotient of $\operatorname{Cl}^+(K)$. We compare them in @prop:qfld-narrow. In both cases $[\mathfrak{a}']^+$ is the inverse of $[\mathfrak{a}]^+$, because $\mathfrak{a}\mathfrak{a}' = (\operatorname{N}\mathfrak{a})$ (@lem:idfn-conjugate) and $\operatorname{N}(\operatorname{N}\mathfrak{a}) > 0$.

::: theorem thm:qfld-forms (Narrow classes of ideals are classes of forms) {lean="none: Mathlib has no binary quadratic forms with their classes under the changes of variables of determinant 1"}
Let $d$ be a fundamental discriminant. The map $\mathfrak{a} \mapsto f_{\mathfrak{a}}$ gives a bijection from $\operatorname{Cl}^+(K)$ to the classes of forms of discriminant $d$, where for $d < 0$ only the positive definite forms are taken.
:::

::: proof
*The form is integral of discriminant $d$.* The coefficients are $\alpha\alpha'$, $\alpha\beta' + \alpha'\beta$ and $\beta\beta'$, divided by $\operatorname{N}\mathfrak{a}$. These three numbers are rational and lie in $\mathfrak{a}\mathfrak{a}' = \operatorname{N}\mathfrak{a} \cdot \mathcal{O}_K$, so the quotients are integers. The discriminant is $(\alpha\beta' - \alpha'\beta)^2/(\operatorname{N}\mathfrak{a})^2 = d$. For $d < 0$ the values are positive.

*The class is well defined.* Another oriented basis gives a properly equivalent form. If $\operatorname{N}(\lambda) > 0$, then $\lambda\alpha, \lambda\beta$ is a basis of $\lambda\mathfrak{a}$. It is oriented, because $\alpha'\beta - \alpha\beta'$ is multiplied by $\operatorname{N}(\lambda)$. The numerator and the denominator of @eq:qfld-form-of-ideal are both multiplied by $\operatorname{N}(\lambda)$, so the form is the same.

*Surjective.* Let $f = [a, b, c]$ have discriminant $d$. If $d > 0$ and $a < 0$, choose coprime integers $p, r$ with $f(p, r) > 0$ and complete them to a matrix of determinant $1$. The new first coefficient is $f(p, r)$. So we may assume $a > 0$, and @ex:qfld-form-of-ideal gives an ideal with the form $f$.

*Injective.* Let $\mathfrak{a}$ and $\mathfrak{b}$ have equivalent forms. After a change of basis both have the same form $[a, b, c]$, for the oriented bases $\alpha, \beta$ and $\gamma, \delta$. Put $\theta = \beta/\alpha$. From $\operatorname{N}(\alpha x + \beta y) = \operatorname{N}(\alpha)(x + \theta y)(x + \theta'y)$ and $\operatorname{N}(\alpha) = a\operatorname{N}\mathfrak{a}$ we get $\theta + \theta' = b/a$. The orientation gives $\theta - \theta' = \operatorname{N}\mathfrak{a}\sqrt d/\operatorname{N}(\alpha) = \sqrt d/a$. So
$$ \frac\beta\alpha = \theta = \frac{b + \sqrt d}{2a} , $$ {#eq:qfld-root}
and $\delta/\gamma$ is the same number. Hence $\mathfrak{b} = \gamma(\mathbb{Z} + \mathbb{Z}\theta) = \lambda\mathfrak{a}$ with $\lambda = \gamma/\alpha$. Its norm is $\operatorname{N}(\gamma)/\operatorname{N}(\alpha) = \operatorname{N}\mathfrak{b}/\operatorname{N}\mathfrak{a} > 0$.
:::

The class of $\mathfrak{a}'$ belongs to $[a, -b, c]$, since $\alpha', -\beta'$ is an oriented basis of $\mathfrak{a}'$. This form is the *opposite* of $[a, b, c]$, and it takes the same values. The next lemma says what the values mean.

::: lemma lem:qfld-values (Values of a form are norms of ideals) {lean="none: the lemma uses the binary quadratic forms attached to ideals, which Mathlib does not have"}
Let $n$ be a positive integer. The form $f_{\mathfrak{a}}$ takes the value $n$ exactly when the narrow class of $\mathfrak{a}$ contains an ideal of $\mathcal{O}_K$ of norm $n$.
:::

::: proof
Since $f_{\mathfrak{a}}$ and $f_{\mathfrak{a}'}$ have the same values, we may look for an ideal $\mathfrak{c}$ in the class of $\mathfrak{a}'$. If $n = f_{\mathfrak{a}}(x, y)$, put $\xi = \alpha x + \beta y$. Then $\xi \in \mathfrak{a}$, so $\xi\mathcal{O}_K = \mathfrak{a}\mathfrak{c}$ with an ideal $\mathfrak{c}$ of $\mathcal{O}_K$. Here $\operatorname{N}(\xi) = n\operatorname{N}\mathfrak{a} > 0$, so $\operatorname{N}\mathfrak{c} = n$ and $\mathfrak{c}$ is in the inverse class. Conversely, if $\mathfrak{a}\mathfrak{c} = \xi\mathcal{O}_K$ with $\operatorname{N}(\xi) > 0$ and $\operatorname{N}\mathfrak{c} = n$, then $\xi \in \mathfrak{a}$ and $f_{\mathfrak{a}}$ takes the value $\operatorname{N}(\xi)/\operatorname{N}\mathfrak{a} = n$.
:::

For a prime $p$ this is precise. If $p$ is inert, no form of discriminant $d$ takes the value $p$. If $p = \mathfrak{p}\mathfrak{p}'$ or $p = \mathfrak{p}^2$ as ideals, the forms with the value $p$ are those in the classes of $\mathfrak{p}$ and $\mathfrak{p}'$. These two classes are inverse to each other.

## Reduced forms

Let $d < 0$. We now choose one form in each class.

::: theorem thm:qfld-reduced (Reduced forms of negative discriminant) {lean="none: Mathlib has no reduction theory of positive definite binary quadratic forms"}
Let $d < 0$ be a fundamental discriminant. Every class of positive definite forms of discriminant $d$ contains exactly one form $[a, b, c]$ with
$$ \lvert b \rvert \leq a \leq c, \qquad \text{and } b \geq 0 \text{ if } \lvert b \rvert = a \text{ or } a = c . $$ {#eq:qfld-reduced}
It satisfies $a \leq \sqrt{\lvert d \rvert/3}$. So the class number $h(d)$ is finite, and it is the number of these *reduced forms*.
:::

::: proof
*Existence.* Take in the class a form $[a, b, c]$ with the least possible $a$. By the first step of @eq:qfld-steps we can reach $-a < b \leq a$ without a change of $a$. By the second step $c$ is a first coefficient too, so $c \geq a$. If $a = c$ and $b < 0$, the second step gives $[a, -b, a]$. So all conditions hold.

*The bound.* We have $\lvert d \rvert = 4ac - b^2 \geq 4a^2 - a^2 = 3a^2$. For each $a$ there are finitely many $b$, and $c$ is determined by $a$ and $b$.

*Uniqueness.* Let $f = [a, b, c]$ satisfy @eq:qfld-reduced. For $x, y$ both different from $0$, let $\mu = \min(\lvert x \rvert, \lvert y \rvert)$. Then
$$ f(x, y) \geq a x^2 - \lvert b \rvert\lvert xy \rvert + cy^2 \geq (a - \lvert b \rvert + c)\mu^2 \geq c . $$ {#eq:qfld-minima}
To see the second step, let $\lvert x \rvert \geq \lvert y \rvert$. Then $ax^2 - \lvert b \rvert\lvert xy \rvert \geq (a - \lvert b \rvert)x^2 \geq (a - \lvert b \rvert)y^2$. The other case is the same with $c$ in place of $a$. So $a$ is the least value of $f$ at a nonzero vector, and the values at vectors that are not on the axis $y = 0$ are at least $c$, with $f(0, 1) = c$.

Let $g = [a_1, b_1, c_1]$ be a second form in the class with @eq:qfld-reduced. The least value is the same, so $a_1 = a$. If $a < c$, then the only vectors with the value $a$ are $\pm(1, 0)$. So $g$ also has only two vectors with the value $a$, and hence $c_1 > a$. The matrix of @eq:qfld-equivalence sends $(1, 0)$ to $\pm(1, 0)$, so $g(x, y) = f(x + ky, y)$ for some $k$, and $b_1 = b + 2ak$. Both $b$ and $b_1$ are in the interval $-a < b \leq a$, so $b_1 = b$ and $g = f$. If $a = c$, then $c_1 = a$ too, since otherwise the first case with $f$ and $g$ exchanged gives $c > a$. Then $b_1^2 = d + 4a^2 = b^2$, and both are $\geq 0$. So $g = f$.
:::

How often does a form take a value? The matrices of $\mathrm{SL}_2(\mathbb{Z})$ that do not change $f_{\mathfrak{a}}$ carry an oriented basis of $\mathfrak{a}$ to another one with the same form. By @eq:qfld-root the two bases differ by a factor $\lambda$ with $\lambda\mathfrak{a} = \mathfrak{a}$ and $\operatorname{N}(\lambda) = 1$. So these matrices correspond to the units of norm $1$. For $d < 0$ there are $w = 2$ of them, but $w = 4$ for $d = -4$ and $w = 6$ for $d = -3$. By the proof of @lem:qfld-values the solutions of $f_{\mathfrak{a}}(x, y) = p$ come from $\mathfrak{p}$ and $\mathfrak{p}'$. So a prime $p$ that splits is taken $w$ times by each of two opposite classes, or $2w$ times by a class of order at most $2$. For example $29 = x^2 + 5y^2$ has the four solutions $(\pm 3, \pm 2)$, and $3 = 2x^2 + xy + 3y^2$ has the two solutions $(0, \pm 1)$.

The proof of existence is an algorithm. Shift $b$ into $-a < b \leq a$, exchange $a$ and $c$ if $c < a$, and repeat. The first coefficient falls each time, so this ends. @fig:qfld-reduction follows the form $[31, 45, 17]$ of discriminant $-83$.

::: figure fig:qfld-reduction {fig=t2-qfld-reduction width=0.95}
The roots $\tau = (-b + \sqrt d)/(2a)$ of the forms on the way from $[31, 45, 17]$ to $[3, -1, 7]$. A shift moves $\tau$ to the strip $\lvert \operatorname{Re}\tau \rvert \leq \frac12$, and an exchange is the map $\tau \mapsto -1/\tau$, which lifts a point under the unit circle. The process stops in the shaded region.
:::

::: algorithm alg:qfld-class-number (Class number of a negative discriminant) {lean="none: the algorithm counts reduced forms, and Mathlib has no reduction theory of binary quadratic forms"}
Input: a fundamental discriminant $d < 0$, or for the first function a positive definite form. Output: the reduced form in the class of the given form; the list of all reduced forms, whose length is $h(d)$.

```go file=examples/T2/quadratic/quadratic.go region=classnumber
// Reduce returns the reduced form that is properly equivalent to the positive
// definite form f.
func Reduce(f Form) Form {
    a, b, c := f.A, f.B, f.C
    for {
        k := floorDiv(a-b, 2*a) // now -a < b + 2ak <= a
        b, c = b+2*a*k, c+k*b+a*k*k
        if a <= c {
            break
        }
        a, b, c = c, -b, a
    }
    if a == c {
        b = abs(b)
    }
    return Form{a, b, c}
}

// Reduced returns the reduced forms of the fundamental discriminant d < 0.
// Their number is the class number.
func Reduced(d int64) []Form {
    var fs []Form
    for a := int64(1); 3*a*a <= -d; a++ {
        for b := -a + 1; b <= a; b++ {
            if (b*b-d)%(4*a) != 0 {
                continue
            }
            c := (b*b - d) / (4 * a)
            if a < c || a == c && b >= 0 {
                fs = append(fs, Form{a, b, c})
            }
        }
    }
    return fs
}
```
:::

::: example ex:qfld-class-numbers (Small class numbers)
For $d = -20$ we need $a \leq \sqrt{20/3} < 3$ and $b$ even. The forms $[1, 0, 5]$ and $[2, 2, 3]$ are reduced. For $a = 2$, $b = 0$ the number $c = 20/8$ is not an integer. So $h(-20) = 2$.

For $d = -23$ we need $a \leq 2$ and $b$ odd. For $a = 1$ there is $[1, 1, 6]$. For $a = 2$ there are $[2, 1, 3]$ and $[2, -1, 3]$. So $h(-23) = 3$. The last two forms are opposite, and they are not properly equivalent (@fig:qfld-shapes).

For $d = -163$ we need $a \leq 7$ and $b$ odd with $\lvert b \rvert \leq a$. For $b = \pm 1, \pm 3, \pm 5, \pm 7$ the product $ac = (b^2 + 163)/4$ is $41$, $43$, $47$ or $53$. These are primes, so $a = 1$ and the only form is $[1, 1, 41]$. So $h(-163) = 1$. In the same way $h(-19) = 1$, since $a \leq 2$ and $ac = 5$ for $b = \pm 1$.

The program finds $h(-47) = 5$, $h(-56) = 4$, $h(-71) = 7$ and $h(-104) = 6$. The last number agrees with @prop:idfn-class-26.
:::

::: figure fig:qfld-shapes {fig=t2-qfld-shapes width=0.95}
The three classes for $d = -23$. On the left, the roots $\tau$ of the reduced forms in the region of reduced forms, with the letters of the pictures of their lattices. On the right, the lattices $\mathbb{Z} + \mathbb{Z}\tau$ for $[1, 1, 6]$, $[2, 1, 3]$ and $[2, -1, 3]$. The second and the third are mirror images of each other.
:::

::: pitfall pit:qfld-proper (Counting without the orientation)
The forms $[2, 1, 3]$ and $[2, -1, 3]$ take the same values, and the change $y \mapsto -y$ carries one to the other. If one counts them as one, one gets $2$ instead of $h(-23) = 3$. The number $2$ is not the order of a group here. But $[2, 2, 3]$ and $[2, -2, 3]$ are properly equivalent, by the shift $x \mapsto x - y$. So only one of them is on the list of reduced forms.
:::

::: check chk:qfld-forms
1. Find the form of the ideal $\mathbb{Z}3 + \mathbb{Z}(1 + \sqrt{-26})$. Is it reduced?
2. Show that $[3, 4, 6]$ and $[3, -4, 6]$ are not in the same class, and that $[5, 4, 5]$ and $[5, -4, 5]$ are.
3. Which positive integers $n \leq 10$ are values of $[2, 1, 3]$? Find for $n = 4$ an ideal of norm $4$ in its class.
:::
