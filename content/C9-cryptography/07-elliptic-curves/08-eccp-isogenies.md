---
title: Isogenies
---

Every scheme of this chapter so far rests on a discrete logarithm on a curve. A quantum computer of large size would end that. Schemes that rest on this problem are known to be insecure against quantum computers, because of Shor's algorithm [@nistir8545, Section 3.4]. @thm:dlgc-shor states its form modulo a prime. Curves give a second kind of problem, which does not ask for a logarithm. Given two curves, find an isogeny between them. This section treats the graph in which that problem lives, a hash function built on it, and what happened to the schemes that used it.

## The graph of supersingular curves

Let $p > 3$ be a prime with $p \equiv 3 \pmod 4$, and let $E_0$ be $y^2 = x^3 - x$. By @prop:ecff-x3-minus-x, $\#E_0(\mathbb{F}_p) = p + 1$, so its trace is 0, $E_0$ is supersingular (@def:ecff-supersingular), and the roots of $T^2 + p$ are $\pm i\sqrt{p}$. By @thm:ecff-extension-count, $\#E_0(\mathbb{F}_{p^2}) = p^2 + 1 + 2p = (p + 1)^2$, and the trace over $\mathbb{F}_{p^2}$ is $-2p$.

Let $E$ be a curve over $\mathbb{F}_{p^2}$ that is joined to $E_0$ by a chain of isogenies over $\mathbb{F}_{p^2}$. Then $E$ has all its points of order 2 over $\mathbb{F}_{p^2}$. Indeed, $\#E(\mathbb{F}_{p^2}) = (p + 1)^2$ by @exr:isog-isogenous-count, so $E$ also has trace $a = -2p$ over $q = p^2$. For the Frobenius endomorphism $\varphi$ of $E$ over $\mathbb{F}_{p^2}$, @lem:ecff-char-poly gives $\deg(p + \varphi) = p^2 + ap + q = 0$, so $\varphi = [-p]$. By @prop:ecff-frobenius-hom (c), $E(\mathbb{F}_{p^2})$ is the kernel of $\varphi - 1 = [-(p + 1)]$, which is $E[p + 1]$, and it contains $E[2]$ since $p + 1$ is even.

So every such curve $y^2 = x^3 + ax + b$ has three points $(x_0, 0)$ of order 2 over $\mathbb{F}_{p^2}$. For the kernel $\{O, (x_0, 0)\}$, @thm:isog-velu has one point of order 2, with $v = f'(x_0) = 3x_0^2 + a$, $u = 4f(x_0) = 0$ and $w = x_0v$. The image curve and the map are
$$ E' : \ y^2 = x^3 + (a - 5v)x + (b - 7x_0v) , \qquad X = x + \frac{v}{x - x_0} . $$ {#eq:eccp-two-isogeny}
The dual isogeny $\hat{\phi}$ goes back from $E'$ to $E$. Its kernel is $\phi(E[2])$: this set lies in $\ker \hat{\phi}$, since $\hat{\phi}\phi = [2]$, and it has $4/2 = 2$ elements, as many as $\ker \hat{\phi}$. So if $x_1$ is one of the other two roots, the point $(X(x_1), 0)$ spans the kernel of the step back. Division by $x - X(x_1)$ leaves a quadratic for the other two roots of $E'$.

The **supersingular isogeny graph** of degree 2 over $\mathbb{F}_{p^2}$ has a vertex for each supersingular $j$-invariant (@def:glaw-j-invariant). From the vertex of a curve $E$ it has one edge for each of the three subgroups of order 2 of $E$, to the $j$-invariant of the image curve. By @thm:glaw-j-classifies, a vertex stands for a curve up to isomorphism over $\overline{\mathbb{F}}_p$. All supersingular $j$-invariants lie in $\mathbb{F}_{p^2}$. There are $\lfloor p/12 \rfloor + 2$ of them for $p \equiv 11 \pmod{12}$ and $\lfloor p/12 \rfloor + 1$ for $p \equiv 7 \pmod{12}$. The graph is connected, and for isogenies of a prime degree $\ell \ne p$ it is $(\ell + 1)$-regular and has the Ramanujan property, so that random walks on it spread fast [@defeo2017, Theorem 47].

