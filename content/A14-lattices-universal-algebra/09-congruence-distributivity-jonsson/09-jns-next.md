---
title: Where congruence distributivity goes
---

@fig:jns-hierarchy collects the conditions of Chapter 8 and of this chapter. Each arrow is an implication proved in the two chapters. A Pixley term exists exactly when the variety is arithmetical (@thm:jns-pixley). Arithmetical varieties are congruence permutable and congruence distributive, by definition. A majority term is a near-unanimity term, and a near-unanimity term gives distributivity (@prop:jns-nu-cd). Permutability and distributivity each give modularity (@cor:mlc-cp-modular, and each distributive lattice is modular).

::: figure fig:jns-hierarchy {fig=a14-jns-hierarchy width=0.9}
The conditions of Chapters 8 and 9. An arrow from one condition to another means that each variety with the first property has the second. CP, CD and CM stand for congruence permutable, congruence distributive and congruence modular.
:::

None of the one-way arrows reverses. The lattices are congruence distributive and not congruence permutable (@ex:mlc-chain-three). The groups are congruence permutable and not congruence distributive (@ex:jns-groups). A majority term gives near-unanimity terms of each larger arity, but @exr:jns-nu-not-majority shows that arity $4$ does not give arity $3$. The arrows from CP and from CD to CM do not reverse either. The groups are congruence modular and not congruence distributive. The lattices are congruence modular and not congruence permutable.

The arrow from near-unanimity terms to distributivity does not reverse either. Let $\mathbf{2}_\to$ be the implication algebra of @ex:mlc-implication, with $a \to b = a' \vee b$. On $\{0, 1\}$ we have $0 \to a = 1$, $1 \to a = a$, $a \to 1 = 1$, $a \to a = 1$ and $(a \to b) \to b = a \vee b$. Put
$$ t_1 = (z \to (y \to x)) \to x , \qquad t_2 = (x \to y) \to z . $$
In $\mathbf{2}_\to$, $t_1(x, y, x) = 1 \to x = x$ and $t_1(x, x, y) = 1 \to x = x$. A check of the cases $x = 0$ and $x = 1$ gives $t_2(x, y, x) = (x \to y) \to x = x$. Also $t_2(x, x, y) = y$, and $t_1(x, y, y) = (y \to x) \to x = x \vee y = t_2(x, y, y)$. The table gives all values of the three patterns on $\{0, 1\}$.

| $x y$ | $t_1(x, y, x)$ | $t_2(x, y, x)$ | $t_1(x, x, y)$ | $t_2(x, x, y)$ | $t_1(x, y, y)$ | $t_2(x, y, y)$ |
|---|---|---|---|---|---|---|
| $00$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| $01$ | $0$ | $0$ | $0$ | $1$ | $1$ | $1$ |
| $10$ | $1$ | $1$ | $1$ | $0$ | $1$ | $1$ |
| $11$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ |

So $x, t_1, t_2, z$ are Jónsson terms for $\mathbf{2}_\to$ with $n = 3$. By @lem:hsp-identities-preserved they are Jónsson terms for $\mathsf{V}(\mathbf{2}_\to)$, so this variety is congruence distributive by @thm:jns-jonsson-terms.

$\mathsf{V}(\mathbf{2}_\to)$ has no near-unanimity term. Call the variable at the right end of a term its last variable. Each term that is not a variable takes the value $1$ in $\mathbf{2}_\to$ when its last variable is $1$. This follows by induction on terms: for $s \to u$, either $u$ is that variable or $u$ takes the value $1$, and $a \to 1 = 1$. Let $t$ be a near-unanimity term of arity $d + 1 \geq 3$. It is not a variable $x_j$, since $y$ in place $j$ gives the value $y$. Let $x_i$ be its last variable. Put $x_i = 1$ and all the other variables $0$. Then @eq:jns-nu gives the value $0$, but $t$ takes the value $1$.

## Finite bases

A variety $\mathcal{V}$ has a *finitely based* equational theory when some finite set $\Sigma$ of identities has $\operatorname{Mod} \Sigma = \mathcal{V}$. A variety is *finitely generated* when it is $\mathsf{V}(\mathcal{K})$ for a finite set $\mathcal{K}$ of finite algebras. Not every finite algebra has a finitely based equational theory. Burris and Sankappanavar report two examples [@burrissankappanavar1981, Chapter V, §4, p. 227]. Lyndon found one with seven elements in 1954, and Murskiĭ found one with three elements in 1965. Jónsson's lemma is the main tool of the following theorem, which this book states without proof.

> **Baker's theorem.** If $\mathcal{V}$ is a finitely generated congruence distributive variety of a finite language, then $\mathcal{V}$ has a finitely based equational theory [@burrissankappanavar1981, Chapter V, Theorem 4.18, p. 237].

Baker proved the theorem in 1977 [@baker1977]; this book did not open that paper. The proof of Burris and Sankappanavar starts from the remark after @thm:jns-jonsson-lemma. Each finitely subdirectly irreducible member of $\mathcal{V}$ lies in $\mathsf{HSP}_{\mathrm{u}}(\mathcal{K})$, and so in $\mathsf{HS}(\mathcal{K})$. So these members are, up to isomorphism, finitely many finite algebras. By the theorem, $\mathsf{V}(L)$ has a finitely based equational theory for each finite lattice $L$.

## Beyond distributivity

The proof of Jónsson's lemma used distributivity of $\operatorname{Con} B$ in Step 3, and this is the only place where the proof uses it. The theory of congruence modular varieties needs the commutator of congruences, which this book does not treat. Distributivity and modularity are congruence identities: lattice identities that hold in each congruence lattice of the variety. Kearnes and Kiss characterize the varieties that satisfy a nontrivial congruence identity [@kearneskiss2013, Section 1.4, p. 11]. These are the varieties that satisfy an idempotent Mal'cev condition that fails in the variety of semilattices. Their Chapter 8 treats congruence meet and join semidistributivity [@kearneskiss2013, Chapter 8, p. 167].

Chapter 10 turns from varieties to clones. The theorem of Baker and Pixley says that the term operations of $A$ are the operations that preserve the subalgebras of $A^d$. Chapter 10 studies this link between operations and relations for all finite algebras, without a near-unanimity term.

::: check chk:jns-next

1. Use @fig:jns-hierarchy to decide whether a variety with a Pixley term is congruence modular.
2. Give a congruence distributive variety that is not congruence permutable, and a congruence permutable variety that is not congruence distributive.
:::
