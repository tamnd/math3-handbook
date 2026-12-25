---
title: The sl_2 of a root
---

In $\mathfrak{sl}_3$ the matrices $E_{12}$, $E_{21}$ and $E_{11} - E_{22}$ span a copy of $\mathfrak{sl}_2$. It belongs to the pair of roots $\pm(\varepsilon_1 - \varepsilon_2)$. This section finds such a copy for every root of $L$, and then studies $L$ as a module of the copy.

## A root and its negative

Recall from @cor:rtsp-form-on-h the element $t_\lambda \in H$ with $\kappa(t_\lambda, h) = \lambda(h)$ for all $h \in H$.

::: lemma lem:rtsp-root-facts (First facts on roots)
Let $\Phi$ be the set of roots of $L$ with respect to $H$.

1. $\Phi$ spans $H^*$.
2. If $\alpha \in \Phi$, then $-\alpha \in \Phi$.
3. If $\alpha \in \Phi$, $x \in L_\alpha$ and $y \in L_{-\alpha}$, then $[x, y] = \kappa(x, y)t_\alpha$. So $[L_\alpha, L_{-\alpha}] = \mathbb{C}t_\alpha$.
4. If $\alpha \in \Phi$, then $\alpha(t_\alpha) = \kappa(t_\alpha, t_\alpha) \neq 0$.
:::

::: proof
1. If $\Phi$ does not span $H^*$, then there is $h \neq 0$ in $H$ with $\alpha(h) = 0$ for all $\alpha \in \Phi$. Then $h$ commutes with $H$ and with every $L_\alpha$, so $h$ lies in the center of $L$. The center of a semisimple algebra is $0$ (@prop:nsol-no-abelian), a contradiction.

2. By @prop:rtsp-orthogonality, $\dim L_{-\alpha} = \dim L_\alpha \neq 0$.

3. By @prop:rtsp-decomposition, $[x, y] \in H$. Let $h \in H$. The form is invariant, so
$$ \kappa(h, [x, y]) = \kappa([h, x], y) = \alpha(h)\kappa(x, y) = \kappa(h, t_\alpha)\kappa(x, y) = \kappa(h, \kappa(x, y)t_\alpha) . $$
The restriction of $\kappa$ to $H$ is nondegenerate, so $[x, y] = \kappa(x, y)t_\alpha$. This shows that $[L_\alpha, L_{-\alpha}] \subseteq \mathbb{C}t_\alpha$. For $x \neq 0$ in $L_\alpha$ there is $y \in L_{-\alpha}$ with $\kappa(x, y) \neq 0$ (@prop:rtsp-orthogonality). So the two spaces are equal.

4. The equality is the definition of $t_\alpha$ with $h = t_\alpha$. Suppose that $\alpha(t_\alpha) = 0$. Choose $x \in L_\alpha$ and $y \in L_{-\alpha}$ with $\kappa(x, y) = 1$. Then $[x, y] = t_\alpha$, $[t_\alpha, x] = \alpha(t_\alpha)x = 0$ and $[t_\alpha, y] = -\alpha(t_\alpha)y = 0$. So $K = \mathbb{C}x + \mathbb{C}y + \mathbb{C}t_\alpha$ is a subalgebra with $[K, K] = \mathbb{C}t_\alpha$ and $[K, [K, K]] = 0$. It is solvable, and so is $\operatorname{ad}_L K$. By @cor:nsol-triangular, $L$ has a basis in which all $\operatorname{ad} z$ with $z \in K$ are upper triangular. Then $\operatorname{ad} t_\alpha = [\operatorname{ad} x, \operatorname{ad} y]$ is upper triangular with diagonal $0$, so it is nilpotent. But $t_\alpha \in H$, so $\operatorname{ad} t_\alpha$ is also diagonalizable. So $\operatorname{ad} t_\alpha = 0$, and $t_\alpha$ lies in the center, which is $0$. This contradicts $\alpha \neq 0$.
:::

::: lean lem:rtsp-root-facts
:::

So for a root $\alpha$ we can divide by $\alpha(t_\alpha)$.

