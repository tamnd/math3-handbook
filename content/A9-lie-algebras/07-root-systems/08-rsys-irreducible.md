---
title: Irreducible root systems
---

The picture of $A_1 \times A_1$ consists of two lines that know nothing of each other. The other three pictures do not split in this way.

## Orthogonal parts

::: definition def:rsys-irreducible (Irreducible root system)
A root system $\Phi$ is an **irreducible root system** if it is not the union of two nonempty subsets $\Phi_1$ and $\Phi_2$ with $(\alpha, \beta) = 0$ for all $\alpha \in \Phi_1$ and $\beta \in \Phi_2$. Otherwise it is reducible.
:::

::: lean def:rsys-irreducible
:::

Two such subsets have no common element $\alpha$, since $(\alpha, \alpha) \neq 0$. Let $E_i$ be the span of $\Phi_i$. Then $E = E_1 \oplus E_2$, and the two spaces are orthogonal. We have $\Phi \cap E_1 = \Phi_1$, since a root in $\Phi_2 \cap E_1$ would be orthogonal to itself. For $\alpha, \beta \in \Phi_1$ the root $s_\alpha(\beta)$ is in $E_1$, so it is in $\Phi_1$. So $\Phi_1$ is a root system in $E_1$, and in the same way $\Phi_2$ is one in $E_2$. We call $\Phi$ the orthogonal union of $\Phi_1$ and $\Phi_2$. The same words apply to more than two parts.

In the other direction, let $\Phi_1$ and $\Phi_2$ be root systems in $E_1$ and $E_2$. Then $\Phi_1 \cup \Phi_2$ is a root system in the orthogonal sum $E_1 \oplus E_2$. A reflection in a root of one part fixes the other part, and the new pairings are $0$. This explains the name $A_1 \times A_1$.

::: proposition prop:rsys-decomposition (Decomposition into irreducible parts) {lean="none: Mathlib has no decomposition of a root system into irreducible parts"}
Every root system $\Phi$ is the orthogonal union of irreducible root systems $\Phi_1, \dots, \Phi_m$. These subsets of $\Phi$ are unique up to their order.
:::

::: proof
For $\alpha, \beta \in \Phi$ write $\alpha \sim \beta$ if there is a chain of roots $\alpha = \gamma_0, \gamma_1, \dots, \gamma_k = \beta$ with $k \geq 0$ and $(\gamma_{i-1}, \gamma_i) \neq 0$ for $1 \leq i \leq k$. This is an equivalence relation. Let $\Phi_1, \dots, \Phi_m$ be its classes.

*Existence.* Roots in different classes are orthogonal, since otherwise they would form a chain. So $\Phi$ is the orthogonal union of the $\Phi_i$, and each $\Phi_i$ is a root system in its span. Suppose that $\Phi_i = A \cup B$ with nonempty orthogonal subsets. A chain leads from a root in $A$ to a root in $B$. All its members are in the class $\Phi_i$, so two neighbors of the chain exist with the first in $A$ and the second in $B$. They are orthogonal, a contradiction.

*Uniqueness.* Let $\Phi$ be the orthogonal union of irreducible root systems $\Psi_1, \dots, \Psi_p$. Two neighbors in a chain are not orthogonal, so they lie in the same $\Psi_j$. So the whole chain lies in one $\Psi_j$, and each class $\Phi_i$ is contained in one $\Psi_j$. So each $\Psi_j$ is a union of classes, which are orthogonal to each other. Since $\Psi_j$ is irreducible, it is a single class. So $\{\Psi_1, \dots, \Psi_p\} = \{\Phi_1, \dots, \Phi_m\}$.
:::

## The base decides

To test a large root system it is enough to look at $\ell$ vectors.

::: proposition prop:rsys-irreducible-base (Irreducibility from a base) {lean="none: Mathlib does not state irreducibility of a root system in terms of a base"}
Let $\Delta$ be a base of $\Phi$. Then $\Phi$ is reducible exactly when $\Delta$ is the union of two nonempty subsets that are orthogonal to each other.
:::

::: proof
Suppose first that $\Phi$ is the orthogonal union of $\Phi_1$ and $\Phi_2$. Put $\Delta_i = \Delta \cap \Phi_i$. These sets are orthogonal with the union $\Delta$. If $\Delta_1$ were empty, then $\Delta \subseteq \Phi_2$, and a root in $\Phi_1$ would be orthogonal to the basis $\Delta$ of $E$. So it would be $0$, which is impossible. So $\Delta_1$ is not empty, and in the same way $\Delta_2$ is not empty.

