---
title: The associated sheaf
---

Chapter 3 built the sheaf of a presheaf by the plus construction, twice. That construction uses the covering sieves of a site. Here we build the sheaf for an operator $j$ on any topos $\mathcal{E}$, in three steps that @fig:lawt-associated shows. First divide $X$ by the closure of its diagonal. Then embed the quotient in a sheaf. Last, take the closure there.

::: figure fig:lawt-associated {fig=f10-lawt-associated width=0.9}
The three steps for the graph $G$ with the vertices $u, v$ and the edges $u \to v$, $u \to v$, $v \to v$, and the operator $\neg\neg$ on graphs. Left: $G$. Middle: the quotient $I$ by the closed diagonal, where the two parallel edges become one. Right: the closure $\mathbf{a} G$ in a sheaf, the complete graph on two vertices with four edges. The program computes the quotient and the sheaf, and it checks the sizes $(2, 3)$, $(2, 2)$ and $(2, 4)$.
:::

Two facts about images in a topos are used below. Let $f = m e$ with $e$ an epi and $m \colon A \rightarrowtail Y$ a mono. If $f$ factors through a subobject $B$ of $Y$, then $e$ factors through $m^{-1}(B)$, so $m^{-1}(B) \rightarrowtail A$ is an epi and a mono, and an isomorphism, since a topos is balanced (@prop:etop-balanced). So $A \le B$, and $m$ is the image of $f$ (@thm:etop-image). Second, images keep density. Let $e \colon X \to Z$, and let $A \le B$ in $\operatorname{Sub}(X)$ with $A$ dense in $B$. Write $e(B)$ for the image of $B \rightarrowtail X \to Z$. Then $B \le \overline{A} \le \overline{e^{-1}(e(A))} = e^{-1}(\overline{e(A)})$, so $e(B) \le \overline{e(A)}$, and $e(A)$ is dense in $e(B)$.

## The construction

Let $\overline{\Delta}_X$ be the closure of the diagonal $\Delta_X \colon X \rightarrowtail X \times X$. It is closed, so its classifying map factors through $\Omega_j$ (@prop:lawt-closed-classifier) as $\delta \colon X \times X \to \Omega_j$. Let $\sigma_X \colon X \to \Omega_j^X$ be the transpose of $\delta$. Let $\sigma_X = i e$ with $e \colon X \to I_X$ an epi and $i$ a mono. Let $\mathbf{a} X$ be the closure of $I_X$ in $\Omega_j^X$, and let $\eta_X \colon X \to \mathbf{a} X$ be $e$ followed by $I_X \rightarrowtail \mathbf{a} X$.

::: theorem thm:lawt-associated-sheaf (The associated sheaf) {lean="none: this chapter has no Lean ties"}
Let $j$ be an operator on a topos $\mathcal{E}$, and let $X$ be an object.

1. $\overline{\Delta}_X$ is an equivalence relation, and it is the kernel pair of $\eta_X$. The object $\mathbf{a} X$ is a $j$-sheaf, and $I_X$ is dense in it.
2. For each $j$-sheaf $F$ and each map $\varphi \colon X \to F$ there is exactly one map $\psi \colon \mathbf{a} X \to F$ with $\psi \eta_X = \varphi$. So $\mathbf{a}$ is a functor and a left adjoint of the inclusion $\mathsf{Sh}_j(\mathcal{E}) \to \mathcal{E}$, and $\eta_F$ is an isomorphism for each sheaf $F$.
3. $\mathbf{a}$ preserves finite limits.
:::

::: proof
We write $(x, y) \in R$ when a map $(x, y) \colon T \to X \times X$ factors through $R$. Subobjects with the same such maps are equal.

*An equivalence relation.* $\Delta_X \le \overline{\Delta}_X$ gives reflexivity. The swap $\tau$ of $X \times X$ has $\tau^{-1}(\Delta_X) = \Delta_X$, so $\tau^{-1}(\overline{\Delta}_X) = \overline{\Delta}_X$ by stability, which is symmetry. In $X^3$ let $D_{kl} = \pi_{kl}^{-1}(\Delta_X)$ for the projections $\pi_{kl}$ to $X \times X$. Then $D_{12} \wedge D_{23} \le D_{13}$, and by stability
$$ \pi_{12}^{-1} (\overline{\Delta}_X) \wedge \pi_{23}^{-1} (\overline{\Delta}_X) = \overline{D_{12} \wedge D_{23}} \le \overline{D_{13}} = \pi_{13}^{-1} (\overline{\Delta}_X) , $$
which is transitivity.

