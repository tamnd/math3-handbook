---
title: Security under chosen ciphertexts without random oracles
---

ElGamal encryption is malleable, so it fails under chosen ciphertexts, as @sec:dlgc-elgamal shows. Hashed ElGamal with a random oracle is a step towards a repair, but a proof with a random oracle says nothing about a real hash function. In 1998 Cramer and Shoup gave the first practical scheme that is secure under chosen ciphertexts with only the decisional assumption and a collision-resistant hash [@cramershoup1998]. It is called the **Cramer-Shoup cryptosystem**. This section proves the security of a light form of their scheme against decryption queries before the challenge, and states the result for the full scheme.

## A proof that only the key owner can check

The trouble with ElGamal is that anyone can make a valid ciphertext from an old one without knowing what is inside. The idea of Cramer and Shoup is to add to each ciphertext a proof that the sender made it in the honest way. The honest sender uses two generators $g_1, g_2$ and sends $u_1 = g_1^r$ and $u_2 = g_2^r$ with the same exponent $r$. The receiver can check this with a secret that the sender does not know. She keeps exponents $x_1, x_2$ and publishes $c = g_1^{x_1} g_2^{x_2}$. The sender attaches $v = c^r$, and the receiver tests whether $v = u_1^{x_1} u_2^{x_2}$. For an honest pair the test passes, since $u_1^{x_1} u_2^{x_2} = (g_1^{x_1} g_2^{x_2})^r = c^r$.

Only the key owner can run this test, and the proof below shows that a dishonest pair, with two different exponents, passes it only with probability $1/q$. So an adversary who asks for decryptions learns nothing from the answers that it could not compute itself. The same two-generator trick hides the message: the mask $u_1^{z_1} u_2^{z_2}$ is a known function of $r$ for an honest pair, but it is uniform for a dishonest pair.

## The light scheme

::: definition def:dlgc-cramer-shoup (The light scheme of Cramer and Shoup)
Let $\mathrm{Gen}_{\mathbb{G}}$ be a group generator. The light scheme of Cramer and Shoup is the following scheme.

- $\mathrm{Gen}(1^\lambda)$ runs $\mathrm{Gen}_{\mathbb{G}}(1^\lambda)$ to get $(\mathbb{G}, q, g)$, sets $g_1 = g$, draws $g_2 \leftarrow \mathbb{G}$ and $x_1, x_2, z_1, z_2 \leftarrow \mathbb{Z}/q\mathbb{Z}$, and computes $c = g_1^{x_1} g_2^{x_2}$ and $h = g_1^{z_1} g_2^{z_2}$. The public key is $pk = (\mathbb{G}, q, g_1, g_2, c, h)$, and $sk = (x_1, x_2, z_1, z_2)$. The messages are the elements of $\mathbb{G}$.
- $\mathrm{Enc}(pk, m)$ draws $r \leftarrow \mathbb{Z}/q\mathbb{Z}$ and returns $(u_1, u_2, e, v) = (g_1^r, g_2^r, h^r m, c^r)$.
- $\mathrm{Dec}(sk, (u_1, u_2, e, v))$ returns $\bot$ if one of the four parts is not in $\mathbb{G}$, or if $v \ne u_1^{x_1} u_2^{x_2}$. Otherwise it returns $e (u_1^{z_1} u_2^{z_2})^{-1}$.
:::

The scheme is correct. For an honest ciphertext the test passes, as shown above, and $u_1^{z_1} u_2^{z_2} = (g_1^{z_1} g_2^{z_2})^r = h^r$, so the result is $m$. If $z_2 = 0$, the parts $(u_1, e)$ form an ElGamal ciphertext under the key $h = g_1^{z_1}$. A ciphertext has four elements, and encryption costs four powers.

::: algorithm alg:dlgc-cramer-shoup (The light scheme of Cramer and Shoup)
1. key generation: $(\mathbb{G}, q, g) \leftarrow \mathrm{Gen}_{\mathbb{G}}(1^\lambda)$; $g_1 := g$; $g_2 \leftarrow \mathbb{G}$; $x_1, x_2, z_1, z_2 \leftarrow \mathbb{Z}/q\mathbb{Z}$
2. $\quad$ publish $c := g_1^{x_1} g_2^{x_2}$ and $h := g_1^{z_1} g_2^{z_2}$; keep $(x_1, x_2, z_1, z_2)$
3. encryption of $m \in \mathbb{G}$: $r \leftarrow \mathbb{Z}/q\mathbb{Z}$; return $(g_1^r, g_2^r, h^r m, c^r)$
4. decryption of $(u_1, u_2, e, v)$: if a part is not in $\mathbb{G}$, return $\bot$
5. $\quad$ if $v \ne u_1^{x_1} u_2^{x_2}$, return $\bot$
6. $\quad$ return $e \, (u_1^{z_1} u_2^{z_2})^{-1}$
:::

