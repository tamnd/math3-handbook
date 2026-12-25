---
title: Tóm tắt
source: content/G1-topology/03-subspaces-products-quotients/summary.md
source_hash: "2da8b5ee"
translator: agent
reviewed_by: ""
---

- Tôpô con trên $A \subseteq X$ có các tập mở $U \cap A$ với $U$ mở trong $X$ (@def:spq-subspace). Các tập đóng của nó là các vết của tập đóng, và bao đóng của $B$ trong $A$ là $\overline{B} \cap A$. Một ánh xạ vào $A$ là liên tục khi nó liên tục vào $X$ (@thm:spq-subspace-universal), và một phép nhúng là một phép đồng phôi lên một không gian con.
- Tôpô tích trên $\prod_i X_i$ là tôpô đầu của các phép chiếu, với các tập mở cơ sở $\prod_i U_i$ ràng buộc hữu hạn tọa độ (@def:spq-product). Một ánh xạ vào một tích là liên tục khi các tọa độ của nó liên tục (@thm:spq-product-universal). Bao đóng của một tích là tích của các bao đóng (@prop:spq-product-closure), và các phép chiếu là ánh xạ mở (@prop:spq-projection-open).
- Tôpô hộp cho phép mọi tích của các tập mở (@def:spq-box). Với các tích vô hạn, nó mịn hơn, và ánh xạ $t \mapsto (t, t, \dots)$ vào $\mathbb{R}^\omega$ không liên tục đối với nó (@prop:spq-box-fails).
- Tôpô thương trên $X/{\sim}$ làm cho một tập các lớp là mở khi hợp của chúng mở (@def:spq-quotient). Một ánh xạ thương là một toàn ánh có tính chất này (@def:spq-quotient-map). Một ánh xạ liên tục hằng trên các lớp thì cảm sinh một ánh xạ trên thương (@thm:spq-quotient-universal). Các toàn ánh liên tục mở hoặc đóng là ánh xạ thương (@prop:spq-closed-surjection).
- Dán hai đầu của $[0, 1]$ cho đường tròn (@prop:spq-circle). Dán các cạnh của một hình vuông cho mặt xuyến, chai Klein, mặt phẳng xạ ảnh và dải Möbius, và co biên của một hình tròn cho mặt cầu.
- Tổng nêm dán hai không gian tại một điểm (@def:spq-wedge), và một không gian dán dán dọc theo một ánh xạ (@def:spq-adjunction). Đường thẳng có hai gốc là một thương của hai đường thẳng trong đó một dãy có hai giới hạn (@prop:spq-two-origins).
- Một nhóm tôpô có phép nhân và phép lấy nghịch đảo liên tục (@def:spq-topological-group). Không gian quỹ đạo của một tác động nhóm là một thương (@def:spq-orbit-space) có ánh xạ thương là ánh xạ mở (@prop:spq-orbit-open). Các ví dụ là $\mathbb{R}/\mathbb{Z} \cong S^1$ (@ex:spq-r-mod-z) và $\mathbb{R}P^n = S^n/\{ \pm 1 \}$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\prod_i X_i$ | tích của các không gian $X_i$ | @sec:spq-products |
| $X/{\sim}$ | thương của $X$ theo quan hệ $\sim$ | @sec:spq-quotients |
| $X/A$ | $X$ với tập con $A$ co về một điểm | @sec:spq-quotients |
| $X \vee Y$ | tổng nêm của $X$ và $Y$ | @sec:spq-gluing |
| $X \sqcup Y$ | hợp rời của $X$ và $Y$ | @sec:spq-gluing |
| $X/G$ | không gian quỹ đạo của một nhóm $G$ tác động lên $X$ | @sec:spq-groups |
| $\mathbb{R}P^n$ | không gian xạ ảnh thực chiều $n$ | @sec:spq-groups |
