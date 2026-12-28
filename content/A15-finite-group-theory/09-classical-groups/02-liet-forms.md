---
title: Forms over finite fields
---

Over the real numbers a quadratic form has a signature, and there are many of them. Over a finite field there are far fewer forms: in each dimension one alternating form or none, one Hermitian form, and at most two quadratic forms up to a factor. In this section we find them all.

## Three kinds of forms

::: definition def:liet-forms (Spaces with a form) {lean="none: Mathlib has the three kinds of forms separately, and the ties are not made yet"}
Let $V$ be a vector space of dimension $n \ge 1$, and consider three cases.

1. *Alternating:* $V$ is a space over $\mathbb{F}_q$, and $B$ is an [[alternating-form]] on $V$.
2. *Hermitian:* $V$ is a space over $\mathbb{F}_{q^2}$. We write $\bar a = a^q$. The form $B$ is linear in the second variable, additive in the first one, and $B(av, w) = \bar aB(v, w)$ and $B(w, v) = \overline{B(v, w)}$. It is the analogue over $\mathbb{F}_{q^2}$ of a [[hermitian-form]] over the complex numbers.
3. *Quadratic:* $V$ is a space over $\mathbb{F}_q$, and $Q$ is a [[quadratic-form-field|quadratic form]] with the polar form $B(v, w) = Q(v + w) - Q(v) - Q(w)$.

For a subset $W$ of $V$ let $W^\perp = \{v \in V : B(w, v) = 0 \text{ for all } w \in W\}$. The form is *nondegenerate* if $V^\perp = 0$ in cases 1 and 2, and if $Q(v) \ne 0$ for all $v \ne 0$ in $V^\perp$ in case 3.

A vector $v \ne 0$ is *isotropic* if $B(v, v) = 0$ in cases 1 and 2, and if $Q(v) = 0$ in case 3. A subspace is *totally isotropic* if $B$, and in case 3 also $Q$, is 0 on it. It is *anisotropic* if it contains no isotropic vector. A *hyperbolic pair* consists of two isotropic vectors $e, f$ with $B(e, f) = 1$. An *isometry* is an injective linear map that keeps $B$, and in case 3 also $Q$.
:::

The map $a \mapsto \bar a$ is the automorphism of order 2 of $\mathbb{F}_{q^2}$, since $a^{q^2} = a$ (@prop:pslq-finite-field). In case 1 each vector $v \ne 0$ is isotropic. In case 3 we have $B(v, v) = Q(2v) - 2Q(v) = 2Q(v)$. So for odd $q$ the form $B$ determines $Q$. For even $q$ it does not, and $B$ is alternating. Then many books call the vectors with $Q(v) = 0$ singular.

::: pitfall pit:liet-radical (Odd dimension in characteristic 2)
Let $q$ be even and let $Q(x, y, z) = xy + z^2$ on $\mathbb{F}_q^3$. The polar form is $x_1y_2 + x_2y_1$, and $(0, 0, 1)$ is orthogonal to all vectors. Still the form is nondegenerate in our sense, because $Q(0, 0, 1) = 1$. If we asked for $V^\perp = 0$, we would lose all spaces of odd dimension over these fields, since an alternating form with $V^\perp = 0$ needs an even dimension.
:::

::: lemma lem:liet-hyperbolic (Hyperbolic pairs) {lean="none: not in Mathlib in this form"}
Let $V$ be a space with a nondegenerate form.

1. $V^\perp = 0$, except in case 3 with $q$ even and $n$ odd. Then $\dim V^\perp = 1$.
2. Each isotropic vector $e$ belongs to a hyperbolic pair $(e, f)$.
3. If $(e, f)$ is a hyperbolic pair, then $V = \langle e, f \rangle \oplus \{e, f\}^\perp$, and the form is nondegenerate on $\{e, f\}^\perp$.
4. Let $e_1, \dots, e_k$ be a basis of a totally isotropic subspace $T$. Then there are $f_1, \dots, f_k$ such that the $(e_i, f_i)$ are hyperbolic pairs and the planes $\langle e_i, f_i \rangle$ are pairwise orthogonal. So $2k \le n$.
:::