Suppose now that $\Delta = \Delta_1 \cup \Delta_2$ with nonempty orthogonal subsets, and let $E_i$ be the span of $\Delta_i$. We claim that every root lies in $E_1$ or in $E_2$. It is enough to show this for positive roots $\beta$, and we use induction on $\operatorname{ht}(\beta)$. For height $1$ the root is simple. Let the height be greater. By @prop:rsys-add-simple, $\beta = \beta' + \alpha$ with $\beta' \in \Phi^+$ and $\alpha \in \Delta$. By induction $\beta'$ is in $E_1$ or $E_2$, and we may assume $\beta' \in E_1$. If $\alpha \in \Delta_1$, then $\beta \in E_1$. If $\alpha \in \Delta_2$, then $(\beta', \alpha) = 0$, and
$$ s_\alpha(\beta) = s_\alpha(\beta') + s_\alpha(\alpha) = \beta' - \alpha $$
is a root. Its coefficient at $\alpha$ is $-1$, and it has a positive coefficient at some element of $\Delta_1$. This contradicts (B2), so this case does not occur. This proves the claim. So $\Phi$ is the union of $\Phi \cap E_1$ and $\Phi \cap E_2$. These sets are orthogonal, and they contain $\Delta_1$ and $\Delta_2$, so they are not empty.
:::

So $A_2$, $B_2$ and $G_2$ are irreducible, since their two simple roots are not orthogonal.

## Simple algebras

What do the parts of $\Phi$ mean for the Lie algebra?

::: theorem thm:rsys-simple-irreducible (Simple algebras and irreducible root systems)
Let $L$ be a semisimple Lie algebra over $\mathbb{C}$ with a maximal toral subalgebra $H$ and the root system $\Phi$. Then $L$ is simple if and only if $\Phi$ is irreducible.
:::

::: proof
We show that $L$ is not simple exactly when $\Phi$ is reducible. By (R1) there are roots, and $[L_\alpha, L_{-\alpha}] \neq 0$. So $L$ is not abelian, and "not simple" means that there is an ideal other than $0$ and $L$.

*A splitting of $\Phi$ gives an ideal.* Let $\Phi$ be the orthogonal union of $\Phi_1$ and $\Phi_2$, both nonempty. Let $H_1$ be the span of the elements $t_\alpha$ with $\alpha \in \Phi_1$ (@cor:rtsp-form-on-h), and put
$$ I = H_1 \oplus \bigoplus_{\alpha \in \Phi_1} L_\alpha . $$ {#eq:rsys-ideal}
We show that $I$ is an ideal. Since $L = H \oplus \bigoplus_{\beta \in \Phi} L_\beta$, it is enough to bracket $I$ with $H$ and with each $L_\beta$. We have $[H, H_1] = 0$ and $[H, L_\alpha] \subseteq L_\alpha$. For $\beta \in \Phi$, $\alpha \in \Phi_1$ and $x \in L_\beta$ we have $[x, t_\alpha] = -\beta(t_\alpha)x = -(\beta, \alpha)x$. This is in $I$ if $\beta \in \Phi_1$, and it is $0$ if $\beta \in \Phi_2$. There remain the brackets $[L_\beta, L_\alpha] \subseteq L_{\alpha + \beta}$.

- If $\beta \in \Phi_2$, then $(\alpha + \beta, \alpha) = (\alpha, \alpha) \neq 0$ and $(\alpha + \beta, \beta) = (\beta, \beta) \neq 0$. So $\alpha + \beta$ is not $0$, and it is orthogonal to neither $\Phi_1$ nor $\Phi_2$. So it is not a root, and the bracket is $0$.
- If $\beta \in \Phi_1$ and $\alpha + \beta$ is a root, then it is in the span of $\Phi_1$. So it is in $\Phi_1$, and the bracket is in $I$.
- If $\beta = -\alpha$, then the bracket is in $\mathbb{C}t_\alpha \subseteq H_1$ by @lem:rtsp-root-facts.
- If $\beta \in \Phi_1$ and $\alpha + \beta$ is not a root and not $0$, then the bracket is $0$.

So $I$ is an ideal. It is not $0$, since $\Phi_1$ is not empty. It is not $L$, since it contains no $L_\beta$ with $\beta \in \Phi_2$. So $L$ is not simple.

*An ideal gives a splitting of $\Phi$.* Let $I$ be an ideal of $L$ with $I \neq 0$ and $I \neq L$, and put $J = I^{\perp}$, the orthogonal space for the Killing form. By @lem:kill-split, $J$ is an ideal, $L = I \oplus J$ and $[I, J] = 0$. So also $J \neq 0$ and $J \neq L$. Both ideals are preserved by $\operatorname{ad} h$ for $h \in H$. By part 2 of @prop:rtsp-weight-decomposition, $I$ is the direct sum of $I \cap H$ and the spaces $I \cap L_\alpha$, and the same holds for $J$. We compare the parts of weight $\alpha$ in $L = I \oplus J$ and get $L_\alpha = (I \cap L_\alpha) \oplus (J \cap L_\alpha)$. Since $\dim L_\alpha = 1$, the line $L_\alpha$ lies in $I$ or in $J$, and not in both. Let $\Phi_I$ and $\Phi_J$ be the two sets of roots. Then $\Phi$ is their disjoint union.

*The two sets are orthogonal.* Let $\alpha \in \Phi_I$ and $\beta \in \Phi_J$. The coroot $h_\alpha$ is in $[L_\alpha, L_{-\alpha}] \subseteq I$, since $L_\alpha \subseteq I$ and $I$ is an ideal. So $[h_\alpha, L_\beta] \subseteq [I, J] = 0$. But $h_\alpha$ acts on $L_\beta$ as $\beta(h_\alpha) = \langle\beta, \alpha\rangle$. So $(\beta, \alpha) = 0$.

*The two sets are not empty.* Suppose that $\Phi_I$ is empty. Then $I \subseteq H$, and every $L_\beta$ is in $J$. For $x \in I$ we get $\beta(x)L_\beta = [x, L_\beta] \subseteq [I, J] = 0$ for all $\beta \in \Phi$. The roots span $H^*$, so $x = 0$ and $I = 0$, a contradiction. In the same way $\Phi_J$ is not empty. So $\Phi$ is reducible.
:::

::: lean thm:rsys-simple-irreducible
:::

The ideal of @eq:rsys-ideal contains with $L_\alpha$ also $L_{-\alpha}$ and $h_\alpha$, so it contains the whole algebra $S_\alpha \cong \mathfrak{sl}_2$ of @thm:rtsp-sl2-of-root. In general, the simple ideals of $L$ correspond to the irreducible parts of $\Phi$ (@exr:rsys-simple-irreducible).

::: example ex:rsys-so4-reducible ($\mathfrak{so}_4$ and $\mathfrak{sl}_3$)
The four roots of $\mathfrak{so}_4$ form $A_1 \times A_1$, which is reducible. The two parts give the two ideals isomorphic to $\mathfrak{sl}_2$ of @ex:rtsp-so4. We follow the proof. Let $\Phi_1 = \{\pm(\varepsilon_1 - \varepsilon_2)\}$ and $\Phi_2 = \{\pm(\varepsilon_1 + \varepsilon_2)\}$, and put $a_1 = E_{11} - E_{33}$ and $a_2 = E_{22} - E_{44}$. By @eq:rtsp-classical-coroots the space $H_1$ is spanned by $a_1 - a_2$. With the root vectors of @prop:rtsp-classical-roots, @eq:rsys-ideal gives for $\Phi_1$ and for $\Phi_2$
$$ \begin{aligned} I &= \mathbb{C}(a_1 - a_2) \oplus \mathbb{C}(E_{12} - E_{43}) \oplus \mathbb{C}(E_{21} - E_{34}), \\ J &= \mathbb{C}(a_1 + a_2) \oplus \mathbb{C}(E_{14} - E_{23}) \oplus \mathbb{C}(E_{41} - E_{32}) . \end{aligned} $$
The vectors $\pm2\varepsilon_1$ and $\pm2\varepsilon_2$ are not roots, so the root vectors of $I$ and $J$ commute. Also $\varepsilon_1 + \varepsilon_2$ is $0$ on $a_1 - a_2$, and $\varepsilon_1 - \varepsilon_2$ is $0$ on $a_1 + a_2$. So $[I, J] = 0$. The Killing form is a multiple of $\operatorname{tr}(xy)$, and this is $0$ for $x \in I$ and $y \in J$. Since $L = I \oplus J$, we get $J = I^{\perp}$. From this $I$ the second half of the proof gives back $\Phi_I = \Phi_1$ and $\Phi_J = \Phi_2$.

The root system $A_2$ is irreducible, so $\mathfrak{sl}_3$ is simple.
:::

::: pitfall pit:rsys-orthogonal-roots
Two orthogonal roots do not make a root system reducible. In $B_2$ the simple root $\alpha_1$ is orthogonal to $\alpha_1 + 2\alpha_2$. The chain $\alpha_1$, $\alpha_2$, $\alpha_1 + 2\alpha_2$ connects them.
:::

::: check chk:rsys-irreducible
1. A root system is the orthogonal union of $A_2$ and $B_2$. Find its rank, the number of its roots and the number of its chambers.
2. Can a root system with $10$ roots and rank $2$ exist? Can one with $10$ roots and rank $3$ exist?
3. Let $L$ be semisimple with $\dim H = 1$. Show that $L$ is simple.
:::
