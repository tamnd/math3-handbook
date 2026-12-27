---
title: The real closure
---

Each field lies in an algebraically closed field, and the smallest one is unique up to isomorphism. For an ordered field the analogue is a real closed field that is algebraic over it and extends its order. This section proves that it exists and that it is unique in a strong sense: between two of them there is exactly one isomorphism over the field. Tarski's theorem in Section 6.6 rests on this.

::: definition def:rcfm-real-closure (Real closure)
Let $(K, <)$ be an ordered field. A **real closure** of $(K, <)$ is a real closed field $R \supseteq K$ that is algebraic over $K$ and whose order extends the order of $K$.
:::

## Existence

::: theorem thm:rcfm-real-closure (Existence and uniqueness of the real closure)
Let $(K, <)$ be an ordered field.

1. $(K, <)$ has a real closure.
2. If $R$ and $R'$ are real closures of $(K, <)$, then there is exactly one isomorphism of fields $\varphi : R \to R'$ that is the identity on $K$. It preserves the order.
:::

::: proof
1. Let $C$ be an algebraic closure of $K$ (@thm:aclo-existence). For each $a \in K$ with $a > 0$ choose a root $\sqrt{a}$ of $x^2 - a$ in $C$, and let $L \subseteq C$ be the field that $K$ and these roots generate. We show this claim: if $a_1, \dots, a_n \in K$ are $> 0$ and $b_1, \dots, b_n \in L$ are not all $0$, then $\sum_i a_i b_i^2 \neq 0$.

The elements $b_i$ lie in a field $F_m = K(\sqrt{d_1}, \dots, \sqrt{d_m})$ with $d_j > 0$ in $K$. We use induction on $m$. For $m = 0$ the sum is $> 0$ in $K$. Let $F = F_{m-1}$ and $d = d_m$, and suppose that $\sqrt{d} \notin F$, since otherwise $F_m = F$. Then each $b_i = u_i + v_i \sqrt{d}$ with $u_i, v_i \in F$, not all $0$. The part of $\sum_i a_i b_i^2$ without $\sqrt{d}$ is
$$ \sum_i a_i u_i^2 + \sum_i (a_i d) \, v_i^2 , $$
and $a_i d > 0$ in $K$. By induction it is not $0$, so $\sum_i a_i b_i^2 \neq 0$.

If $-1 = c_1^2 + \dots + c_k^2$ in $L$, then $1 \cdot 1^2 + 1 \cdot c_1^2 + \dots + 1 \cdot c_k^2 = 0$, against the claim. So $L$ is formally real. Thus the set of formally real fields $F$ with $L \subseteq F \subseteq C$ is not empty. The union of a chain of such fields is again one, so by Zorn's lemma (@thm:cho-zorn) there is a maximal one, $R$. Let $R''$ be a formally real algebraic extension of $R$. By part 1 of @thm:aclo-uniqueness there is an embedding of $R''$ into $C$ over $R$, and its image is a formally real field between $R$ and $C$. By maximality $R'' = R$. So $R$ is real closed, and it is algebraic over $K$. If $a \in K$ and $a > 0$, then $a = (\sqrt{a})^2$ is a square in $R$, so $a > 0$ in the order of $R$ by @cor:rcfm-intermediate.

2. Let $\alpha \in R$, and let $f$ be its minimal polynomial over $K$. The roots of $f$ in $R$ are finitely many, and $\alpha$ is the $j$-th of them in increasing order, for some $j$. By part 2 of @cor:rcfm-sturm-line the polynomial $f$ has as many roots in $R'$ as in $R$. Let $\varphi(\alpha)$ be the $j$-th root of $f$ in $R'$. Each $\beta \in R'$ is algebraic over $K$ and arises in this way from exactly one $\alpha$, so $\varphi$ is a bijection. For $c \in K$ we have $f = x - c$ and $\varphi(c) = c$.

Let $\alpha, \beta \in R$. Let $p$ be the product of the different minimal polynomials of $\alpha$, $\beta$, $\alpha + \beta$ and $\alpha \beta$. Let $a_1 < \dots < a_n$ be the roots of $p$ in $R$. The field
$$ F = K\bigl(a_1, \dots, a_n, \sqrt{a_2 - a_1}, \dots, \sqrt{a_n - a_{n-1}}\bigr) \subseteq R $$
is finite over $K$, and the square roots exist in $R$ since $a_{l+1} - a_l > 0$. In characteristic $0$ the primitive element theorem (@thm:sepn-primitive-element) gives $F = K(\gamma)$. Let $h$ be the minimal polynomial of $\gamma$. It has a root in $R$, so it has a root $\gamma'$ in $R'$, by @cor:rcfm-sturm-line again. Thus there is an embedding $\psi : F \to R'$ over $K$ with $\psi(\gamma) = \gamma'$.

