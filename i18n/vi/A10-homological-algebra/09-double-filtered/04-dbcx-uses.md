---
title: "Các bổ đề trở nên ngắn"
source: content/A10-homological-algebra/09-double-filtered/04-dbcx-uses.md
source_hash: "b4f3a206"
translator: agent
reviewed_by: ""
---

## Các hàng khớp và các cột khớp

::: corollary cor:dbcx-exact (Các đường khớp trong một nửa mặt phẳng) {lean="none: phát biểu dùng hai dãy phổ của một phức kép, mà Mathlib không có"}
Cho $C$ là một phức kép.

1. Nếu $C^{p,q} = 0$ với mọi $q < q_0$ và mọi cột là khớp, thì $\operatorname{Tot}^{\oplus}(C)$ là acyclic.
2. Nếu $C^{p,q} = 0$ với mọi $p < p_0$ và mọi hàng là khớp, thì $\operatorname{Tot}^{\oplus}(C)$ là acyclic.
3. Nếu mọi đường chéo là hữu hạn và mọi hàng hoặc mọi cột là khớp, thì $\operatorname{Tot}(C)$ là acyclic.
:::

::: proof
Trong mỗi trường hợp, một trong hai dãy hội tụ và có $E_1 = 0$. Vậy $E_\infty = 0$, và giới hạn là $0$.
:::

Kết quả này chứa @thm:chcx-acyclic-rows, vốn cần cả hai cận. Nếu một cấu xạ $C \to C'$ là một tựa đẳng cấu trên mỗi cột, thì nó là một đẳng cấu trên ${}^{I}E_1$. Vậy nó là một tựa đẳng cấu trên $\operatorname{Tot}^{\oplus}$ nếu cả hai phức là $0$ với $q < q_0$, theo @prop:dbcx-comparison.

*Bổ đề năm.* Trong biểu đồ của @thm:chcx-five, cho $a_2$ và $a_4$ là các đẳng cấu, $a_1$ là toàn cấu và $a_5$ là đơn cấu. Đọc nó như một phức kép với các $A_i$ trong hàng $0$, các $B_i$ trong hàng $1$ và $d_{II} = a_i$ trong cột $i$. Các hàng khớp tại các cột $2$, $3$ và $4$. Vậy ${}^{II}E_1$ chỉ khác không trong các cột $1$ và $5$ của lưới, ở các bậc toàn phần $1$, $2$, $5$ và $6$. Do đó $H^3(\operatorname{Tot}) = H^4(\operatorname{Tot}) = 0$.

Dãy thứ nhất có $\ker a_i$ tại $(i, 0)$ và $\operatorname{coker} a_i$ tại $(i, 1)$, và chỉ $\ker a_1$, $\ker a_3$, $\operatorname{coker} a_3$ và $\operatorname{coker} a_5$ có thể khác không (@fig:dbcx-five). Một vi phân gặp $\ker a_3$ tại $(3, 0)$ đến từ $(1, 1)$, nơi $\operatorname{coker} a_1 = 0$. Một vi phân gặp $\operatorname{coker} a_3$ tại $(3, 1)$ đi đến $(5, 0)$, nơi $\ker a_5 = 0$. Vậy cả hai ở lại đến $E_\infty$, ở các bậc toàn phần $3$ và $4$. Chúng là $0$, và $a_3$ là một đẳng cấu.

::: figure fig:dbcx-five {fig=a10-dbcx-five width=0.95}
Bổ đề năm trên hai hàng. Các hạt nhân ở hàng $0$ và các đối hạt nhân ở hàng $1$. Các vị trí được tô là $0$ theo giả thiết. Hai $d_2$ có thể có tại cột $3$ bắt đầu hoặc kết thúc tại một vị trí là $0$.
:::

*Tính cân bằng của $\operatorname{Tor}$.* Cho $P \to M$ và $Q \to N$ là các giải thức phẳng, và cho $C_{p,q} = P_p \otimes_R Q_q$. Cột $p$ có đồng điều $P_p \otimes_R N$ trong hàng $0$ và $0$ ở các chỗ khác, vì $P_p$ là phẳng. Vậy dãy thứ nhất có đúng một hàng $E^2_{p,0} = H_p(P \otimes_R N)$. Theo tính đối xứng, dãy thứ hai có đúng một hàng $H_p(M \otimes_R Q)$. Cả hai là $H_p(\operatorname{Tot}(C))$. Đây là @thm:exto-tor-balance.

## Một giải thức ở mỗi bậc

Ta thường thay mỗi số hạng của một phức bằng một giải thức. Việc này không thay đổi đối đồng điều.

::: proposition prop:dbcx-resolution-each (Các giải thức ở mỗi bậc) {lean="none: phát biểu dùng hai dãy phổ của một phức kép, mà Mathlib không có"}
Cho $M$ là một phức, $C$ là một phức kép, và đọc $M$ như một phức kép chỉ có hàng $0$.

1. Cho $C^{p,q} = 0$ với $q < 0$, và cho $\eta\colon M \to C$ là một cấu xạ của các phức kép sao cho $0 \to M^p \to C^{p,0} \to C^{p,1} \to \cdots$ là khớp với mỗi $p$. Khi đó $\eta\colon M \to \operatorname{Tot}^{\oplus}(C)$ là một tựa đẳng cấu.
2. Cho $C^{p,q} = 0$ với $q > 0$, cho $M$ và các hàng của $C$ bị chặn trên bởi cùng một $p_0$, và cho $\varepsilon\colon C \to M$ là một cấu xạ của các phức kép sao cho $\cdots \to C^{p,-1} \to C^{p,0} \to M^p \to 0$ là khớp với mỗi $p$. Khi đó $\varepsilon\colon \operatorname{Tot}^{\oplus}(C) \to M$ là một tựa đẳng cấu.
:::

@exr:dbcx-resolution-each yêu cầu chứng minh. Trong cả hai trường hợp, ${}^{I}E_1$ chỉ có hàng $0$, và hàng này là $M$. Trong phần 1, phức $M$ có thể không bị chặn. Trong phần 2, ta cần cận đó (phần b của bài tập).

::: example ex:dbcx-res-each (Một phức trên các số nguyên)
Cho $M$ là $\mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4$ ở các bậc $0$ và $1$. Mỗi số hạng có giải thức $\mathbb{Z} \xrightarrow{4} \mathbb{Z}$ trong các hàng $-1$ và $0$. Với $d_I = 2$ trong cả hai hàng, ta được một phức kép $C$, và $\operatorname{Tot}(C)$ là
$$ \mathbb{Z} \xrightarrow{\ (4,\, 2)\ } \mathbb{Z}^2 \xrightarrow{\ (u, v) \mapsto 2u - 4v\ } \mathbb{Z} $$
ở các bậc $-1$, $0$ và $1$, với $u \in C^{0,0}$ và $v \in C^{1,-1}$. Hạt nhân của ánh xạ thứ hai được sinh bởi $(2, 1)$. Vậy $H^0 = \mathbb{Z}/2$ và $H^1 = \mathbb{Z}/2$, và đây là đối đồng điều của $M$.
:::

::: check chk:dbcx-uses
1. Trong bổ đề năm, cho $a_1$ không còn là toàn cấu. Kết luận nào vẫn đúng?
2. Vì sao không phần nào của @cor:dbcx-exact áp dụng được cho phức kép của @exr:chcx-two-totals?
3. Cho mọi hàng của một phức kép ở góc phần tư thứ nhất là khớp trừ tại $p = 0$. $H^n(\operatorname{Tot}(C))$ là gì?
:::