::: proof
For 1, consider case 3. If $q$ is odd and $v \in V^\perp$, then $2Q(v) = B(v, v) = 0$, so $v = 0$. Let $q$ be even. Then squaring is a bijection of $\mathbb{F}_q$. For nonzero $u, v \in V^\perp$ there is an $a$ with $a^2 = Q(v)/Q(u)$. Since $B(u, v) = 0$, we get $Q(au + v) = a^2Q(u) + Q(v) = 2Q(v) = 0$. So $au + v = 0$, and $\dim V^\perp \le 1$. The form $B$ is alternating, and it induces an alternating form on $V/V^\perp$ whose radical is 0. By @thm:form-symplectic-basis this space has even dimension. So $\dim V^\perp = 1$ if and only if $n$ is odd.

For 2, the vector $e$ is not in $V^\perp$. So there is a $w$ with $B(e, w) = 1$. In case 1 let $f = w$. In case 3 let $f = w - Q(w)e$. Then $Q(f) = Q(w) - Q(w)B(e, w) = 0$. In case 2 let $f = w + ae$. Then $B(f, f) = B(w, w) + a + \bar a$, because $B(w, e) = \bar 1 = 1$. We need $a + \bar a = -B(w, w)$, and here $\overline{B(w, w)} = B(w, w)$ means $B(w, w) \in \mathbb{F}_q$. The map $a \mapsto a + a^q$ is additive with values in $\mathbb{F}_q$, and its kernel has at most $q$ elements, the roots of $X^q + X$. So its image has at least $q^2/q = q$ elements, and it is onto.

For 3, let $\delta = B(f, e)$, which is $-1$ in case 1 and 1 otherwise. For $w \in V$ the vector $w - \delta^{-1}B(f, w)e - B(e, w)f$ is orthogonal to $e$ and $f$. So $V = \langle e, f \rangle + U$ with $U = \{e, f\}^\perp$. The intersection is 0, because $B(e, ae + bf) = b$ and $B(f, ae + bf) = \delta a$. A vector of $U$ that is orthogonal to $U$ is orthogonal to $V$. So it is 0 in cases 1 and 2, and in case 3 it is 0 or $Q$ is not 0 on it.

For 4, the space $T \cap V^\perp$ is 0, since the form is nondegenerate. So the linear forms $B(e_i, \cdot)$ are linearly independent on $V$: if $\sum_i \bar a_iB(e_i, \cdot) = 0$, then $\sum_i a_ie_i \in V^\perp$. Hence there is a $w$ with $B(e_1, w) = 1$ and $B(e_i, w) = 0$ for $i > 1$. As in part 2 we add a multiple of $e_1$ to $w$ and get an isotropic $f_1$ with the same values $B(e_i, f_1)$. The vectors $e_2, \dots, e_k$ lie in $\{e_1, f_1\}^\perp$. By part 3 we can go on in this space.
:::

The largest dimension of a totally isotropic subspace is called the *Witt index* of the space. By part 4 it is at most $n/2$. The [[witt-index]] of a quadratic form over any field is studied in T5.

For alternating forms the classification is @thm:form-symplectic-basis: a nondegenerate alternating form lives on a space of even dimension $n = 2m$, and there is a basis of $m$ pairwise orthogonal hyperbolic pairs. So for each $m$ there is one form up to isometry, and its Witt index is $m$. We call such a basis a [[symplectic-basis]], as in A2.

## Quadratic forms

Look first at the smallest fields.

::: example ex:liet-two-planes (Two forms on a plane)
On $\mathbb{F}_2^2$ the form $xy$ is 0 at $(0, 0)$, $(1, 0)$ and $(0, 1)$. The form $x^2 + xy + y^2$ is 0 only at $(0, 0)$, so it is anisotropic. A quadratic form $ax^2 + bxy + cy^2$ with $b = 0$ is the square of a linear form and is degenerate. So there are four nondegenerate forms. Three of them, $xy$, $x^2 + xy$ and $xy + y^2$, are products of two linear forms, and the fourth one is $x^2 + xy + y^2$.

On $\mathbb{F}_3^2$ the form $x^2 - y^2 = (x - y)(x + y)$ has five zeros. The form $x^2 + y^2$ has only one, since $-1$ is not a square in $\mathbb{F}_3$. @fig:liet-forms shows the two kinds for $q = 5$.
:::

::: figure fig:liet-forms {fig=a15-liet-forms width=0.9}
Two quadratic forms on the plane $\mathbb{F}_5^2$. Each cell contains the value of the form at the point $(x, y)$. Left: $x^2 - y^2$ is 0 on two lines, which gives 9 zeros. Right: $x^2 - 2y^2$ is 0 only at the origin, because 2 is not a square modulo 5.
:::