The embedding $\psi$ maps roots of $p$ to roots of $p$, and
$$ \psi(a_{l+1}) - \psi(a_l) = \psi\bigl(\sqrt{a_{l+1} - a_l}\bigr)^2 > 0 . $$
So $\psi(a_1) < \dots < \psi(a_n)$ are $n$ roots of $p$ in $R'$. The polynomial $p$ has exactly $n$ roots in $R'$, so these are all of them, and the $l$-th goes to the $l$-th. Let $f$ be a factor of $p$. Its roots in $R$ are among the $a_l$, the map $\psi$ keeps their order, and $f$ has as many roots in $R'$ as in $R$. So the $j$-th root of $f$ in $R$ goes to the $j$-th root of $f$ in $R'$. Hence $\psi$ agrees with $\varphi$ on $\alpha$, $\beta$, $\alpha + \beta$ and $\alpha \beta$. Since $\psi$ is a ring homomorphism, $\varphi(\alpha + \beta) = \varphi(\alpha) + \varphi(\beta)$ and $\varphi(\alpha \beta) = \varphi(\alpha) \varphi(\beta)$. If $\alpha < \beta$, then $\varphi(\alpha) = \psi(\alpha) < \psi(\beta) = \varphi(\beta)$. So $\varphi$ is an isomorphism over $K$ that preserves the order.

Let $\theta : R \to R'$ be any isomorphism over $K$. It preserves the order by @cor:rcfm-intermediate, and it maps the roots of $f$ in $R$ to those in $R'$. So it maps the $j$-th root to the $j$-th root, and $\theta = \varphi$.
:::

In particular a real closure of $(K, <)$ has no automorphism over $K$ except the identity. For the algebraic closure this is false: complex conjugation is an automorphism of the algebraic closure of $\mathbb{Q}$ in $\mathbb{C}$.

@fig:rcfm-closure shows the two real closures and the isomorphism between them.

::: figure fig:rcfm-closure {fig=f8-rcfm-closure width=0.72}
An ordered field $K$ and two real closures $R$ and $R'$. Both are algebraic over $K$, and exactly one isomorphism $\varphi$ over $K$ connects them. It maps the $j$-th root of each polynomial over $K$ to the $j$-th root. The algebraic closure of $K$ contains both and is left out.
:::

## The order matters

::: example ex:rcfm-two-closures (Two real closures of one field)
Let $K = \mathbb{Q}(\sqrt{2})$ with the two orders $<_1$ and $<_2$ of @ex:rcfm-two-orders. Let $R_1$ and $R_2$ be real closures of $(K, <_1)$ and $(K, <_2)$. As fields they are isomorphic: both are real closures of $\mathbb{Q}$, so part 2 of the theorem for $\mathbb{Q}$ gives an isomorphism. But no isomorphism $\theta : R_1 \to R_2$ is the identity on $K$. Since $\sqrt{2} >_1 0$, there is $\gamma \in R_1$ with $\gamma^2 = \sqrt{2}$. Then $\theta(\gamma)^2 = \sqrt{2}$ in $R_2$, so $\sqrt{2} >_2 0$, which is false.
:::

The real closure of $\mathbb{Q}$ is the field of the real algebraic numbers. This follows from the next corollary with $K = \mathbb{Q}$ and the field $\mathbb{R}$.

::: corollary cor:rcfm-algebraic-part (The algebraic part of a real closed field)
Let $R$ be real closed, and let $K \subseteq R$ be a subfield with the order of $R$. Then the set $K^{\mathrm{a}}$ of the elements of $R$ that are algebraic over $K$ is a real closure of $K$.
:::

::: proof
The set $K^{\mathrm{a}}$ is a field, algebraic over $K$, and it is formally real since $R$ is. We check condition 2 of @thm:rcfm-equivalents. Let $a \in K^{\mathrm{a}}$. One of $a$ and $-a$ is a square $b^2$ with $b \in R$, and $b$ is algebraic over $K^{\mathrm{a}}$, hence over $K$, so $b \in K^{\mathrm{a}}$. A polynomial of odd degree over $K^{\mathrm{a}}$ has a root in $R$, and the same argument puts it in $K^{\mathrm{a}}$. The order of $K^{\mathrm{a}}$ is the one of $R$, so it extends the order of $K$.
:::

::: check chk:rcfm-real-closure

1. Let $R$ be a real closure of $\mathbb{Q}$, and let $\varphi$ be the isomorphism from the field of the real algebraic numbers to $R$. Show that $\varphi(\sqrt{2}) + \varphi(\sqrt{3})$ is the largest root of $x^4 - 10 x^2 + 1$ in $R$.
2. Why does the proof of existence need the square roots of the positive elements before it uses Zorn's lemma? What could go wrong for $\mathbb{Q}(\sqrt{2})$ with the order $<_2$?
3. Show that $\mathbb{R}$ has no automorphism other than the identity.
:::
