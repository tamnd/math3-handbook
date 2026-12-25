---
title: Baer's criterion
---

## Extending from ideals

Is the ring $\mathbb{Z}/4$ an injective module over itself? The definition asks about every injective map $A \to B$, and we cannot check them all. Baer showed that it is enough to take $B = R$ and $A$ an ideal. The ideals of $\mathbb{Z}/4$ are $0$, $(2) = \{0, 2\}$ and $\mathbb{Z}/4$. A linear map $f: (2) \to \mathbb{Z}/4$ is fixed by $y = f(2)$, and $2y = f(4) = f(0) = 0$, so $y = 0$ or $y = 2$. If $y = 0$, then $f$ is the restriction of $0$. If $y = 2$, then $f$ is the restriction of the identity. So each map from an ideal extends to $\mathbb{Z}/4$, and the theorem below shows that $\mathbb{Z}/4$ is injective.

The $\mathbb{Z}/4$-module $\mathbb{Z}/2$ fails the test. The map $f: (2) \to \mathbb{Z}/2$ with $f(2) = 1$ is linear, since $r \cdot 2 = 0$ in $\mathbb{Z}/4$ only for even $r$. An extension $g$ would have $g(2) = 2g(1) = 0 \neq 1$.

::: theorem thm:injf-baer (Baer's criterion)
Let $R$ be a ring and $E$ a left $R$-module. Then $E$ is injective exactly when, for each left ideal $I$ of $R$, each $R$-linear map $f: I \to E$ extends to an $R$-linear map $R \to E$. Equivalently, for each such $f$ there is $e \in E$ with $f(a) = ae$ for all $a \in I$.
:::

::: lean thm:injf-baer
:::

The two forms of the condition agree, since an $R$-linear map $g: R \to E$ is $r \mapsto r\,g(1)$. So $g$ extends $f$ exactly when $e = g(1)$ has $f(a) = ae$ on $I$.

::: proof
The condition is the case $A = I$, $B = R$ of the definition, so each injective module satisfies it. Conversely, assume the condition. Let $i: A \to B$ be injective and $f: A \to E$. We replace $A$ by $i(A)$, so that $A \subseteq B$ and $i$ is the inclusion.

A partial extension is a pair $(C, h)$ of a submodule $C$ with $A \subseteq C \subseteq B$ and a linear map $h: C \to E$ that agrees with $f$ on $A$. Put $(C, h) \leq (C', h')$ when $C \subseteq C'$ and $h'$ agrees with $h$ on $C$. The pair $(A, f)$ is a partial extension. Let $(C_k, h_k)$ be a chain of partial extensions. The union $C$ of the $C_k$ is a submodule, since any two elements of $C$ lie in one $C_k$. Put $h(c) = h_k(c)$ for $c \in C_k$. This does not depend on $k$, since the $h_k$ agree where they overlap. So $(C, h)$ is an upper bound of the chain. By Zorn's lemma (@thm:fld-zorn) there is a maximal partial extension $(C, h)$.

Suppose that $C \neq B$, and choose $b \in B$ with $b \notin C$. The set $I = \{r \in R : rb \in C\}$ is a left ideal, and $\varphi(r) = h(rb)$ is a linear map $I \to E$. By the condition there is $e \in E$ with $h(rb) = re$ for all $r \in I$. Let $C' = C + Rb$ and $h'(c + rb) = h(c) + re$. This is well defined: if $c + rb = c' + r'b$, then $(r - r')b = c' - c \in C$, so $r - r' \in I$ and $h(c') - h(c) = h((r - r')b) = (r - r')e$. The map $h'$ is linear and agrees with $h$ on $C$, so $(C', h')$ is a partial extension larger than $(C, h)$. This is not possible, so $C = B$, and $g = h$ extends $f$.
:::

@fig:injf-zorn shows the proof. Zorn's lemma gives no method to find $g$. For a finitely generated $B$, the step from $C$ to $C + Rb$ applied once for each generator gives $g$ in finitely many steps.

::: figure fig:injf-zorn {fig=a6-injf-zorn width=0.9}
The proof of Baer's criterion. The partial extensions $(C, h)$ of $f: A \to E$ grow inside $B$, and the union of a chain of them is a partial extension. At a maximal $(C, h)$, an element $b \notin C$ gives the ideal $I = \{r : rb \in C\}$. An element $e$ with $h(rb) = re$ on $I$ extends $h$ to $C + Rb$ by $h(c + rb) = h(c) + re$.
:::

## Divisible modules

Over $\mathbb{Z}$, Baer's condition is easy to read. A nonzero ideal is $n\mathbb{Z}$ with $n \geq 1$, and a map $f: n\mathbb{Z} \to E$ is fixed by $d = f(n)$, which can be any element of $E$. It extends when some $e$ has $ne = d$. So $E$ is injective when each element of $E$ can be divided by each $n \geq 1$.

::: definition def:injf-divisible (Divisible module)
Let $R$ be an integral domain. An $R$-module $D$ is a **divisible module** if for each $d \in D$ and each nonzero $r \in R$ there is $x \in D$ with $rx = d$, that is, if $rD = D$ for each $r \neq 0$. A divisible $\mathbb{Z}$-module is a divisible group.
:::

::: lean def:injf-divisible
:::

::: theorem thm:injf-pid-divisible (Injective means divisible)
Let $R$ be an integral domain and $E$ an $R$-module.

1. If $E$ is injective, then $E$ is divisible.
2. If $R$ is a principal ideal domain and $E$ is divisible, then $E$ is injective.
:::

::: proof
1. Let $d \in E$ and $r \neq 0$. Since $R$ is a domain, $sr = 0$ only for $s = 0$, so $f: Rr \to E$, $f(sr) = sd$, is a well defined linear map. By @thm:injf-baer there is $e$ with $f(a) = ae$ on $Rr$. At $a = r$ this gives $re = d$.

2. Let $I$ be an ideal and $f: I \to E$ linear. Then $I = (a)$ for some $a$. If $a = 0$, the map $0$ extends $f$. If $a \neq 0$, choose $e$ with $ae = f(a)$. Then $f(sa) = s f(a) = (sa)e$ for each $sa \in I$. By @thm:injf-baer, $E$ is injective.
:::

::: lean thm:injf-pid-divisible
:::

::: example ex:injf-divisible-groups (Divisible groups)
1. $\mathbb{Q}$ is divisible, since $d = n(d/n)$. So are $\mathbb{R}$, $\mathbb{C}$ and each vector space over $\mathbb{Q}$.
2. $\mathbb{Q}/\mathbb{Z}$ is divisible: $a/b + \mathbb{Z} = n\bigl(a/(bn) + \mathbb{Z}\bigr)$. So $\mathbb{Q}$ and $\mathbb{Q}/\mathbb{Z}$ are injective $\mathbb{Z}$-modules.
3. $\mathbb{Z}$ is not divisible, since $1 \notin 2\mathbb{Z}$. A finite group $A \neq 0$ is not divisible, since multiplication by $\lvert A \rvert$ is $0$ on $A$.
4. For a field $k$, the field $k(x)$ of rational functions is a divisible $k[x]$-module, and so it is injective.
:::

Part 2 of the theorem needs more than a domain. Over $k[x, y]$, for instance, there are divisible modules that are not injective [@lam1999, Section 3].

::: check chk:injf-baer
1. Use @thm:injf-baer to show that $\mathbb{Z}/9$ is an injective $\mathbb{Z}/9$-module.
2. Which of $\mathbb{Z} \oplus \mathbb{Q}$, $\mathbb{Q}/\mathbb{Z} \oplus \mathbb{Q}$ and $\mathbb{Z}[1/2]$ are injective $\mathbb{Z}$-modules?
3. Find $n \geq 1$ and $d \in \mathbb{Z}/6$ such that $nx = d$ has no solution in $\mathbb{Z}/6$.
:::
