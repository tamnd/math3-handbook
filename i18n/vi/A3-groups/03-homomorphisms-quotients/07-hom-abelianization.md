---
title: Hoán tử và abel hóa
source: content/A3-groups/03-homomorphisms-quotients/07-hom-abelianization.md
source_hash: "c57cadd1"
translator: agent
reviewed_by: ""
---

$S_3$ không abel, nhưng nhóm thương $S_3/A_3$ của nó thì abel. $D_4$ không abel, nhưng $D_4/Z$ là nhóm bốn Klein. Chia cho một nhóm con chuẩn tắc đủ lớn sẽ làm cho mọi nhóm trở thành abel. Mục này tìm nhóm con chuẩn tắc nhỏ nhất làm được điều đó.

## Hoán tử

::: definition def:hom-commutator-subgroup (Hoán tử và nhóm con hoán tử)
**Hoán tử** của hai phần tử $a$ và $b$ của một nhóm $G$ là $[a, b] = aba^{-1}b^{-1}$. **Nhóm con hoán tử** $G'$ của $G$ là nhóm con sinh bởi mọi hoán tử. Nhóm thương $G/G'$ là **abel hóa** của $G$.
:::

::: lean def:hom-commutator-subgroup
:::

Hoán tử đo xem $a$ và $b$ cách việc giao hoán bao xa: $ab = [a, b]\,ba$, nên $ab = ba$ khi và chỉ khi $[a, b] = e$. Một nhóm là abel khi và chỉ khi $G' = \{e\}$. Nghịch đảo của một hoán tử là một hoán tử, $[a, b]^{-1} = [b, a]$, nhưng tích của hai hoán tử không nhất thiết là một hoán tử. Đó là lý do $G'$ được định nghĩa là một nhóm con sinh bởi một tập.

::: example ex:hom-commutators (Các nhóm con hoán tử)
1. Trong $S_3$, $[(1\ 2), (1\ 3)] = (1\ 2)(1\ 3)(1\ 2)(1\ 3) = (1\ 3\ 2)(1\ 3\ 2) = (1\ 2\ 3)$. Vậy $S_3'$ chứa $A_3$. Mọi hoán tử đều chẵn, vì $\operatorname{sgn}[a, b] = \operatorname{sgn} a \operatorname{sgn} b \operatorname{sgn} a \operatorname{sgn} b = 1$. Vậy $S_3' = A_3$.
2. Trong $D_n$, $[r, s] = rsr^{-1}s^{-1} = r^2 s s^{-1} = r^2$, theo phép tính $rsr^{-1} = r^2 s$ ở @sec:hom-automorphisms. Vậy $D_n'$ chứa $\langle r^2 \rangle$. @exr:hom-commutator-dn chứng minh rằng $D_n' = \langle r^2 \rangle$. Trong $D_4$ nó là $\{e, r^2\}$.
3. Trong $Q_8$, $[i, j] = iji^{-1}j^{-1} = ij(-i)(-j) = ijij = k^2 = -1$, nên $Q_8' = \{1, -1\}$.
:::

::: proposition prop:hom-abelianization (Nhóm thương abel lớn nhất)
Cho $G$ là một nhóm. Khi đó:

1. $G'$ là một nhóm con chuẩn tắc của $G$, và $G/G'$ là abel;
2. với một nhóm con chuẩn tắc $N$, nhóm thương $G/N$ là abel khi và chỉ khi $G' \subseteq N$;
3. mọi đồng cấu $\varphi$ từ $G$ tới một nhóm abel $A$ đều bằng $\bar\varphi \circ \pi$ với đúng một đồng cấu $\bar\varphi : G/G' \to A$.
:::

::: proof
1. Một liên hợp của một hoán tử là một hoán tử, $g[a, b]g^{-1} = [gag^{-1}, gbg^{-1}]$, vì $c_g$ là một đồng cấu. Vậy $c_g$ đưa một tập sinh của $G'$ vào $G'$, do đó nó đưa $G'$ vào $G'$, và $G'$ chuẩn tắc theo @prop:hom-normal-test. Việc $G/G'$ là abel là trường hợp $N = G'$ của phần 2.
2. Trong $G/N$, $(aN)(bN) = (bN)(aN)$ khi và chỉ khi $abN = baN$, tức là khi $[a, b] = ab(ba)^{-1} \in N$. Vậy $G/N$ là abel khi và chỉ khi $N$ chứa mọi hoán tử, tức là khi $N \supseteq G'$.
3. $\varphi([a, b]) = \varphi(a)\varphi(b)\varphi(a)^{-1}\varphi(b)^{-1} = e$, vì $A$ là abel. Vậy $G' \subseteq \ker \varphi$, và @prop:hom-universal cho $\bar\varphi$.
:::

::: lean prop:hom-abelianization
:::

Vậy $G/G'$ là nhóm thương abel lớn nhất của $G$: mọi nhóm thương abel khác $G/N$ đều là một nhóm thương của nó, theo định lý đẳng cấu thứ ba. Theo phần 3, mọi ánh xạ từ $G$ tới một nhóm abel đều phân tích qua $G/G'$.

## Tâm và hoán tử đặt cạnh nhau

Gói `quotient` tính tâm và nhóm con hoán tử từ một bảng. Các phép thử của gói kiểm tra các cấp sau.

| Nhóm | Cấp | $\lvert Z(G) \rvert$ | $\lvert G' \rvert$ | $G/G'$ |
| --- | --- | --- | --- | --- |
| $S_3$ | 6 | 1 | 3 | cấp 2 |
| $D_4$ | 8 | 2 | 2 | nhóm bốn Klein |
| $Q_8$ | 8 | 2 | 2 | nhóm bốn Klein |
| $D_5$ | 10 | 1 | 5 | cấp 2 |
| $A_4$ | 12 | 1 | 4 | cấp 3 |
| $D_6$ | 12 | 2 | 3 | cấp 4 |
| $S_4$ | 24 | 1 | 12 | cấp 2 |

Trong $A_4$, nhóm con hoán tử là $V$, và $A_4/V$ có cấp 3. Trong $S_4$ nó là $A_4$. Trong cả $D_4$ và $Q_8$, tâm và nhóm con hoán tử là cùng một nhóm con cấp 2, và abel hóa là nhóm bốn Klein. Chương 10 xây dựng tiếp trên nhóm con hoán tử: nó lấy $G'$, rồi $G''$, và cứ thế, và gọi $G$ là giải được khi dây chuyền này đạt tới $\{e\}$.

::: check chk:hom-abelianization
1. Hãy tính $[a, b]$ trong một nhóm abel.
2. Tại sao mọi đồng cấu từ $S_3$ tới một nhóm abel đều đưa $(1\ 2\ 3)$ tới phần tử đơn vị?
3. Hãy tìm mọi đồng cấu từ $Q_8$ tới $\mathbb{Z}/2$, bằng cách dùng abel hóa của nó.
:::
