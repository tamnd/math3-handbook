---
title: "Dãy phổ Künneth"
source: content/A10-homological-algebra/09-double-filtered/06-dbcx-kunneth.md
source_hash: "b2e044b6"
translator: agent
reviewed_by: ""
---

## Đồng điều sau một tích tensor

Cho $C$ là một phức các $R$-môđun phải phẳng và $N$ là một $R$-môđun trái. Các nhóm $H_n(C)$ không xác định $H_n(C \otimes_R N)$, nhưng chúng xác định một trang thứ hai.

::: theorem thm:dbcx-kunneth (Dãy phổ Künneth) {lean="none: phát biểu dùng hai dãy phổ của một phức kép, mà Mathlib không có"}
Cho $C$ là một phức các $R$-môđun phải phẳng với $C_q = 0$ với mọi $q < q_0$, và cho $N$ là một $R$-môđun trái. Có một dãy phổ
$$ E^2_{p,q} = \operatorname{Tor}_p^R(H_q(C), N) \Rightarrow H_{p+q}(C \otimes_R N) , $$ {#eq:dbcx-kunneth}
gọi là **dãy phổ Künneth**.
:::

::: proof
Cho $Q \to N$ là một giải thức xạ ảnh, và cho $D_{p,q} = C_q \otimes_R Q_p$, với $d_Q$ theo chiều ngang và $d_C$ theo chiều dọc. Vị trí $(p, q)$ là $0$ với $p < 0$ và với $q < q_0$, nên mọi đường chéo là hữu hạn. Hàm tử $- \otimes_R Q_p$ là khớp, nên cột $p$ có đồng điều $H_q(C) \otimes_R Q_p$. Điều này cho $E^2_{p,q} = \operatorname{Tor}_p^R(H_q(C), N)$ trong dãy thứ nhất.

Hàng $q$ là $C_q \otimes_R Q$. Vì $C_q$ là phẳng, đồng điều của nó là $C_q \otimes_R N$ tại $p = 0$ và $0$ ở các chỗ khác. Vậy dãy thứ hai có một hàng, và giới hạn là $H_n(C \otimes_R N)$.
:::

Nếu mọi $H_q(C)$ là phẳng, thì chỉ còn cột $p = 0$, và $H_n(C \otimes_R N) \cong H_n(C) \otimes_R N$.

*Hai cột.* Cho $N$ có một giải thức xạ ảnh độ dài $1$. Với một miền iđêan chính $R$, điều này đúng với mọi $N$. Khi đó $Q_p = 0$ với $p \geq 2$. Mọi đường chéo là hữu hạn, kể cả khi $C$ không có cận nào. Trang có các cột $p = 0$ và $p = 1$, và $d^2$ đi hai cột sang trái, nên $E^2 = E^\infty$. Như trong @prop:spsq-two-columns, có các dãy khớp
$$ 0 \to H_n(C) \otimes_R N \to H_n(C \otimes_R N) \to \operatorname{Tor}_1^R(H_{n-1}(C), N) \to 0 . $$ {#eq:dbcx-two-columns}
Đây là @thm:exto-kunneth cho một phức $D = N$ ở bậc $0$, và @fig:dbcx-kunneth minh họa nó.

::: figure fig:dbcx-kunneth {fig=a10-dbcx-kunneth width=0.8}
Dãy phổ Künneth trên một miền iđêan chính. Có hai cột, nên không có chỗ cho một vi phân nào. Mỗi đường chéo có hai vị trí, và chúng là hai đầu của dãy khớp cho $H_n(C \otimes_R N)$.
:::

::: example ex:dbcx-kunneth-z4 (Vô hạn vị trí và một giới hạn nhỏ)
Cho $R = \mathbb{Z}/4$, cho $C$ là $R \xrightarrow{2} R$ ở các bậc $1$ và $0$, và $N = \mathbb{Z}/2$. Khi đó $H_0(C) = R/2R$ và $H_1(C) = 2R$ đẳng cấu với $\mathbb{Z}/2$. Theo @ex:exto-tor-z4, trang có $E^2_{p,q} = \mathbb{Z}/2$ với $q = 0, 1$ và mọi $p \geq 0$.

Phức $C \otimes_R N$ là $\mathbb{Z}/2 \xrightarrow{0} \mathbb{Z}/2$. Vậy $H_0$ và $H_1$ có cấp $2$, và mọi $H_n$ khác là $0$. Các vi phân duy nhất có thể có là $d^2\colon E^2_{p,0} \to E^2_{p-2,1}$. Vị trí $(p, 1)$ có bậc toàn phần $p + 1$. Với $p \geq 1$, không gì có thể còn lại ở đó, nên $d^2$ là một đẳng cấu với $p \geq 3$. Ở bậc toàn phần $1$, ta có các vị trí $(1, 0)$ và $(0, 1)$, và vị trí thứ nhất ở lại, vì không vi phân nào gặp nó. Vậy $(0, 1)$ mất đi, và $d^2$ cũng là một đẳng cấu với $p = 2$.
:::

Cận của $C$ là cần thiết. Phức của @eq:chcx-periodic, với $\mathbb{Z}/4$ ở mỗi bậc và $d = 2$, là một phức acyclic các môđun tự do. Vậy mọi $E^2_{p,q}$ là $0$. Nhưng sau khi lấy tích tensor với $\mathbb{Z}/2$, các vi phân là $0$, và đồng điều là $\mathbb{Z}/2$ ở mỗi bậc.

::: check chk:dbcx-kunneth
1. Cho $C$ là một giải thức xạ ảnh của một môđun phải $M$. @eq:dbcx-kunneth nói gì?
2. Trong @ex:dbcx-kunneth-z4, thay $N$ bằng $\mathbb{Z}/4$. Trang là gì?
3. Vì sao một phức acyclic các môđun phẳng là $0$ với $q < q_0$ vẫn acyclic sau $- \otimes_R N$?
:::
