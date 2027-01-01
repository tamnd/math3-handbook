---
title: "Tiếp theo là gì"
source: content/A11-algebraic-groups/01-affine-group-schemes/09-agsc-next.md
source_hash: "66a5d228"
translator: agent
reviewed_by: ""
---

Từ Chương 2 đến Chương 11, trường $k$ đóng đại số. Khi đó, theo @thm:agsc-points, một nhóm đại số là một lược đồ nhóm đại số trơn, và ta viết $k[G]$ để chỉ $\mathcal{O}(G)$. Một biểu diễn hữu tỉ là một đối môđun, nên một đối môđun con hữu hạn chiều $V \subseteq k[G]$ chứa các phần tử sinh của $k[G]$ (@thm:rphf-finiteness) đặt $G$ vào $\mathrm{GL}(V)$ như một nhóm con đóng (Chương 2). Chương 5 viết một nhóm con đóng như nhóm con ổn định của một đường thẳng nhờ @prop:agsc-stabilizer, và dựng $G/H$ từ đó.

Một số sự kiện về đa tạp cần đến lược đồ nhóm. Với các nhóm con đóng $H, K \subseteq G$ có các iđêan $J_H$ và $J_K$, lược đồ nhóm $H \cap K = V(J_H + J_K)$ có đại số Lie $\operatorname{Lie}(H) \cap \operatorname{Lie}(K)$ trong mọi đặc số, vì một phép suy dẫn vào $k_e$ triệt tiêu $J_H + J_K$ khi và chỉ khi nó triệt tiêu cả hai iđêan. Trong đặc số $0$, lược đồ nhóm này trơn theo @thm:agsc-cartier, nên đó là đa tạp $H \cap K$, và đa tạp này có cùng đại số Lie. Trong đặc số $p$, điều này không đúng: trong $\mathbb{G}_a^2$, đường thẳng $y = 0$ và đường cong $y = x^p$ cắt nhau tại một điểm và có cùng đường tiếp tuyến.

Các lược đồ nhóm không trơn trở lại trong Chương 11, ở đó các hạt nhân Frobenius giải thích tại sao một xoắn Frobenius có vi phân bằng không. Chúng trở lại trong Chương 12, ở đó hai nhóm có thể chỉ trở nên đẳng cấu trên $\overline{k}$. Tập sách này không dựng thương của lược đồ nhóm; xem [@milne2015a, Chapter 7].

::: check chk:agsc-next
1. Tại sao một nhóm đại số của Chương 2 cũng chính là một lược đồ nhóm đại số trơn trên $k = \overline{k}$?
2. Chứng minh của khẳng định rằng đa tạp $H \cap K$ có đại số Lie $\operatorname{Lie}(H) \cap \operatorname{Lie}(K)$ dùng đặc số $0$ ở chỗ nào?
3. Tính các đại số Lie của đường thẳng $y = 0$ và của đường cong $y = x^p$ trong $\mathbb{G}_a^2$, và đại số Lie của giao của chúng như một lược đồ nhóm.
:::