An anisotropic plane exists over each $\mathbb{F}_q$. The *norm* $N(z) = z\bar z = z^{q+1}$ maps $\mathbb{F}_{q^2}$ to $\mathbb{F}_q$. On the space $\mathbb{F}_{q^2}$ of dimension 2 over $\mathbb{F}_q$ it is a quadratic form, with the polar form $z\bar w + \bar zw$. It is 0 only at $z = 0$. The norm maps $\mathbb{F}_{q^2}^\times$ onto $\mathbb{F}_q^\times$. In fact the group $\mathbb{F}_{q^2}^\times$ is cyclic of order $(q - 1)(q + 1)$, so the kernel of $z \mapsto z^{q+1}$ has $q + 1$ elements and the image has $q - 1$.

::: theorem thm:liet-forms (Quadratic forms over a finite field) {lean="none: Mathlib has no classification of quadratic forms over finite fields"}
Let $V$ be a space of dimension $n$ over $\mathbb{F}_q$ with a nondegenerate quadratic form.

1. If $n = 2m$, then $V$ is isometric to exactly one of the two spaces with the forms
$$
Q^+ = x_1y_1 + \cdots + x_my_m \qquad \text{and} \qquad Q^- = x_1y_1 + \cdots + x_{m-1}y_{m-1} + N(z),
$$
where $z \in \mathbb{F}_{q^2}$. We say that $V$ has *type* $+$ or $-$. The Witt index is $m$ for type $+$ and $m - 1$ for type $-$.
2. If $n = 2m + 1$, then $V$ is isometric to a space with the form $Q_c = x_1y_1 + \cdots + x_my_m + cz^2$ with $c \ne 0$, and the Witt index is $m$. The forms $Q_c$ and $Q_d$ are isometric if and only if $c/d$ is a square. So there is one class for even $q$. For odd $q$ there are two classes, and one consists of the multiples of the forms in the other one by a nonsquare.
:::

::: proof
*Plan of the proof.* We split off hyperbolic pairs as long as there are isotropic vectors. What remains is anisotropic, and we show that it has dimension at most 2. Then we find all anisotropic spaces. Finally we count zeros to see that the two types are different.

*Step 1: a space of dimension $n \ge 3$ has an isotropic vector.* Let $q$ be odd. By @thm:form-orthogonal-basis there is an orthogonal basis, and for three of its vectors we get $Q(xv_1 + yv_2 + zv_3) = ax^2 + by^2 + cz^2$ with $a, b, c \ne 0$. There are $(q + 1)/2$ squares in $\mathbb{F}_q$, with 0. So the sets $\{ax^2\}$ and $\{-c - by^2\}$ have $(q + 1)/2$ elements each, and they have a common element. This gives a zero $(x, y, 1)$. Let $q$ be even and $u \ne 0$. The space $\{u\}^\perp$ contains $u$ and has dimension at least $n - 1 \ge 2$. Take $w \in \{u\}^\perp$ outside $\langle u \rangle$. If $Q(u) \ne 0$, choose $a$ with $a^2 = Q(w)/Q(u)$. Then $Q(au + w) = a^2Q(u) + Q(w) = 0$ and $au + w \ne 0$.

*Step 2: splitting.* By Step 1 and @lem:liet-hyperbolic we can write $V$ as an orthogonal sum of planes $\langle e_i, f_i \rangle$ with hyperbolic pairs and an anisotropic space $V_0$ of dimension 0, 1 or 2. The form on the plane is $Q(xe_i + yf_i) = xy$.

*Step 3: an anisotropic plane is isometric to $\mathbb{F}_{q^2}$ with $N$.* First we find $u$ with $Q(u) = 1$. For even $q$ we multiply any $u \ne 0$ by a scalar. For odd $q$ the sets $\{ax^2\}$ and $\{1 - by^2\}$ meet as in Step 1. Let $w$ be a vector outside $\langle u \rangle$. Then $Q(xu + yw) = x^2 + sxy + ty^2$ for some $s, t \in \mathbb{F}_q$. As the plane is anisotropic, the polynomial $X^2 + sX + t$ has no root in $\mathbb{F}_q$. So it is irreducible, and it has a root $-\omega$ in the field $\mathbb{F}_{q^2}$. The other root is $-\bar\omega$. Hence $x^2 + sxy + ty^2 = (x + \omega y)(x + \bar\omega y) = N(x + \omega y)$. The map $xu + yw \mapsto x + \omega y$ is linear and injective, because $\omega \notin \mathbb{F}_q$. So it is an isometry.