*The kernel pair.* For $x \colon T \to X$, the transpose of $\sigma_X x$ is $\delta (x \times 1)$, which classifies $R_x = (x \times 1)^{-1} (\overline{\Delta}_X)$ in $T \times X$. So $\sigma_X x = \sigma_X y$ exactly when $R_x = R_y$, by item 2 of @prop:lawt-closed-classifier. If $(x, y) \in \overline{\Delta}_X$, then for $(t, z) \colon U \to T \times X$ we have $(x t, y t) \in \overline{\Delta}_X$, so $(x t, z) \in \overline{\Delta}_X$ exactly when $(y t, z) \in \overline{\Delta}_X$. Thus $R_x = R_y$. Conversely, $(1_T, y) \in R_y$ since $(y, y) \in \overline{\Delta}_X$, so $R_x = R_y$ gives $(x, y) \in \overline{\Delta}_X$. So $\overline{\Delta}_X$ is the kernel pair of $\sigma_X$, and so of $e$ and of $\eta_X$, which differ from $\sigma_X$ by monos.

*A sheaf.* $\Omega_j$ is a sheaf, so $\Omega_j^X$ is one (@prop:lawt-sheaf-facts). The closed subobject $\mathbf{a} X$ is a sheaf by the same proposition. The closure of $I_X$ in $\mathbf{a} X$ is $\mathbf{a} X \wedge \overline{I_X} = \mathbf{a} X$, so $I_X$ is dense in $\mathbf{a} X$.

*The universal property.* Let $F$ be a sheaf and $\varphi \colon X \to F$. The two maps $\varphi \pi_1, \varphi \pi_2 \colon \overline{\Delta}_X \to F$ agree on $\Delta_X$, which is dense in $\overline{\Delta}_X$. So they are equal. Each epi in a topos is the coequalizer of its kernel pair (@prop:etop-exactness). So $\varphi = \varphi' e$ for exactly one $\varphi' \colon I_X \to F$. Since $I_X$ is dense in $\mathbf{a} X$, the map $\varphi'$ extends in exactly one way to $\psi \colon \mathbf{a} X \to F$. If also $\psi' \eta_X = \varphi$, then $\psi'$ and $\psi$ agree on $I_X$, since $e$ is an epi, and so $\psi' = \psi$. This universal property makes $\mathbf{a}$ a functor and a left adjoint of the inclusion, with the unit $\eta$.

*A test for $\mathbf{a}$.* Let $F$ be a sheaf, and let $g \colon X \to F$ have the kernel pair $\overline{\Delta}_X$ and a dense image $g = m' e'$. We claim that the map $\psi \colon \mathbf{a} X \to F$ with $\psi \eta_X = g$ is an isomorphism. The epis $e$ and $e'$ have the same kernel pair, and each is its coequalizer, so $e' = \theta e$ for an isomorphism $\theta$. The map $m' \theta \colon I_X \to F$ extends to $\mathbf{a} X \to F$, which is $\psi$ by uniqueness. The map $\theta^{-1}$, followed by $I_X \rightarrowtail \mathbf{a} X$, extends from the dense image of $g$ to $\psi' \colon F \to \mathbf{a} X$. Then $\psi' \psi$ is the identity on the dense $I_X$, and $\mathbf{a} X$ is separated, so $\psi' \psi = 1$. In the same way $\psi \psi' = 1$.

For a sheaf $F$, the identity $g = 1_F$ has the kernel pair $\Delta_F = \overline{\Delta}_F$ (@prop:lawt-separated) and the image $F$. So $\eta_F$ is an isomorphism.

*Finite limits.* The object $1$ is a sheaf, so $\mathbf{a} 1 \cong 1$. Let $X$ and $Y$ be objects, and let $g = \eta_X \times \eta_Y$, a map into the sheaf $\mathbf{a} X \times \mathbf{a} Y$. Read $(X \times Y)^2$ as $X^2 \times Y^2$ with the projections $p$ and $q$. Then $\Delta_{X \times Y} = p^{-1}(\Delta_X) \wedge q^{-1}(\Delta_Y)$, and by stability its closure is $p^{-1}(\overline{\Delta}_X) \wedge q^{-1}(\overline{\Delta}_Y)$, the kernel pair of $g$. The map $e_X \times e_Y = (e_X \times 1)(1 \times e_Y)$ is an epi, since pullbacks of epis are epis (@lem:etop-epi-stable). So the image of $g$ is $I_X \times I_Y$, and by stability its closure is $\overline{I_X} \times \overline{I_Y} = \mathbf{a} X \times \mathbf{a} Y$. The test gives an isomorphism $\psi \colon \mathbf{a}(X \times Y) \to \mathbf{a} X \times \mathbf{a} Y$ with $\psi \eta_{X \times Y} = \eta_X \times \eta_Y$. The map $(\mathbf{a} \pi_1, \mathbf{a} \pi_2)$ has this property too, so by item 2 it is $\psi$.