::: definition def:rtsp-coroot (Coroots)
Let $\alpha \in \Phi$. The **coroot** of $\alpha$ is the element
$$ h_\alpha = \frac{2}{\kappa(t_\alpha, t_\alpha)}\,t_\alpha \in H . $$ {#eq:rtsp-coroot}
:::

::: lean def:rtsp-coroot
:::

The factor makes $\alpha(h_\alpha) = 2$, as for $h$ and $e$ in $\mathfrak{sl}_2$. Since $t_{-\alpha} = -t_\alpha$, we have $h_{-\alpha} = -h_\alpha$. The coroot is the only element of the line $[L_\alpha, L_{-\alpha}]$ on which $\alpha$ has the value $2$. This gives a way to compute it without the Killing form.

::: theorem thm:rtsp-sl2-of-root (The copy of $\mathfrak{sl}_2$ of a root)
Let $\alpha \in \Phi$, and let $e_\alpha \in L_\alpha$ be nonzero. Then there is $f_\alpha \in L_{-\alpha}$ with
$$ [h_\alpha, e_\alpha] = 2e_\alpha, \qquad [h_\alpha, f_\alpha] = -2f_\alpha, \qquad [e_\alpha, f_\alpha] = h_\alpha . $$ {#eq:rtsp-triple}
So $S_\alpha = \mathbb{C}e_\alpha \oplus \mathbb{C}h_\alpha \oplus \mathbb{C}f_\alpha$ is a subalgebra of $L$ isomorphic to $\mathfrak{sl}_2(\mathbb{C})$.
:::

::: proof
By @prop:rtsp-orthogonality there is $y \in L_{-\alpha}$ with $\kappa(e_\alpha, y) \neq 0$. Multiply $y$ by a number to get $f_\alpha$ with $\kappa(e_\alpha, f_\alpha) = 2/\kappa(t_\alpha, t_\alpha)$. By part 3 of @lem:rtsp-root-facts, $[e_\alpha, f_\alpha] = \kappa(e_\alpha, f_\alpha)t_\alpha = h_\alpha$. The other two equations hold since $\alpha(h_\alpha) = 2$, and $e_\alpha$ and $f_\alpha$ are root vectors for $\alpha$ and $-\alpha$. The three elements are not $0$ and lie in three different summands of @eq:rtsp-decomposition, so they are linearly independent. The equations are those of $e, h, f$ in $\mathfrak{sl}_2$.
:::

::: lean thm:rtsp-sl2-of-root
:::

So every root gives an [[sl2-triple|$\mathfrak{sl}_2$-triple]] in $L$. In $\mathfrak{sl}_n$ the root $\alpha = \varepsilon_i - \varepsilon_j$ has the triple
$$ e_\alpha = E_{ij}, \qquad f_\alpha = E_{ji}, \qquad h_\alpha = E_{ii} - E_{jj} . $$ {#eq:rtsp-sln-triple}
@fig:rtsp-sl2-of-root shows the three copies in $\mathfrak{sl}_3$.

::: figure fig:rtsp-sl2-of-root {fig=a9-rtsp-sl2-of-root width=0.85}
The three copies of $\mathfrak{sl}_2$ in $\mathfrak{sl}_3$ for the pairs of roots $\pm(\varepsilon_1 - \varepsilon_2)$, $\pm(\varepsilon_2 - \varepsilon_3)$ and $\pm(\varepsilon_1 - \varepsilon_3)$. Each panel shades the four places of the matrix that the copy uses.
:::

::: example ex:rtsp-coroot-sl3 (Coroots in $\mathfrak{sl}_3$)
For $\alpha = \varepsilon_1 - \varepsilon_2$ we found $t_\alpha = \tfrac16(E_{11} - E_{22})$ in @ex:rtsp-t-sl3. So $\kappa(t_\alpha, t_\alpha) = \alpha(t_\alpha) = \tfrac13$, and $h_\alpha = 6t_\alpha = E_{11} - E_{22}$. This agrees with @eq:rtsp-sln-triple. Here $\kappa(e_\alpha, f_\alpha) = 6\operatorname{tr}(E_{12}E_{21}) = 6 = 2/\tfrac13$, as in the proof.

The coroots of $\varepsilon_1 - \varepsilon_2$, $\varepsilon_2 - \varepsilon_3$ and $\varepsilon_1 - \varepsilon_3$ are $\operatorname{diag}(1, -1, 0)$, $\operatorname{diag}(0, 1, -1)$ and $\operatorname{diag}(1, 0, -1)$. Here the third is the sum of the first two. In Section 6.9 we meet a root $\alpha + \beta$ with $h_{\alpha + \beta} \neq h_\alpha + h_\beta$.
:::

## Root spaces are lines

Now $L$ is a module of $S_\alpha$, by $\operatorname{ad}$. We know all such modules: they are sums of the modules $V(m)$. In $V(m)$ the eigenvalues of $h$ are $m, m - 2, \dots, -m$, each with multiplicity $1$ (@thm:sltw-classification). We apply this to the part of $L$ that belongs to the line of $\alpha$.

::: theorem thm:rtsp-dim-one (Root spaces are lines, and the only multiples are $\pm\alpha$)
Let $\alpha \in \Phi$.

1. $\dim L_\alpha = 1$.
2. If $c \in \mathbb{C}$ and $c\alpha \in \Phi$, then $c = 1$ or $c = -1$.
:::

::: proof
Let $e_\alpha, h_\alpha, f_\alpha$ and $S_\alpha$ be as in @thm:rtsp-sl2-of-root, for some choice of $e_\alpha$. Let $M$ be the direct sum of all weight spaces $L_{c\alpha}$ with $c \in \mathbb{C}$. For $c = 0$ this space is $H$, and only finitely many of the spaces are not $0$. By @prop:rtsp-additive, $\operatorname{ad} e_\alpha$ maps $L_{c\alpha}$ into $L_{(c + 1)\alpha}$ and $\operatorname{ad} f_\alpha$ maps it into $L_{(c - 1)\alpha}$. So $M$ is an $S_\alpha$-module. On $L_{c\alpha}$ the element $h_\alpha$ acts by $c\alpha(h_\alpha) = 2c$. The eigenvalues of $h_\alpha$ on $M$ are integers, so $2c \in \mathbb{Z}$ whenever $c\alpha$ is a root. The eigenspace for $0$ is $H$.

*Two submodules that we know.* Let $H' = \ker\alpha \subseteq H$, of dimension $\dim H - 1$. For $h \in H'$ we have $[h, e_\alpha] = \alpha(h)e_\alpha = 0$, $[h, f_\alpha] = 0$ and $[h, h_\alpha] = 0$. So $S_\alpha$ acts on $H'$ as $0$, and $H'$ is a submodule. The second submodule is $S_\alpha$. Since $\alpha(h_\alpha) = 2$, $h_\alpha \notin H'$. So the sum $H' \oplus S_\alpha$ is direct, and it contains $H = H' \oplus \mathbb{C}h_\alpha$.

*The rest has only odd weights.* By complete reducibility (@prop:sltw-complete-reducibility) there is a submodule $N$ with $M = H' \oplus S_\alpha \oplus N$. The eigenspace of $h_\alpha$ on $M$ for $0$ is $H$, and it lies in $H' \oplus S_\alpha$. So $0$ is not an eigenvalue of $h_\alpha$ on $N$. Each $V(m)$ with $m$ even has the eigenvalue $0$. So $N$ is a sum of modules $V(m)$ with $m$ odd, and it has only odd eigenvalues.

*The conclusion.* The eigenvalue $2$ of $h_\alpha$ on $M$ belongs to $L_\alpha$. It does not occur in $N$ or $H'$, so $L_\alpha = \mathbb{C}e_\alpha$. This is part 1. The eigenvalue $4$ belongs to $L_{2\alpha}$, and it occurs in none of $H'$, $S_\alpha$, $N$. So $2\alpha$ is not a root. We have shown this for every root $\alpha$: the double of a root is never a root. So $\tfrac12\alpha$ is not a root, because its double is the root $\alpha$. This says that the eigenvalue $1$, which belongs to $L_{\alpha/2}$, does not occur on $M$. But every $V(m)$ with $m$ odd has the eigenvalue $1$. So $N = 0$ and $M = H' \oplus S_\alpha = H \oplus \mathbb{C}e_\alpha \oplus \mathbb{C}f_\alpha$. The only roots among the multiples $c\alpha$ are $\alpha$ and $-\alpha$.
:::

::: lean thm:rtsp-dim-one
:::

The theorem has two direct consequences. First, $\dim L = \dim H + |\Phi|$, with $|\Phi|$ even. Second, the triple of a root is unique up to scale: $e_\alpha$ can be multiplied by a number $c \neq 0$, and then $f_\alpha$ is divided by $c$. So the subalgebra $S_\alpha$ depends only on $\alpha$, and $S_{-\alpha} = S_\alpha$.

## Computing roots and coroots

::: algorithm alg:rtsp-root-spaces (Roots, triples and coroots)
Input: the weight spaces from @alg:rtsp-weights for a semisimple $L \subseteq \mathfrak{gl}_n$ and a maximal toral subalgebra $H$ of diagonal matrices. Output: for each root $\alpha$ a triple $e, f, h_\alpha$.

1. Leave out the weight $0$. Each other weight $\alpha$ is a root.
2. Take the single basis vectors $e$ of $L_\alpha$ and $f$ of $L_{-\alpha}$. If one of the spaces is not a line, report an error in the input.
3. Compute $c = [e, f] = ef - fe$ and the number $\alpha(c)$ from $[c, e] = \alpha(c)e$.
4. Return $e$, $f$ and $h_\alpha = \tfrac{2}{\alpha(c)}\,c$.
:::

In step 3, $c = \kappa(e, f)t_\alpha$ with $\kappa(e, f) \neq 0$, since the two lines are paired. So $\alpha(c) \neq 0$, and $h_\alpha$ is the element of the line with $\alpha(h_\alpha) = 2$. The listing keeps the diagonal of $h_\alpha$.

```go file=examples/A9/roots/roots.go region=roots
for _, s := range spaces {
    if s.Weight.isZero() {
        continue
    }
    t := spaces[s.Weight.Neg().key()]
    if t == nil || len(s.Basis) != 1 || len(t.Basis) != 1 {
        return nil, fmt.Errorf("roots: the weight %v has no line, or its negative has none", s.Weight)
    }
    e, f := s.Basis[0], t.Basis[0]
    c := algebras.Bracket(e, f)
    two := new(big.Rat).Quo(big.NewRat(2, 1), value(c, e)) // value(c, e) is alpha(c)
    h := make([]*big.Rat, len(c))
    for i := range c {
        h[i] = new(big.Rat).Mul(two, c[i][i])
    }
    out = append(out, Root{Weight: s.Weight, E: e, F: f, Coroot: h})
}
```

::: example ex:rtsp-root-so3 (The coroot of $\mathfrak{so}_3$)
In @ex:rtsp-so3-weights take $e = E_{13} - E_{32}$ and $f = E_{23} - E_{31}$. Then $ef = -E_{11} - E_{33}$ and $fe = -E_{22} - E_{33}$, so $c = [e, f] = E_{22} - E_{11}$. With $a = E_{11} - E_{22}$ and $\alpha(a) = 1$ we get $\alpha(c) = -1$ and $h_\alpha = -2c = 2a = \operatorname{diag}(2, -2, 0)$. The triple is $e, -2f, h_\alpha$. The eigenvalues of $h_\alpha$ on $\mathbb{C}^3$ are $2, 0, -2$, so $\mathbb{C}^3$ is the module $V(2)$ of this copy.
:::

::: check chk:rtsp-sl2
1. Let $\alpha \in \Phi$ and $e_\alpha \in L_\alpha$, $e_\alpha \neq 0$. Can $f_\alpha$ in @thm:rtsp-sl2-of-root be chosen in two ways?
2. Compute $\kappa(h_\alpha, h_\alpha)$ in terms of $\kappa(t_\alpha, t_\alpha)$, and check the result for $\mathfrak{sl}_3$.
3. A semisimple $L$ has $\dim H = 1$. Show that $\dim L = 3$.
:::
