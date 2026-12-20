---
title: Maps between tori
---

We call a map $f : \mathbb{C}/\Lambda \to \mathbb{C}/\Lambda'$ *holomorphic* if it is induced by an entire function $F$, that is, $f(z + \Lambda) = F(z) + \Lambda'$ for all $z$. Local holomorphic maps lift to such an $F$, but we take this as the definition.

::: theorem thm:ctor-maps (Maps of tori)
Let $f : \mathbb{C}/\Lambda \to \mathbb{C}/\Lambda'$ be holomorphic with $f(0) = 0$. Then there is a unique $\alpha \in \mathbb{C}$ with $\alpha\Lambda \subseteq \Lambda'$ and $f(z) = \alpha z$ modulo $\Lambda'$. Conversely, each such $\alpha$ gives a holomorphic map. If $\alpha \neq 0$, then $f$ is an onto homomorphism, and its kernel $\alpha^{-1}\Lambda'/\Lambda$ has order $[\Lambda' : \alpha\Lambda]$.
:::

::: proof
Let $F$ induce $f$. For $\omega \in \Lambda$ the function $z \mapsto F(z + \omega) - F(z)$ is continuous with values in the discrete set $\Lambda'$, so it is constant. Hence $F'(z + \omega) = F'(z)$. So $F'$ is elliptic for $\Lambda$ without poles, and it is constant by @thm:ell-liouville-constant. Thus $F(z) = \alpha z + \beta$, and $f(0) = 0$ gives $\beta \in \Lambda'$. Then $\alpha\omega = F(\omega) - F(0) \in \Lambda'$ for each $\omega \in \Lambda$. If $\alpha$ and $\alpha'$ give the same $f$, then $(\alpha - \alpha')z \in \Lambda'$ for all $z$, so $\alpha = \alpha'$. The converse is clear.

If $\alpha \neq 0$, then $f$ is additive and onto, with kernel $\alpha^{-1}\Lambda'/\Lambda$. Multiplication by $\alpha$ maps the kernel onto $\Lambda'/\alpha\Lambda$, which is finite since $\alpha\Lambda$ has rank 2 inside $\Lambda'$.
:::