Let $E \rightarrowtail X$ be the equalizer of $u, v \colon X \to Y$, and let $E' \rightarrowtail \mathbf{a} X$ be the equalizer of $\mathbf{a} u$ and $\mathbf{a} v$, a sheaf. Since $\mathbf{a} u \, \eta_X = \eta_Y u$, the map $\eta_X$ restricts to $g \colon E \to E'$. Its kernel pair is $\overline{\Delta}_X \wedge (E \times E)$. This is the closure of $\Delta_E = \Delta_X \wedge (E \times E)$ in $E \times E$, since $(E \times E) \wedge \overline{\Delta_X \wedge (E \times E)} = (E \times E) \wedge \overline{\Delta}_X$. Next, $\eta_X^{-1}(E')$ is the equalizer of $\eta_Y u$ and $\eta_Y v$, that is, $(u, v)^{-1} (\overline{\Delta}_Y) = \overline{E}$. As $\eta_X$ is $e$ followed by a mono, $e^{-1}(I_X \wedge E') = \overline{E}$, and $I_X \wedge E' = e(\overline{E})$, since $e$ maps the pullback onto $I_X \wedge E'$ (@lem:etop-epi-stable). Images keep density, so $e(E)$ is dense in $I_X \wedge E'$. And $I_X \wedge E'$ is dense in $E'$, since $\overline{I_X \wedge E'} = \mathbf{a} X \wedge \overline{E'} \ge E'$. So the image $e(E)$ of $g$ is dense in $E'$, and the test gives an isomorphism $\mathbf{a} E \cong E'$. Its composite with $E' \rightarrowtail \mathbf{a} X$ is $\mathbf{a}$ of the mono $E \rightarrowtail X$, again by item 2. A functor that keeps $1$, binary products and equalizers keeps finite limits.
:::

The first step is useful by itself. The object $I_X$ is separated, as a subobject of a sheaf, and each map from $X$ to a separated object factors through it. So $X \to I_X$ is the best separated quotient of $X$.

## Two constructions side by side

For presheaves, with $J = J_j$, the closed diagonal is easy to compute. By @thm:lawt-grothendieck, $(x, y) \in \overline{\Delta}_P(c)$ exactly when the sieve $\{ f : x \cdot f = y \cdot f \}$ covers $c$. By @lem:shfs-plus-presheaf, this holds exactly when $x$ and $y$ have the same image in $P^+(c)$. So $I_P$ is the image of $P \to P^+$. Both $\mathbf{a} P$ and $P^{++}$ have the universal property of item 2 (@thm:shfs-sheafification, @prop:lawt-sheaves-presheaves), so they are isomorphic.

::: example ex:lawt-associated-two (The two constructions on two examples)
Take the graph $G$ of @ex:shfs-graphs, with the vertices $u, v$ and the edges $u \to v$, $u \to v$, $v \to v$, and the operator $\neg\neg$, whose topology is generated by $\{s, t\}$. The two edges $u \to v$ have the same ends, so the sieve where they agree is $st$, which covers. They become one edge in $I_G$, which has $2$ vertices and $2$ edges. The closure adds the edges $v \to u$ and $u \to u$, so $\mathbf{a} G$ has $2$ vertices and $4$ edges. The plus construction gets there in one step: $G^+$ has $4$ edges already, and $G^{++} = G^+$.

Now take the discrete space $\{p, q\}$ and the presheaf $P$ with two elements on each open set and identity restrictions, as in @ex:shfs-two-points. On the opens $\varnothing, \{p\}, \{q\}, \{p, q\}$, the plus construction gives the sizes $(1, 2, 2, 2)$ and then $(1, 2, 2, 4)$. The first step here gives $I_P$ with the sizes $(1, 2, 2, 2)$: on $\varnothing$ the empty sieve covers, so all elements become one. The closure gives $(1, 2, 2, 4)$. Here both methods need two steps.
:::

The program computes the first step as the quotient of each $P(c)$ by the closed diagonal, and the second step as the plus construction of the separated quotient. The quotient reads as follows.

```go file=examples/F10/operators/presheaf.go region=quotient
// Quotient returns the first step of the associated sheaf: P divided by the
// closure of its diagonal. The pair (x, y) lies in the closure at c when
// j_c sends the sieve of the arrows f with x·f = y·f to the maximal sieve.
// The second result maps each element to its class.
func (C *Cat) Quotient(j Op, P Presheaf) (Presheaf, [][]int) {
    cls := make([][]int, C.Objects)
    rep := make([][]int, C.Objects)
    for c := range cls {
        cls[c] = make([]int, P.Size[c])
        for x := range cls[c] {
            cls[c][x] = -1
            for k, y := range rep[c] {
                if C.closeDiag(j, P, c, x, y) {
                    cls[c][x] = k
                    break
                }
            }
            if cls[c][x] < 0 {
                cls[c][x] = len(rep[c])
                rep[c] = append(rep[c], x)
            }
        }
    }
    Q := Presheaf{Size: make([]int, C.Objects), Act: make([][]int, C.Arrows())}
    for c := range rep {
        Q.Size[c] = len(rep[c])
    }
    for f := range C.Dom {
        for _, x := range rep[C.Cod[f]] {
            Q.Act[f] = append(Q.Act[f], cls[C.Dom[f]][P.Act[f][x]])
        }
    }
    return Q, cls
}
```

The tests check, for all four graph operators, that the quotient is separated, that the second step is a sheaf, and that its sizes agree with $G^{++}$.

::: check chk:lawt-associated
For the graph $G$ above and the operator $v \vee {-}$, compute $I_G$ and $\mathbf{a} G$. Use the table of @ex:lawt-graph-operators to decide when two vertices or two edges become equal.
:::