The program of this section searches the graph by breadth from $E_0$. For $p = 179$ it finds $16 = \lfloor 179/12 \rfloor + 2$ vertices (@fig:eccp-isogeny-graph), and for $p = 1019$ it finds $86 = \lfloor 1019/12 \rfloor + 2$, of which 26 lie in $\mathbb{F}_{1019}$. It also checks the count for six other primes. Since the search reaches all supersingular $j$-invariants, the graph is connected in each case. At $j = 0$ for $p = 179$, all three edges go to the same vertex 121, because the curve with $j = 0$ has extra automorphisms. So a walk that comes to 0 from 121 goes on to 121 again, although it does not take the step back on the curves.

::: figure fig:eccp-isogeny-graph {fig=c9-eccp-isogeny-graph width=0.95}
The supersingular isogeny graph of degree 2 over $\mathbb{F}_{179^2}$, with its 16 vertices, set in columns by their distance from $j(E_0) = 1728 = 117$. Each edge is drawn once. The walk in the accent colour is the hash of the bits 010010 by @alg:eccp-cgl, and it ends at 112. The bits 101101 give the same vertices.
:::

## The hash of Charles, Goren and Lauter

A walk that never takes the step back turns a string of bits into a vertex. Charles, Goren and Lauter proposed this hash function on the supersingular graph. At each step the current curve has three edges, one of them back, so one bit chooses between the other two. Any fixed rule for the choice will do [@defeo2017, Section 13]. The program orders $\mathbb{F}_{p^2}$ by the pair $(A, B)$ of $A + Bi$.

::: algorithm alg:eccp-cgl (The hash by a walk on the isogeny graph)
Input: bits $m_1, \dots, m_s$; the curve $E_0 : y^2 = x^3 - x$ over $\mathbb{F}_{p^2}$ with the roots $r_0 = 0$ and $r_1, r_2 = 1, -1$, in the order of the program.
1. $E \gets E_0$
2. for $k = 1, \dots, s$:
3. | $x_0 \gets r_{1 + m_k}$; $(E, X) \gets$ @eq:eccp-two-isogeny with the kernel $\{O, (x_0, 0)\}$, and $X$ at the next root of the old curve
4. | $r_0 \gets X$; $r_1, r_2 \gets$ the other roots of the new curve, in order
5. return $j(E)$
:::

At the start the step with kernel $\{O, (0, 0)\}$ plays the part of the step back. It is the endomorphism $1 + [i]$ of @thm:isog-endomorphism-classification, with $[i](x, y) = (-x, iy)$, and it leads back to $j = 1728$. The function `Step` holds steps 3 and 4.

```go file=examples/C9/curves/isogeny.go region=cgl
// IsoCurve is y^2 = x^3 + Ax + B over F_{p^2}, with the first coordinates
// R[0], R[1], R[2] of its three points of order 2. After a step, (R[0], 0)
// spans the kernel of the step back, and R[1] comes before R[2] in the
// order of less.
type IsoCurve struct {
    F    Field2
    A, B F2
    R    [3]F2
}

// less orders F_{p^2} by the pair (A, B).
func less(u, v F2) bool { return u.A < v.A || (u.A == v.A && u.B < v.B) }

// c is the integer n as an element of F_{p^2}.
func (E IsoCurve) c(n int64) F2 { return F2{A: Mod(n, E.F.P)} }

// J is the j-invariant 1728 * 4A^3 / (4A^3 + 27B^2).
func (E IsoCurve) J() F2 {
    F := E.F
    a3 := F.Mul(E.c(4), F.Mul(E.A, F.Mul(E.A, E.A)))
    d := F.Add(a3, F.Mul(E.c(27), F.Mul(E.B, E.B)))
    return F.Mul(F.Mul(E.c(1728), a3), F.Inv(d))
}

// Step is the 2-isogeny with kernel {O, (x0, 0)}, x0 = R[k], by the
// formulas of Velu: v = 3x0^2 + A, A' = A - 5v and B' = B - 7 x0 v. The
// point (R[i], 0) with i = k + 1 mod 3 goes to (X, 0), X = R[i] +
// v/(R[i] - x0), which spans the kernel of the dual isogeny. The other
// roots of x^3 + A'x + B' = (x - X)(x^2 + Xx + X^2 + A') are
// (-X + s)/2 and (-X - s)/2, with s^2 = -3X^2 - 4A'.
func (E IsoCurve) Step(k int) IsoCurve {
    F := E.F
    x0, ri := E.R[k], E.R[(k+1)%3]
    v := F.Add(F.Mul(E.c(3), F.Mul(x0, x0)), E.A)
    A := F.Sub(E.A, F.Mul(E.c(5), v))
    B := F.Sub(E.B, F.Mul(E.c(7), F.Mul(x0, v)))
    X := F.Add(ri, F.Mul(v, F.Inv(F.Sub(ri, x0))))
    s, ok := F.Sqrt(F.Neg(F.Add(F.Mul(E.c(3), F.Mul(X, X)), F.Mul(E.c(4), A))))
    if !ok {
        panic("the points of order 2 are not defined over F_{p^2}")
    }
    h := F.Inv(E.c(2))
    r1, r2 := F.Mul(F.Sub(s, X), h), F.Mul(F.Neg(F.Add(s, X)), h)
    if less(r2, r1) {
        r1, r2 = r2, r1
    }
    return IsoCurve{F: F, A: A, B: B, R: [3]F2{X, r1, r2}}
}

// Hash is the hash of Charles, Goren and Lauter on the bits m (each 0 or
// 1). For each bit b it takes the step with kernel (R[1 + b], 0), so it
// never takes the step back, and it returns the j-invariant at the end.
func (E IsoCurve) Hash(m []byte) F2 {
    for _, b := range m {
        E = E.Step(1 + int(b))
    }
    return E.J()
}
```