The program has the light scheme and the full scheme of @prop:dlgc-cramer-shoup-full below. The flag `full` chooses between them.

```go file=examples/C9/dlog/dlog.go region=cramer-shoup
// CSPublic is a public key of Cramer and Shoup. D and S are used only by the
// full scheme: S is the public key of the hash.
type CSPublic struct {
    G1, G2, C, D, H *big.Int
    S               []byte
}

// CSSecret is the matching secret key.
type CSSecret struct {
    X1, X2, Y1, Y2, Z1, Z2 *big.Int
}

// CSCiphertext is (u1, u2, e, v).
type CSCiphertext struct {
    U1, U2, E, V *big.Int
}

// CSKey makes the public key from the secret exponents: c = g1^x1 g2^x2,
// d = g1^y1 g2^y2 and h = g1^z1 g2^z2.
func CSKey(gr Group, g2 *big.Int, sk CSSecret, s []byte) CSPublic {
    two := func(a, b *big.Int) *big.Int { return gr.Mul(gr.Exp(gr.G, a), gr.Exp(g2, b)) }
    return CSPublic{gr.G, g2, two(sk.X1, sk.X2), two(sk.Y1, sk.Y2), two(sk.Z1, sk.Z2), s}
}

// csHash is H^s(u1, u2, e) as a number modulo Q: SHA-256 of the key s and the
// three elements in decimal, reduced modulo Q.
func csHash(gr Group, s []byte, u1, u2, e *big.Int) *big.Int {
    h := sha256.New()
    h.Write(s)
    for _, x := range []*big.Int{u1, u2, e} {
        h.Write([]byte(x.String()))
        h.Write([]byte{0})
    }
    a := new(big.Int).SetBytes(h.Sum(nil))
    return a.Mod(a, gr.Q)
}

// CSEncrypt encrypts the group element m with the exponent r. With full false
// it is the light scheme, with v = c^r; with full true, v = c^r d^(r alpha).
func CSEncrypt(gr Group, pk CSPublic, m, r *big.Int, full bool) CSCiphertext {
    u1, u2 := gr.Exp(pk.G1, r), gr.Exp(pk.G2, r)
    e := gr.Mul(gr.Exp(pk.H, r), m)
    v := gr.Exp(pk.C, r)
    if full {
        ra := new(big.Int).Mul(r, csHash(gr, pk.S, u1, u2, e))
        v = gr.Mul(v, gr.Exp(pk.D, ra))
    }
    return CSCiphertext{u1, u2, e, v}
}

// CSDecrypt checks that the four parts are in the group and that v is right,
// and returns m and true, or nil and false (the symbol bot) when a check fails.
func CSDecrypt(gr Group, pk CSPublic, sk CSSecret, ct CSCiphertext, full bool) (*big.Int, bool) {
    for _, x := range []*big.Int{ct.U1, ct.U2, ct.E, ct.V} {
        if !gr.In(x) {
            return nil, false
        }
    }
    a1, a2 := new(big.Int).Set(sk.X1), new(big.Int).Set(sk.X2)
    if full {
        alpha := csHash(gr, pk.S, ct.U1, ct.U2, ct.E)
        a1.Add(a1, new(big.Int).Mul(sk.Y1, alpha))
        a2.Add(a2, new(big.Int).Mul(sk.Y2, alpha))
    }
    if gr.Mul(gr.Exp(ct.U1, a1), gr.Exp(ct.U2, a2)).Cmp(ct.V) != 0 {
        return nil, false
    }
    mask := gr.Mul(gr.Exp(ct.U1, sk.Z1), gr.Exp(ct.U2, sk.Z2))
    return gr.Mul(ct.E, gr.Inv(mask)), true
}
```

