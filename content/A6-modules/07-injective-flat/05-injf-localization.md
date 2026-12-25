---
title: Localization of modules
---

## Fractions with a module on top

In this section and the next, $R$ is a commutative ring. A4 built the ring of fractions $S^{-1}R$ of a domain. We now allow a module on top of the fractions. Take $M = \mathbb{Z}/12$ and let the denominators be the odd integers. A fraction is $m/s$ with $m \in \mathbb{Z}/12$ and $s$ odd. Since $3$ is a denominator, it should become a unit. But $3 \cdot 4 = 0$ in $\mathbb{Z}/12$, so $4/1$ must be $0$. The rule of A4, $m/s = m'/s'$ when $s'm = sm'$, does not make $4/1$ equal to $0/1$, and it is not even transitive here. Indeed $4/1 \sim 0/3$, since $3 \cdot 4 = 0 = 1 \cdot 0$ in $\mathbb{Z}/12$, and $0/3 \sim 0/1$. But $1 \cdot 4 \neq 1 \cdot 0$. An extra factor $u$ from the denominators repairs this.

::: definition def:injf-localized-module (Localized module)
Let $R$ be a commutative ring, $S$ a multiplicative set of $R$, and $M$ an $R$-module. On $M \times S$ put $(m, s) \sim (m', s')$ when $u(s'm - sm') = 0$ for some $u \in S$. The **localized module** $S^{-1}M$ is the set of classes $m/s$ of the pairs, with
$$ \frac{m}{s} + \frac{m'}{s'} = \frac{s'm + sm'}{ss'}, \qquad \frac{r}{t} \cdot \frac{m}{s} = \frac{rm}{ts} . $$ {#eq:injf-operations}
For a prime ideal $\mathfrak{p}$ of $R$, $M_{\mathfrak{p}}$ is $S^{-1}M$ for $S = R \setminus \mathfrak{p}$. For $R = \mathbb{Z}$ and a prime $p$ we write $M_{(p)}$ for $M_{p\mathbb{Z}}$.
:::

::: lean def:injf-localized-module
:::

The relation is transitive. If $u(s'm - sm') = 0$ and $v(s''m' - s'm'') = 0$, then
$$ uvs'(s''m - sm'') = vs'' \cdot u(s'm - sm') + us \cdot v(s''m' - s'm'') = 0 , $$
and $uvs' \in S$. The checks that the operations @eq:injf-operations are well defined and obey the rules of a module are of the same kind. For $M = R$ they give the ring $S^{-1}R$, and $S^{-1}M$ is an $S^{-1}R$-module. If $R$ is a domain and $0 \notin S$, the factor $u$ can be cancelled, and $S^{-1}R$ is the ring of fractions of @def:idom-ring-of-fractions. So $\mathbb{Z}_{(p)}$ is the ring of the fractions $a/b$ with $p \nmid b$ (@ex:idom-rings-of-fractions).

The map $\lambda: M \to S^{-1}M$, $\lambda(m) = m/1$, is $R$-linear. Its kernel is the set of $m$ with $um = 0$ for some $u \in S$. If $0 \in S$, then $S^{-1}M = 0$.

::: example ex:injf-z12 (The localizations of the integers modulo 12)
Let $M = \mathbb{Z}/12$. At the prime $2$, the odd number $3$ kills $4$ and $8$, and no odd number kills the other elements, so $\ker \lambda = \{0, 4, 8\}$. For odd $s$ choose $t$ with $st \equiv 1 \pmod 4$. Then $m/s = tm/1$, since $3(m - stm) = 3(1 - st)m = 0$ in $\mathbb{Z}/12$. So $\lambda$ is onto, and $M_{(2)} \cong M/\{0, 4, 8\} \cong \mathbb{Z}/4$ (@fig:injf-localization). In the same way $4$ kills $\{0, 3, 6, 9\}$, and $M_{(3)} \cong \mathbb{Z}/3$. For a prime $p \geq 5$, the number $12$ lies in $S = \mathbb{Z} \setminus p\mathbb{Z}$ and kills $M$, so $M_{(p)} = 0$.
:::

::: figure fig:injf-localization {fig=a6-injf-localization width=0.9}
The maps $\lambda$ from $\mathbb{Z}/12$ to its localizations. (a) $\lambda: \mathbb{Z}/12 \to (\mathbb{Z}/12)_{(2)} \cong \mathbb{Z}/4$. (b) $\lambda: \mathbb{Z}/12 \to (\mathbb{Z}/12)_{(3)} \cong \mathbb{Z}/3$. Each element goes to its remainder modulo $4$ or modulo $3$. The kernels $\{0, 4, 8\}$ and $\{0, 3, 6, 9\}$ are the elements killed by $3$ and by $4$, numbers that become units.
:::

## Localization as a tensor product

::: theorem thm:injf-localization-tensor (Localization is a tensor product)
Let $R$ be a commutative ring, $S$ a multiplicative set and $M$ an $R$-module. There is an isomorphism of $S^{-1}R$-modules
$$ S^{-1}R \otimes_R M \cong S^{-1}M, \qquad \frac{r}{s} \otimes m \mapsto \frac{rm}{s} , $$
with inverse $m/s \mapsto (1/s) \otimes m$.
:::

::: proof
The map $\beta(r/s, m) = rm/s$ is well defined: if $u(s'r - sr') = 0$, then $u(s'rm - sr'm) = 0$, so $rm/s = r'm/s'$. It is additive in each variable, and $\beta((r/s)a, m) = \beta(r/s, am)$ for $a \in R$. By @thm:tnsm-universal it gives a homomorphism $\varphi$ with $\varphi((r/s) \otimes m) = rm/s$.

Put $\psi(m/s) = (1/s) \otimes m$. If $u(s'm - sm') = 0$, then
$$ \frac1s \otimes m = \frac{us'}{uss'} \otimes m = \frac{1}{uss'} \otimes us'm = \frac{1}{uss'} \otimes usm' = \frac{1}{s'} \otimes m' , $$
so $\psi$ is well defined. It is additive, since $(1/ss') \otimes (s'm + sm') = (1/s) \otimes m + (1/s') \otimes m'$. Now $\varphi\psi(m/s) = m/s$, and $\psi\varphi((r/s) \otimes m) = (1/s) \otimes rm = (r/s) \otimes m$. The pure tensors generate $S^{-1}R \otimes_R M$, so $\psi\varphi$ is the identity. By @eq:injf-operations, $\varphi$ is $S^{-1}R$-linear.
:::

::: lean thm:injf-localization-tensor
:::

So $\mathbb{Q} \otimes M \cong S^{-1}M$ with $S = \mathbb{Z} \setminus \{0\}$, which kills the torsion of $M$, as @prop:tnsm-q-torsion found. Let $n = p^e m$ with $p \nmid m$. By @prop:snf-crt-split, $\mathbb{Z}/n \cong \mathbb{Z}/p^e \oplus \mathbb{Z}/m$. The number $m$ lies in $S = \mathbb{Z} \setminus p\mathbb{Z}$ and kills $\mathbb{Z}/m$, so $(\mathbb{Z}/m)_{(p)} = 0$. Each $s \in S$ is a unit modulo $p^e$, so $\lambda: \mathbb{Z}/p^e \to (\mathbb{Z}/p^e)_{(p)}$ is injective, and it is onto, since $x/s = s^{-1}x/1$. By @prop:tnsm-direct-sums, localization keeps direct sums, so
$$ \mathbb{Z}_{(p)} \otimes \mathbb{Z}/n \cong (\mathbb{Z}/n)_{(p)} \cong \mathbb{Z}/p^e . $$ {#eq:injf-zp-zn}
This gives the localizations of each finite abelian group from its invariant factors.

::: algorithm alg:injf-localize (Localizing a finite abelian group) {lean="none: the proof needs the localization of a finite cyclic group at a prime and the bookkeeping of invariant factors, which Mathlib does not have"}
Input: the invariant factors $d_1 \mid d_2 \mid \dots \mid d_k$ of a finite abelian group $A$, and a prime $p$. Output: the invariant factors of $A_{(p)}$.

1. for each $i$: $e_i \gets$ the exponent of $p$ in $d_i$
2. return the numbers $p^{e_i}$ with $e_i > 0$, in order
:::

Since $d_i$ divides $d_{i+1}$, $e_i \leq e_{i+1}$, so the output is again a chain of invariant factors. For $A = \mathbb{Z}/6 \oplus \mathbb{Z}/60$, the localizations are $\mathbb{Z}/2 \oplus \mathbb{Z}/4$ at $2$, $\mathbb{Z}/3 \oplus \mathbb{Z}/3$ at $3$, and $\mathbb{Z}/5$ at $5$. Their orders are $8$, $9$ and $5$, with product $360 = 6 \cdot 60$. In general $A \cong \bigoplus_p A_{(p)}$, by @prop:snf-crt-split applied to each invariant factor. The function `Localize` in `examples/A6/injflat` follows the algorithm, and `TestLocalize` checks this example.

```go file=examples/A6/injflat/injflat.go region=localize
var out []int64
for _, di := range d {
    q := int64(1)
    for di%p == 0 {
        q, di = q*p, di/p
    }
    if q > 1 {
        out = append(out, q)
    }
}
```

## Localization is exact

::: proposition prop:injf-localization-exact (Localization is exact)
Let $R$ be a commutative ring and $S$ a multiplicative set. For a linear map $f: A \to B$, put $S^{-1}f(a/s) = f(a)/s$.

1. If $A \xrightarrow{f} B \xrightarrow{g} C$ is exact at $B$, then $S^{-1}A \xrightarrow{S^{-1}f} S^{-1}B \xrightarrow{S^{-1}g} S^{-1}C$ is exact at $S^{-1}B$.
2. $S^{-1}R$ is a flat $R$-module.
:::

::: proof
1. Since $gf = 0$, $S^{-1}g\, S^{-1}f = 0$. Let $g(b)/s = 0$ in $S^{-1}C$. Then $u\,g(b) = 0$ for some $u \in S$, so $g(ub) = 0$ and $ub = f(a)$ for some $a \in A$. Thus $b/s = ub/(us) = S^{-1}f(a/(us))$.

2. Let $f: A \to B$ be injective. By @thm:injf-localization-tensor and the isomorphism $a \otimes x \mapsto x \otimes a$ from $A \otimes S^{-1}R$ to $S^{-1}R \otimes A$, the map $f \otimes 1$ becomes $S^{-1}f$. By part 1, with the exact sequence $0 \to A \to B$, the map $S^{-1}f$ is injective.
:::

::: lean prop:injf-localization-exact
:::

So $\mathbb{Z}_{(p)}$, $\mathbb{Z}[1/2]$ and $\mathbb{Q}$ are flat $\mathbb{Z}$-modules, and none of them is projective (@prop:injf-q-not-projective, @exr:injf-zp-not-projective). This gives a second proof that $\mathbb{Q}$ is flat, without @lem:injf-finite.

::: check chk:injf-localization
1. Find the kernel of $\lambda: \mathbb{Z}/18 \to (\mathbb{Z}/18)_{(3)}$, and the group $(\mathbb{Z}/18)_{(3)}$.
2. Find $(\mathbb{Z}/2 \oplus \mathbb{Z}/36)_{(2)}$ and $(\mathbb{Z}/2 \oplus \mathbb{Z}/36)_{(3)}$.
3. Show that $\mathbb{Z}[1/2] \otimes \mathbb{Z}/6 \cong \mathbb{Z}/3$, where $\mathbb{Z}[1/2] = S^{-1}\mathbb{Z}$ for $S = \{1, 2, 4, 8, \dots\}$.
:::