Comparing areas of fundamental parallelograms, $[\Lambda' : \alpha\Lambda] = |\alpha|^2 A(\Lambda)/A(\Lambda')$, where $A(\Lambda)$ is the area of a fundamental parallelogram of $\Lambda$. Through $\Phi$ each $f$ becomes a map $E_\Lambda \to E_{\Lambda'}$ with $O \mapsto O$. Such a map is given by rational functions, and Chapter 9 calls these maps isogenies [@silverman2009, Theorem VI.4.1]. We do not prove that part. When $\alpha\Lambda = \Lambda'$ the map is an isomorphism, and we are back at @prop:ctor-homothetic-iso.

## Multiplication by n

For $\alpha = n$ the theorem gives $[n]$, with kernel $E[n]$ of order $n^2$, as in @thm:ctor-torsion.

::: proposition prop:ctor-multiplication-n (Multiplication by n)
For $n \geq 1$ there is a rational function $R_n$ of degree $n^2$ with $\wp(nz) = R_n(\wp(z))$. For a short Weierstrass equation $y^2 = x^3 + ax + b$, in the lattice form $X = x$, it is $R_n = \phi_n/\psi_n^2$.
:::

::: proof
The function $\wp(nz)$ is elliptic for $\Lambda$ and even. By @thm:ell-rational-in-wp it is $R_1(\wp) + \wp'R_2(\wp)$, and averaging over $z$ and $-z$ removes the odd part, so $\wp(nz) = R_n(\wp(z))$. Write $R_n = A/B$ in lowest terms with degrees $a$ and $b$. For each $c$ the function $\wp - c$ has two zeros, counted with multiplicity. So $R_n(\wp)$ has $2b$ poles at the zeros of $B(\wp)$, and a pole of order $2(a - b)$ at $0$ when $a > b$. In all it has $2\max(a, b)$ poles. On the other side $\wp(nz)$ has a double pole at each of the $n^2$ points of $\tfrac1n\Lambda/\Lambda$. Hence $\max(a, b) = n^2$. For the short form, part 3 of @prop:tors-division-recursion gives $x(nP) = \phi_n/\psi_n^2$ on the dense set of $P$ with $P, nP \neq O$, so the two rational functions agree. Chapter 3 proves that part for $n = 2$ and cites it in general.
:::

## Extra maps

Suppose $\alpha \notin \mathbb{Z}$ has $\alpha\Lambda \subseteq \Lambda$. Scaling does not change the set of such $\alpha$, so let $\Lambda = \mathbb{Z} + \mathbb{Z}\tau$. Write $\alpha = a + b\tau$ and $\alpha\tau = c + d\tau$ with integers $a, b, c, d$. Then
$$ \alpha\begin{pmatrix}1\\ \tau\end{pmatrix} = \begin{pmatrix}a & b\\ c & d\end{pmatrix}\begin{pmatrix}1\\ \tau\end{pmatrix} , $$
so $\alpha$ is an eigenvalue of an integer matrix and a root of $T^2 - (a + d)T + (ad - bc)$. Since $\alpha \notin \mathbb{Z}$ we have $b \neq 0$, so $\tau = (\alpha - a)/b$, and $\alpha \notin \mathbb{R}$ because $\tau \notin \mathbb{R}$. So $\alpha$ is an imaginary quadratic integer, and $\tau$ lies in $\mathbb{Q}(\alpha)$. For most lattices, then, the integers are the only such $\alpha$.

Two lattices have such extra maps.

1. The square lattice $\Lambda = \varpi(\mathbb{Z} + \mathbb{Z}i)$ of $y^2 = x^3 - x$ has $i\Lambda = \Lambda$. By @eq:ell-scaling, $\wp(iz) = -\wp(z)$ and $\wp'(iz) = i\wp'(z)$. With $X = x$ and $Y = 2y$ this is the automorphism $(x, y) \mapsto (-x, iy)$ of the curve.
2. The hexagonal lattice $\mathbb{Z} + \mathbb{Z}\rho$, with $\rho = e^{2\pi i/3}$, has $\rho\Lambda = \Lambda$. Its curve has $g_2 = 0$, so it is some $y^2 = x^3 + b$, and $\wp(\rho z) = \rho\wp(z)$, $\wp'(\rho z) = \wp'(z)$ give $(x, y) \mapsto (\rho x, y)$.

The maps need not be isomorphisms. On the square lattice, $\alpha = 1 + i$ has kernel $(1 + i)^{-1}\Lambda/\Lambda$ of order $|1 + i|^2 = 2$. Its nonzero element is $\varpi(1 + i)/2$, so the kernel is $\{O, (0, 0)\}$. Between two lattices, $\alpha = 1$ maps $\mathbb{C}/\Lambda$ onto $\mathbb{C}/u\Lambda$ with $u = (1 + i)/2$ of @fig:ctor-homothety, since $\Lambda = (1 - i)u\Lambda \subseteq u\Lambda$. This is a map of degree 2 from $y^2 = x^3 - x$ onto $y^2 = x^3 + 4x$, with kernel $\{O, (0, 0)\}$ again. Curves whose lattice has extra maps have complex multiplication, the subject of Chapter 10.

::: check chk:ctor-maps
1. Which $\alpha$ give holomorphic maps $\mathbb{C}/\Lambda \to \mathbb{C}/\Lambda$ that are isomorphisms, for $\Lambda = \mathbb{Z} + \mathbb{Z}i$?
2. What is the degree of $R_2$, and what is $R_2$ for $y^2 = x^3 + ax + b$?
3. For which $\alpha$ is $\alpha\Lambda \subseteq \Lambda$ when $\Lambda = \mathbb{Z} + \mathbb{Z}\sqrt2\,i$?
:::