::: example ex:dlgc-cramer-shoup (The light scheme in the running group)
In the running group take $g_1 = 4$ and $g_2 = 4^5 \bmod 2039 = 1024$, and the secret key $x_1 = 11$, $x_2 = 22$, $z_1 = 33$, $z_2 = 44$. Then $c = 4^{11} \cdot 1024^{22} \bmod 2039 = 1565$ and $h = 4^{33} \cdot 1024^{44} \bmod 2039 = 681$. For $m = 530$ and $r = 456$ the sender computes
$$ u_1 = 4^{456} \bmod 2039 = 1777, \quad u_2 = 1024^{456} \bmod 2039 = 386, $$
$$ e = 681^{456} \cdot 530 \bmod 2039 = 1969 \cdot 530 \bmod 2039 = 1641, \quad v = 1565^{456} \bmod 2039 = 1016 . $$
The receiver finds $1777^{11} \cdot 386^{22} \bmod 2039 = 1016 = v$, so the test passes. The mask is $1777^{33} \cdot 386^{44} \bmod 2039 = 1969$, and $1641 \cdot 1969^{-1} \bmod 2039 = 530$. If an adversary multiplies $u_2$ by $4$, the test asks for $v = 485$ and refuses the ciphertext. If it multiplies $e$ by $4$, the ciphertext $(1777, 386, 447, 1016)$ passes the test and decrypts to $81 = 4 \cdot 530$. The test of the program checks these numbers.
:::

The last line of the example shows that the light scheme is still malleable: the test looks at $u_1$, $u_2$ and $v$, and not at $e$. So the light scheme is not secure under chosen ciphertexts in the sense of @def:rsac-pke-security, where queries after the challenge are allowed (@exr:dlgc-light-fails). It is secure in a weaker sense, with queries only before the challenge.

::: definition def:dlgc-cca1 (Security against queries before the challenge)
A public-key encryption scheme is secure against queries before the challenge if each efficient adversary has negligible advantage in the following game. It is the game with chosen ciphertexts of @def:rsac-pke-security, except that $\mathcal{A}$ may ask for decryptions only before it sends $m_0, m_1$.
:::

This weaker notion models a receiver who answers questions for a time and then stops. The light scheme reaches it.