*Step 4: the list.* If $n = 2m$, then $\dim V_0$ is 0 or 2, and the form is $Q^+$ or $Q^-$. If $n = 2m + 1$, then $\dim V_0 = 1$, and $Q(zv) = cz^2$ on $V_0 = \langle v \rangle$.

*Step 5: the two types are different.* Let $Z(V)$ be the number of $v \in V$ with $Q(v) = 0$, with the zero vector. Let $V = \langle e, f \rangle \oplus V'$ with a hyperbolic pair orthogonal to $V'$. The value $xy$ is 0 for $2q - 1$ pairs $(x, y)$, and it is $c$ for $q - 1$ pairs if $c \ne 0$. So
$$
Z(V) = (2q - 1)Z(V') + (q - 1)(q^{n-2} - Z(V')) = qZ(V') + (q - 1)q^{n-2} .
$$ {#eq:liet-split-count}
This says $Z(V) - q^{n-1} = q\,(Z(V') - q^{n-3})$. For the plane with $xy$ the difference $Z - q$ is $q - 1$, and for $N$ it is $1 - q$. For $n = 1$ we have $Z = 1$ and the difference 0. By induction on $m$
$$
Z(V) = q^{2m-1} \pm (q^m - q^{m-1}) \ \text{ for } n = 2m \text{ and type } \pm, \qquad Z(V) = q^{2m} \ \text{ for } n = 2m + 1 .
$$ {#eq:liet-zeros}
So the types $+$ and $-$ are not isometric.

*Step 6: the Witt index.* The vectors $e_i$ of Step 2 span a totally isotropic subspace. So the index is at least $m$ or $m - 1$ as stated. It is at most $n/2$ by @lem:liet-hyperbolic. For $n = 2m$ and a totally isotropic subspace of dimension $m$, part 4 of the lemma gives a basis of $m$ hyperbolic pairs. Then the type is $+$.

*Step 7: odd dimension.* The map $z \mapsto az$ shows that $cz^2$ and $ca^2z^2$ are isometric. For even $q$ each element is a square, and there is one class. Let $q$ be odd. A change of the basis multiplies the determinant of the matrix $(B(v_i, v_j))$ by a nonzero square. For $Q_c$ this determinant is $(-1)^m2c$. So $Q_c \cong Q_d$ only if $c/d$ is a square. Finally, $aQ_c = \sum (ax_i)y_i + acz^2$ is isometric to $Q_{ac}$.
:::

The two types appear in each even dimension. To find the type of a given form, we need not split it. The determinant is enough for odd $q$. For even $q$ there is the invariant of Arf [@arf1941].

::: proposition prop:liet-type (Recognizing the type) {lean="none: not in Mathlib"}
Let $V$ be a space of dimension $2m$ over $\mathbb{F}_q$ with a nondegenerate quadratic form.

1. Let $q$ be odd, and let $\Delta$ be the determinant of the matrix $(B(v_i, v_j))$ in some basis. The type is $+$ if and only if $(-1)^m\Delta$ is a square.
2. If $V$ is the orthogonal sum of two spaces of even dimension, then its type is the product of their types. In particular $N(z) + N(w)$ has type $+$.
3. Let $q$ be even, let $e_1, f_1, \dots, e_m, f_m$ be a basis with $B(e_i, f_i) = 1$ and $B = 0$ for all other pairs, and let $D = \{t^2 + t : t \in \mathbb{F}_q\}$. The type is $+$ if and only if $\sum_i Q(e_i)Q(f_i) \in D$.
:::

::: proof
For 1, a hyperbolic pair has the matrix $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ with determinant $-1$. So for type $+$ we get $(-1)^m\Delta = 1$ times a square. An anisotropic plane has a form $x^2 + sxy + ty^2$ as in Step 3, with the determinant $4t - s^2$. For type $-$ we get $(-1)^m\Delta = s^2 - 4t$ times a square. This is the discriminant of a polynomial without a root in $\mathbb{F}_q$, so it is not a square.

For 2, we show that the sum of two planes with the form $N$ has type $+$. Choose $c \in \mathbb{F}_{q^2}$ with $N(c) = -1$. The subspace $\{(cw, w) : w \in \mathbb{F}_{q^2}\}$ has dimension 2 over $\mathbb{F}_q$, and it is totally isotropic since $N(cw) + N(w) = 0$. So the Witt index is 2. Now split both spaces as in Step 2 of the last proof. If both have type $-$, the two anisotropic planes together have type $+$. The other cases are clear.

For 3, the plane $\langle e_i, f_i \rangle$ has the form $ax^2 + xy + by^2$ with $a = Q(e_i)$ and $b = Q(f_i)$. It has type $+$ if and only if there is a zero other than $(0, 0)$. If $a = 0$, then $(1, 0)$ is a zero, and $ab = 0 \in D$. If $a \ne 0$, then a zero has $y \ne 0$, and we may take $y = 1$. Multiply $ax^2 + x + b = 0$ by $a$ and put $t = ax$. The equation becomes $t^2 + t = ab$. So the type is $+$ if and only if $ab \in D$. The map $t \mapsto t^2 + t$ is additive with the kernel $\{0, 1\}$, so $D$ is a subgroup of index 2 of $\mathbb{F}_q$. By part 2 the type of $V$ is $-$ if and only if $Q(e_i)Q(f_i) \notin D$ for an odd number of $i$. This means that the sum is not in $D$.
:::

For $q = 2$ we have $D = \{0\}$, and there is a rule without a basis. By @eq:liet-zeros the form has $2^{2m-1} \pm 2^{m-1}$ zeros among $2^{2m}$ vectors. So the type is $+$ if $Q$ takes the value 0 more often than 1, and $-$ otherwise.

## Hermitian forms

::: theorem thm:liet-hermitian (Hermitian forms over a finite field) {lean="none: not in Mathlib"}
Let $V$ be a space of dimension $n$ over $\mathbb{F}_{q^2}$ with a nondegenerate Hermitian form $B$.

1. There is an orthonormal basis, that is, a basis $u_1, \dots, u_n$ with $B(u_i, u_j) = 0$ for $i \ne j$ and $B(u_i, u_i) = 1$. So two such spaces of the same dimension are isometric.
2. $V$ is the orthogonal sum of $\lfloor n/2 \rfloor$ planes with hyperbolic pairs and, for odd $n$, a line $\langle u \rangle$ with $B(u, u) = 1$. The Witt index is $\lfloor n/2 \rfloor$.
:::

::: proof
For 1, we first find $v$ with $B(v, v) \ne 0$. Suppose that $B(v, v) = 0$ for all $v$. Then $0 = B(v + w, v + w) = B(v, w) + \overline{B(v, w)}$ for all $v, w$. Choose $v, w$ with $B(v, w) \ne 0$ and replace $w$ by its multiples. Then $B(v, w)$ takes all values in $\mathbb{F}_{q^2}$, but by the proof of @lem:liet-hyperbolic $a + \bar a$ is not always 0. This is a contradiction. The number $B(v, v)$ lies in $\mathbb{F}_q^\times$. As the norm is onto, there is an $a$ with $a\bar a = B(v, v)^{-1}$, and $u_1 = av$ has $B(u_1, u_1) = 1$. Now $V = \langle u_1 \rangle \oplus \{u_1\}^\perp$, since $w - B(u_1, w)u_1 \in \{u_1\}^\perp$ for each $w$. The form on $\{u_1\}^\perp$ is nondegenerate, and we go on by induction.

For 2, let $n \ge 2$, and choose $c$ with $c\bar c = -1$. Then $B(u_1 + cu_2, u_1 + cu_2) = 1 + \bar cc = 0$. So $V$ has an isotropic vector, and by @lem:liet-hyperbolic a hyperbolic pair splits off. We continue until the dimension is 0 or 1. The index is at most $n/2$ by the same lemma.
:::

So Hermitian forms are the simplest of all: there is one for each dimension. Two facts about the pair $\mathbb{F}_q \subset \mathbb{F}_{q^2}$ did the work, and we use them again. The map $a \mapsto a + \bar a$ takes each value in $\mathbb{F}_q$ exactly $q$ times. The map $a \mapsto a\bar a$ takes each value in $\mathbb{F}_q^\times$ exactly $q + 1$ times.

::: check chk:liet-forms
1. Which type has the form $x^2 + y^2$ over $\mathbb{F}_5$, and over $\mathbb{F}_7$?
2. How many zeros has $x_1y_1 + x_2^2 + x_2y_2 + y_2^2$ on $\mathbb{F}_2^4$? Which Witt index does this form have?
3. The form $x_1^2 + x_2^2 + x_3^2 + x_4^2$ over $\mathbb{F}_3$ is a sum of two anisotropic planes. Which type has it?
:::