::: example ex:eccp-cgl (The hash over $\mathbb{F}_{1019^2}$)
For $p = 1019$ the start has $j(E_0) = 1728 \equiv 709$. The program gives $H(0) = H(1) = 138$, the value of $j = 287496 = 66^3$ modulo 1019, and $H(10110010) = 348 + 660i$. It also finds $H(011) = H(00110) = 731 + 514i$. Such collisions must exist here: the graph has 86 vertices, and there are 128 strings of 7 bits.
:::

The toy graph is far too small, but the collision is the object that the next proposition explains. With a prime of a few hundred bits the graph has as many vertices as a group of a curve in use.

::: proposition prop:eccp-cgl (Collisions give endomorphisms)
Let $E_0$ be a supersingular curve over $\mathbb{F}_{p^2}$, $p > 3$, with all its points of order 2 over $\mathbb{F}_{p^2}$, and let walks of 2-isogenies start at $E_0$ and never take the step back.

1. The composite $\phi : E_0 \to E$ of a walk of length $s$ has a cyclic kernel of order $2^s$. Two different strings of bits give two different kernels.
2. Let the strings $m$ and $m'$ give walks $\phi : E_0 \to E$ and $\psi : E_0 \to E'$ of lengths $s$ and $t$ with $j(E) = j(E')$. Then there is an isomorphism $\iota : E \to E'$, and $\alpha = \hat{\psi}\iota\phi$ is an endomorphism of $E_0$ of degree $2^{s + t}$.
3. If moreover $m \ne m'$, then $\alpha$ is not an integer $[m_0]$.
:::

::: proof
1. Write $\phi = \phi_s \cdots \phi_1$ and $\chi = \phi_{s - 1} \cdots \phi_1 : E_0 \to E_{s - 1}$. Each $\phi_k$ is onto with fibres that are cosets of $\ker \phi_k$ (@thm:isog-kernel-degree), so $\ker \phi = \chi^{-1}(\ker \phi_s)$ has $2^{s - 1} \cdot 2 = 2^s$ points by induction. For $s = 1$ the kernel has order 2, so it is cyclic. Let $s \ge 2$. By induction $\ker \chi$ is cyclic. A subgroup of $E_0[2^s] \cong (\mathbb{Z}/2^s)^2$ (@prop:isog-deg-n) is a product of at most two cyclic groups. If it is not cyclic, it contains the four points of $E_0[2]$. Suppose $\ker \phi \supseteq E_0[2]$. Since $\ker \chi$ is cyclic, it holds exactly one point of order 2, so there is $Q \in E_0[2]$ with $\chi(Q) \ne O$. Then $\chi(Q) = \phi_{s - 1}(Q')$ with $Q' = \phi_{s - 2} \cdots \phi_1(Q) \in E_{s - 2}[2]$, so $\chi(Q)$ lies in $\phi_{s - 1}(E_{s - 2}[2]) = \ker \hat{\phi}_{s - 1}$, as shown above @fig:eccp-isogeny-graph. Also $\phi_s(\chi(Q)) = \phi(Q) = O$. So the kernels of $\phi_s$ and $\hat{\phi}_{s - 1}$ are both the group $\{O, \chi(Q)\}$, and step $s$ goes back. This is excluded, so $\ker \phi$ is cyclic.

For the second claim, strings of different lengths give kernels of different orders. Let $m$ and $m'$ have the same length and first differ at bit $k$. Then the first $k - 1$ steps agree, and the composites of the first $k$ steps have kernels $C \ne C'$ of order $2^k$, since $C$ is the preimage of the kernel of step $k$. In a cyclic group there is only one subgroup of each order. So $C$ is the subgroup of order $2^k$ of $\ker \phi$ and $C'$ that of $\ker \psi$, and $\ker \phi \ne \ker \psi$.

2. The isomorphism $\iota$ exists by @thm:glaw-j-classifies. The degree is multiplicative (@lem:isog-field-degree), $\deg \iota = 1$ and $\deg \hat{\psi} = \deg \psi$ (@thm:isog-dual), so $\deg \alpha = 2^t \cdot 1 \cdot 2^s$.

3. Suppose $\alpha = [m_0]$. Then $m_0^2 = \deg \alpha = 2^{s + t}$ by @prop:isog-deg-n, so $s + t = 2h$ and $m_0 = \pm 2^h$. The kernel of $\alpha$ is $E_0[2^h] \cong (\mathbb{Z}/2^h)^2$, and it contains $\ker \phi$, which is cyclic of order $2^s$ by part 1. Every point of $E_0[2^h]$ has order at most $2^h$, so $s \le h$. By @thm:isog-dual, $\hat{\alpha} = \hat{\phi}\hat{\iota}\psi$ and $\hat{\alpha} = \widehat{[m_0]} = [m_0]$, where $\hat{\iota} = \iota^{-1}$ since $\hat{\iota}\iota = [1]$. The same argument gives $t \le h$, so $s = t = h$. Now $\hat{\psi}\psi = [2^h]$, and $\hat{\psi}$ is a homomorphism, so
$$ \hat{\psi}(\iota\phi \mp \psi) = [m_0] \mp [2^h] = 0 $$
for the sign with $m_0 = \pm 2^h$. If $\iota\phi \mp \psi$ were not 0, its composite with $\hat{\psi}$ would have degree $2^h \deg(\iota\phi \mp \psi) > 0$. Hence $\iota\phi = \pm\psi$, and $\ker \phi = \ker \psi$. By part 1, $m = m'$.
:::

So a collision of the hash gives an endomorphism of $E_0$ that is not an integer. In the language of @thm:isog-endomorphism-classification, the hash is collision resistant if it is hard to find such endomorphisms of $E_0$. Conversely, finding collisions is equivalent to computing an endomorphism of the start curve that is not an integer [@defeo2017, Section 13]. For our start this is easy. The automorphism $[i]$ of $E_0$ maps $(1, 0)$ to $(-1, 0)$ and maps the walk of a string $0w$ to a walk that starts with the bit 1 and never goes back. So $H(0w) = H(1w')$ for a string $w'$ as long as $w$. The program checks this for all $w$ of at most 12 bits, and for 7983 of these 8191 strings, $w'$ is the complement of $w$ (@exr:eccp-cgl-mirror). In @fig:eccp-isogeny-graph the strings 010010 and 101101 show it.

So the start curve must be one whose endomorphism ring nobody knows, and the claim that such endomorphisms are hard to find is an assumption. During the second round of the process of NIST for additional signatures, no attack in polynomial time on such assumptions was reported, classical or quantum [@nistir8610, Section 3.3]. De Feo reports weaknesses of the hash that could lead to back doors in chosen parameters [@defeo2017, Section 13].

## The exchange SIDH and the attack of 2022

The exchange SIDH of Jao and De Feo lets two parties walk in two graphs on the same vertices [@defeo2017, Section 14]. Take small primes $\ell_A \ne \ell_B$ and a prime $p = \ell_A^{e_A}\ell_B^{e_B}f \mp 1$ with a small cofactor $f$. Take a supersingular curve $E$ over $\mathbb{F}_{p^2}$ with $(p \pm 1)^2$ points, a basis $P_A, Q_A$ of $E[\ell_A^{e_A}]$ and a basis $P_B, Q_B$ of $E[\ell_B^{e_B}]$. Party $A$ picks a secret point $R_A = m_AP_A + n_AQ_A$ of order $\ell_A^{e_A}$ and computes the isogeny $\alpha : E \to E_A = E/\langle R_A \rangle$. It publishes $E_A$ together with $\alpha(P_B)$ and $\alpha(Q_B)$. Party $B$ does the same with $R_B$, $\beta : E \to E_B$, $\beta(P_A)$ and $\beta(Q_A)$. Then $A$ computes $E_B/\langle m_A\beta(P_A) + n_A\beta(Q_A) \rangle$, and $B$ computes the curve with its own secret on $E_A$.

Both get the same $j$-invariant. Since $\beta$ is a homomorphism, $m_A\beta(P_A) + n_A\beta(Q_A) = \beta(R_A)$. The composite $E \to E_B \to E_B/\langle \beta(R_A) \rangle$ has the kernel $\beta^{-1}\langle \beta(R_A) \rangle = \langle R_A \rangle + \langle R_B \rangle$. The same holds on the side of $A$. Two separable isogenies with the same kernel differ by an isomorphism of their images, by @lem:isog-factor in both directions, so @thm:glaw-j-classifies gives one $j$-invariant.

The extra points $\alpha(P_B)$ and $\alpha(Q_B)$ make the exchange work, and they also gave it away. They fix $\alpha$ on the whole group $E[\ell_B^{e_B}]$, whose order is prime to $\deg \alpha$, and @exr:eccp-sidh-torsion shows what this tells an observer. In 2022 Castryck and Decru showed that the secret isogeny can be recovered efficiently from the public data [@castryckdecru2023], and the attacks rest on these images of torsion points [@nistir8545, Section 3.4]. The scheme SIKE, built on SIDH, was in the fourth round of the process of NIST, and its submitters acknowledged its insecurity [@nistir8545, Section 1]. NIST eliminated it [@nistir8545, Section 3.4]. Other schemes on isogenies do not use these extra points [@nistir8545, Section 3.4]. The hash of @prop:eccp-cgl is one of them, since it publishes only curves.

## CSIDH and SQIsign

Two schemes publish no images of torsion points. In the exchange CSIDH the curves are supersingular over a large prime field $\mathbb{F}_p$, and a commutative group acts on them. Thus two parties can combine their secrets in either order, as in the exchange of Diffie and Hellman [@castryck2018]. The group is a class group of an order in an imaginary quadratic field, as in @def:cmul-class-number. It acts freely and transitively on the supersingular curves over $\mathbb{F}_p$ whose ring of endomorphisms defined over $\mathbb{F}_p$ is that order [@castryck2018, Section 3]. The older exchange of Couveignes and of Rostovtsev and Stolbunov uses ordinary curves with the same structure [@defeo2017, Theorem 53]. For it, Childs, Jao and Soukharev adapted quantum algorithms of Kuperberg and Regev that find the secret in subexponential time [@defeo2017, Section 14.1]. CSIDH has the same commutative structure, and its authors give its level of security, public keys of 64 bytes at the level of AES-128, as a conjecture [@castryck2018].

The signature scheme SQIsign rests on the presumed hardness of finding isogenies between supersingular curves and of computing their rings of endomorphisms. It turns an identification protocol into signatures by the transform of Fiat and Shamir. Of the candidates of its round, it has the smallest sum of the sizes of key and signature [@nistir8610, Section 3.3]. It avoids the torsion points that the attacks on SIKE used. In May 2026 NIST chose it as one of nine candidates for the third round of its process for additional signatures [@nistir8610]. The schemes that NIST has made standards are the subject of Chapter 11, The post-quantum standards.

## What stays open

Three questions remain open as of 2026. Is it hard to find an isogeny between two given supersingular curves, and to compute the ring of endomorphisms of one curve? Is a commutative action such as that of CSIDH strong enough at the sizes that are used? Can the signing of SQIsign, which is mathematically complex, be made fully constant time [@nistir8610, Section 3.3]? The attack of 2022 is a reminder, as the invalid curves of @sec:eccp-opening were. A hard problem is not enough; the published data must not give a shorter way to the answer.

::: check chk:eccp-isogenies
1. Apply @eq:eccp-two-isogeny to $E_0 : y^2 = x^3 - x$ with $x_0 = 1$. Which curve do you get, and what is its $j$-invariant?
2. Why does a step of @alg:eccp-cgl have two choices and not three, and which point of the new curve spans the kernel of the step back?
3. In part 3 of @prop:eccp-cgl, which fact excludes a collision of two walks of lengths 3 and 4 with $\alpha$ an integer, before the main argument starts?
:::