::: theorem thm:dlgc-cramer-shoup (The light scheme is secure against queries before the challenge)
Let $\mathcal{A}$ be an adversary in the game of @def:dlgc-cca1 for the light scheme of Cramer and Shoup that runs in time $t$ and makes at most $Q$ decryption queries. Then there is a distinguisher $\mathcal{B}$ for the decisional problem of the same group generator that runs in time $t$ plus $O(Q)$ powers, with
$$ \mathrm{Adv}(\mathcal{A}) \le \mathrm{Adv}_{\mathrm{DDH}}(\mathcal{B}) + \frac{Q + 1}{q} . $$ {#eq:dlgc-cramer-shoup}
So if the decisional Diffie-Hellman assumption holds for $\mathrm{Gen}_{\mathbb{G}}$, the light scheme is secure against queries before the challenge.
:::

::: proof
The plan of the proof has three steps.

1. $\mathcal{B}$ builds the public key from its triple, keeps the whole secret key, and puts the triple into the challenge. When the triple is a Diffie-Hellman triple, $\mathcal{A}$ plays the real game.
2. When the triple is random, the challenge is a dishonest ciphertext. A decryption query with a dishonest pair passes the test only with probability $1/q$.
3. If no dishonest query passes, the challenge hides $b$ completely.

Step 1. The distinguisher $\mathcal{B}$ gets $(\mathbb{G}, q, g)$ and a triple $(X, Y, Z) = (g^w, g^r, Z)$, where $Z = g^{wr}$ in the first world and $Z = g^{c'}$ with $c'$ uniform in the second world. It sets $g_1 = g$ and $g_2 = X$, draws $x_1, x_2, z_1, z_2 \leftarrow \mathbb{Z}/q\mathbb{Z}$ itself, and sends $\mathcal{A}$ the public key $(\mathbb{G}, q, g_1, g_2, c, h)$ with $c = g_1^{x_1} g_2^{x_2}$ and $h = g_1^{z_1} g_2^{z_2}$. It knows the whole secret key, so it answers each decryption query by the rule $\mathrm{Dec}$. When $\mathcal{A}$ sends $m_0, m_1$, the distinguisher draws $b \leftarrow \{0, 1\}$ and sends the challenge
$$ (u_1, u_2, e, v) = (Y, \; Z, \; Y^{z_1} Z^{z_2} m_b, \; Y^{x_1} Z^{x_2}) . $$
It returns 1 if $\mathcal{A}$ returns $b' = b$, and 0 if not. The extra work is the two powers of the key, four powers for the challenge, and four powers for each query, so $O(Q)$ powers in all.

Let $P_0$ and $P_1$ be the probabilities that $\mathcal{B}$ returns 1 in the two worlds, so $\mathrm{Adv}_{\mathrm{DDH}}(\mathcal{B}) = \lvert P_0 - P_1 \rvert$. In the first world $g_2 = g^w$ is uniform in $\mathbb{G}$, and $Z = g_2^r$, so the challenge is $(g_1^r, g_2^r, h^r m_b, c^r)$ with $r$ uniform: an honest encryption of $m_b$. The key and the answers also have the law of the real game. So $P_0$ is the probability that $b' = b$ in the real game, and $\mathrm{Adv}(\mathcal{A}) = \lvert P_0 - \frac12 \rvert$. Since
$$ \Bigl\lvert P_0 - \tfrac12 \Bigr\rvert \le \lvert P_0 - P_1 \rvert + \Bigl\lvert P_1 - \tfrac12 \Bigr\rvert , $$
it remains to show that $\lvert P_1 - \frac12 \rvert \le (Q + 1)/q$.

Step 2. From now on we are in the second world. Write every element of $\mathbb{G}$ as a power of $g_1$. Then $g_2 = g_1^w$, $\log c = x_1 + w x_2$ and $\log h = z_1 + w z_2$, where all logarithms are to the base $g_1$ and all equations are modulo $q$. Call a query $(u_1, u_2, e, v)$ with four parts in $\mathbb{G}$ honest if $\log u_2 = w \log u_1$, and dishonest if not. For an honest query with $\log u_1 = s$,
$$ u_1^{x_1} u_2^{x_2} = g_1^{s(x_1 + w x_2)} = c^s, \qquad u_1^{z_1} u_2^{z_2} = g_1^{s(z_1 + w z_2)} = h^s . $$
So the answer to an honest query depends on the secret key only through $c$ and $h$.

Let Game 1 be the game that $\mathcal{A}$ plays in the second world, and let Game 2 be the same game, except that each dishonest query gets the answer $\bot$. Game 2 cannot be run fast, since the test needs $w$, but this does not matter, since we only compare probabilities. Let $F$ be the event that some dishonest query passes the test $v = u_1^{x_1} u_2^{x_2}$. The two games give the same answers until $F$ happens, so by @lem:secd-difference the probabilities that $b' = b$ in the two games differ by at most $\Pr[F]$, and $F$ has the same probability in both games.

We bound $\Pr[F]$ in Game 2. All queries come before the challenge, and $\mathcal{B}$ uses $Y$ and $Z$ only in the challenge. In Game 2, a query with a part outside $\mathbb{G}$ and a dishonest query get $\bot$, and an honest query gets an answer that depends only on $c$ and $h$. So the view of $\mathcal{A}$ up to any query depends on $(x_1, x_2)$ only through $\gamma = x_1 + w x_2$. Given this view, the pair $(x_1, x_2)$ is uniform on the $q$ solutions of $x_1 + w x_2 = \gamma$. Now take a dishonest query with $\log u_1 = s$ and $\log u_2 = s_2 \ne w s$. It passes the test exactly when $s x_1 + s_2 x_2 = \log v$. The linear system
$$ x_1 + w x_2 = \gamma, \qquad s x_1 + s_2 x_2 = \log v $$
has the determinant $s_2 - w s \ne 0$, so exactly one of the $q$ solutions of the first equation also solves the second. The query passes with probability $1/q$. There are at most $Q$ queries, so $\Pr[F] \le Q/q$ by the union bound.

Step 3. We now look at the challenge in Game 2. In the second world $Y = g_1^r$ and $Z = g_1^{c'}$, where $c'$ is uniform and independent of $w$ and $r$. Let $E$ be the event $c' = w r$; then $\Pr[E] = 1/q$. Suppose that $E$ does not happen. Before the challenge, the view of $\mathcal{A}$ depends on $(z_1, z_2)$ only through $\eta = z_1 + w z_2$, by the argument of Step 2. Given this view, $(z_1, z_2)$ is uniform on the $q$ solutions of $z_1 + w z_2 = \eta$, and it is independent of $(x_1, x_2)$. In the challenge,
$$ e = g_1^{r z_1 + c' z_2} \, m_b, \qquad v = g_1^{r x_1 + c' x_2} . $$
The system $z_1 + w z_2 = \eta$, $r z_1 + c' z_2 = k$ has the determinant $c' - w r \ne 0$. So as $(z_1, z_2)$ runs over the solutions of the first equation, $r z_1 + c' z_2$ takes each value $k$ in $\mathbb{Z}/q\mathbb{Z}$ exactly one time. Thus $g_1^{r z_1 + c' z_2}$ is uniform in $\mathbb{G}$ and independent of the view, of $v$, and of $b$. Then $e$ is uniform for $b = 0$ and for $b = 1$, and there are no queries after the challenge. So the whole view of $\mathcal{A}$ is independent of $b$, and $\Pr[b' = b \mid \text{not } E] = \frac12$ in Game 2.

Now put the steps together. Write $p_1$ and $p_2$ for the probabilities that $b' = b$ in Games 1 and 2. Then $p_1 = P_1$, and
$$ \Bigl\lvert p_2 - \tfrac12 \Bigr\rvert = \Pr[E] \, \Bigl\lvert \Pr[b' = b \mid E] - \tfrac12 \Bigr\rvert \le \frac{1}{2q} . $$
With Step 2,
$$ \Bigl\lvert P_1 - \tfrac12 \Bigr\rvert \le \lvert p_1 - p_2 \rvert + \Bigl\lvert p_2 - \tfrac12 \Bigr\rvert \le \frac{Q}{q} + \frac{1}{2q} \le \frac{Q + 1}{q} . $$
With Step 1 this gives @eq:dlgc-cramer-shoup. If the assumption holds, the first term is negligible, and $(Q + 1)/q$ is negligible since $Q$ is polynomial in $\lambda$ and $q \ge 2^{\lambda - 1}$.
:::

The proof never asks $\mathcal{B}$ to answer a query that it cannot answer, since $\mathcal{B}$ has the whole secret key. This is the new point in the method. In the proof for ElGamal the reduction knows no secret key, so it cannot decrypt. Here it can, and the decisional assumption is used only for the challenge. The price is that the challenge is not an honest ciphertext in the second world, and Step 2 must show that this ciphertext does not help $\mathcal{A}$. With queries after the challenge, Step 2 fails: $\mathcal{A}$ can send the changed challenge of @ex:dlgc-cramer-shoup, which has the dishonest pair of the challenge and passes the test.

## The full scheme

The full scheme closes this gap. It adds to the test a value that depends on all of $u_1$, $u_2$ and $e$, so that a changed ciphertext needs a new test value. Let $(\mathrm{Gen}_H, H)$ be a keyed hash family with values in $\mathbb{Z}/q\mathbb{Z}$, collision resistant in the sense of @def:hmsg-collision-resistant. The key generation also draws $y_1, y_2 \leftarrow \mathbb{Z}/q\mathbb{Z}$ and a hash key $s \leftarrow \mathrm{Gen}_H(1^\lambda)$, and publishes $d = g_1^{y_1} g_2^{y_2}$ and $s$. Encryption computes $u_1, u_2, e$ as before, then $\alpha = H^s(u_1, u_2, e)$ and
$$ v = c^r d^{r \alpha} . $$ {#eq:dlgc-cramer-shoup-full}
Decryption computes $\alpha$ in the same way and tests whether $v = u_1^{x_1 + y_1 \alpha} u_2^{x_2 + y_2 \alpha}$, with the same tests of membership. For an honest ciphertext the test passes, since $u_1^{x_1 + y_1 \alpha} u_2^{x_2 + y_2 \alpha} = c^r d^{r \alpha}$.

::: proposition prop:dlgc-cramer-shoup-full (The full scheme is secure under chosen ciphertexts)
If the decisional Diffie-Hellman assumption holds for $\mathrm{Gen}_{\mathbb{G}}$ and the hash family is collision resistant, then the full scheme of Cramer and Shoup is secure under chosen ciphertexts in the sense of @def:rsac-pke-security.
:::

We do not prove this here; the proof is @exr:dlgc-cramer-shoup-full, and the original is [@cramershoup1998, Theorem 1]. That paper needs a weaker property of the hash than collision resistance. The proof follows the three steps above. The new case is a query after the challenge that differs from the challenge. If it has the same $(u_1, u_2, e)$, then the right $v$ is the same as in the challenge. So a different $v$ is refused, and the same $v$ gives the forbidden query. If it has the same $\alpha$ for other $(u_1, u_2, e)$, it gives a collision of $H^s$. In the remaining case, the test of a dishonest query involves the four exponents $x_1, x_2, y_1, y_2$. The view of $\mathcal{A}$, which now includes the challenge, fixes only three linear forms in them, and the query adds a fourth independent form. So, apart from events of small probability, it passes with probability close to $1/q$ again. The program checks the first case on an example: the changed ciphertext with $e g_1$ that the light scheme accepts is refused by the full scheme, since its $\alpha$ is different.

The scheme has a cost: a ciphertext has four elements in place of two, and decryption needs four powers in place of one, not counting the tests of membership. In practice, encryption with a public key carries only a short key, so this cost is paid once for each message.

::: check chk:dlgc-cramer-shoup
In @ex:dlgc-cramer-shoup, why does the receiver refuse the ciphertext with $u_2$ replaced by $4 u_2$ but accept the ciphertext with $e$ replaced by $4 e$? In the proof of @thm:dlgc-cramer-shoup, which of the two ciphertexts is dishonest?
:::
