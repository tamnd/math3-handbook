---
title: "Dấu của một tác động chính quy"
source: content/A15-finite-group-theory/04-transfer/01-tnsf-opening.md
source_hash: "6c10c57f"
translator: agent
reviewed_by: ""
---

Cho $G$ là một nhóm cấp 90. Theo định lý Cauchy (@thm:act-cauchy), nó có một phần tử $x$ cấp 2. Cho $G$ tác động lên chính nó bằng phép nhân bên trái. Đây là một [[regular-action|tác động chính quy]]: nếu $xg = g$ thì $x = 1$. Vậy $x$ di chuyển cả 90 phần tử, và các chu trình của nó là 45 cặp $\{g, xg\}$. Một tích của 45 chuyển vị là một hoán vị lẻ. Do đó phép hợp thành
$$
G \longrightarrow \operatorname{Sym}(G) \xrightarrow{\ \operatorname{sgn}\ } \{1, -1\}
$$ {#eq:tnsf-regular-sign}
là toàn ánh. Hạt nhân của nó là một nhóm con chuẩn tắc cấp 45, và $G$ không phải là nhóm đơn.

## Những phần tử nào là lẻ?

Lập luận trên chỉ dùng một tính chất của 90: nó là hai lần một số lẻ. Ta có thể làm được nhiều hơn một chút.

::: proposition prop:tnsf-regular-sign (Dấu của phép nhân bên trái) {lean="none: một phép tính với các chu trình, không có trong Mathlib dưới dạng một phát biểu"}
Cho $G$ là một nhóm cấp $2^am$ với $a \ge 1$ và $m$ lẻ. Phép nhân bên trái với $x \in G$ là một hoán vị lẻ của $G$ khi và chỉ khi $2^a$ là ước của cấp của $x$. Vậy $G$ có một nhóm con chuẩn tắc chỉ số 2 nếu các 2-nhóm con Sylow của nó là cyclic.
:::

::: proof
Gọi $r$ là cấp của $x$. Các chu trình của phép nhân bên trái với $x$ là các tập $\langle x \rangle g$. Có $|G|/r$ chu trình, và mỗi chu trình có độ dài $r$. Theo @prop:alt-sign-hom, dấu bằng $(-1)^{(r - 1)|G|/r}$. Nếu $r$ lẻ, dấu này bằng 1. Nếu $r$ chẵn, dấu bằng $-1$ đúng khi $|G|/r$ lẻ, tức là khi $2^a$ là ước của $r$.

Nếu một 2-nhóm con Sylow được sinh bởi $x$, thì $x$ có cấp $2^a$ và là lẻ. Hạt nhân của @eq:tnsf-regular-sign có chỉ số 2.
:::

::: example ex:tnsf-order-sixty (Khi dấu không cho biết gì)
Cho $|G| = 60$. Nếu một 2-nhóm con Sylow là cyclic cấp 4, thì $G$ không phải là nhóm đơn. Nếu nó là $V_4$, thì không phần tử nào có cấp chia hết cho 4, và mọi phần tử của $G$ là một hoán vị chẵn của $G$. Dấu là đồng cấu tầm thường. Với $A_5$, điều này không thể khác, vì $A_5$ là nhóm đơn.
:::

Vậy dấu cần một 2-nhóm con Sylow cyclic, và nó không nói gì về các số nguyên tố khác. Ta muốn có một đồng cấu đến một nhóm cyclic cấp 3 hoặc 5 mà tính được dễ như tính dấu.

## Dấu, đọc trong một nhóm con nhỏ

Lấy lại nhóm $G$ cấp 90 với $x$ cấp 2, và cho $H = \{1, x\}$. Các lớp kề trái $tH = \{t, tx\}$ chia $G$ thành 45 cặp khác. Chọn trong mỗi cặp một phần tử, được $t_1, \dots, t_{45}$. Cho $g \in G$. Phần tử $gt_i$ nằm trong một lớp kề $t_{i'}H$ nào đó, nên
$$
gt_i = t_{i'}h_i \qquad \text{với } h_i = 1 \text{ hoặc } h_i = x .
$$ {#eq:tnsf-opening-correction}
Hãy hình dung $t_i$ là phần tử trên của cặp của nó, và $t_ix$ là phần tử dưới. Phép nhân bên trái với $g$ chuyển cặp $i$ đến cặp $i'$. Nếu $h_i = 1$, phần tử trên đi đến phần tử trên. Nếu $h_i = x$, cặp bị lật ngược.

Dấu của hoán vị này trên 90 phần tử là gì? Trước hết hãy di chuyển các cặp mà không lật chúng. Hoán vị này làm cùng một việc trên các phần tử trên và trên các phần tử dưới, nên dấu của nó là một bình phương, và bằng 1. Sau đó hãy lật các cặp $i'$ có $h_i = x$. Mỗi cặp như thế cho một nhân tử $-1$. Vậy dấu của $g$ là $(-1)^k$, trong đó $k$ là số các chỉ số $i$ có $h_i = x$. Nói cách khác,
$$
h_1h_2 \cdots h_{45} = x^k
$$ {#eq:tnsf-opening-product}
bằng 1 nếu $g$ chẵn, và bằng $x$ nếu $g$ lẻ.

Bây giờ số 2 đã biến mất khỏi cách làm này. Với một nhóm con $H$ cấp 5, ta cũng có thể chọn một phần tử đại diện $t_i$ trong mỗi lớp kề, viết $gt_i = t_{i'}h_i$, và nhân các phần tử hiệu chỉnh $h_i$ với nhau. Chưa rõ rằng tích này không phụ thuộc vào cách chọn, hay rằng nó là một đồng cấu theo $g$. Mục tiếp theo chứng minh cả hai điều.

::: check chk:tnsf-opening
1. Những số $n$ nào với $60 < n < 100$ có dạng $2m$ với $m$ lẻ? Những số nào trong đó có thể là cấp của một nhóm đơn?
2. Nhóm $\mathbb{Z}/12$ tác động lên chính nó bằng phép cộng. Những phần tử nào là hoán vị lẻ?
3. Tính tích của các phần tử hiệu chỉnh trong $G = \mathbb{Z}/6$ với $H = \{0, 3\}$ và các phần tử đại diện $0, 1, 2$, cho các phần tử 1 và 2 của $G$.
:::
