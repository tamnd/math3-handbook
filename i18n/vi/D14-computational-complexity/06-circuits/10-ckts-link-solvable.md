---
title: "Liên kết: nhóm giải được"
source: content/D14-computational-complexity/06-circuits/10-ckts-link-solvable.md
source_hash: "db859aa9"
translator: agent
reviewed_by: ""
---

Mục này dành cho bạn đọc của A3 Nhóm. Các chương sau không phụ thuộc vào mục này.

## Vì sao là năm điểm {#sec:ckts-link-five-points link=A3}

Cách dựng của Barrington dùng các hoán vị của năm điểm. Bốn điểm có đủ không? Chứng minh cần một tập $X$ các hoán vị, không chứa $e$, trong đó mỗi phần tử $\sigma$ là hoán tử của hai phần tử của $X$. Các 5-chu trình là một tập như vậy.

::: proposition prop:ckts-solvable (Không có tập như vậy trong một nhóm giải được) {lean="none: một lập luận ngắn với dãy dẫn xuất; Mathlib đã có khái niệm nhóm giải được"}
Cho $G$ là một nhóm giải được (@def:solv-solvable). Không có tập khác rỗng $X \subseteq G \setminus \{e\}$ nào sao cho mỗi $\sigma \in X$ có dạng $p \, q \, p^{-1} q^{-1}$ với $p, q \in X$.
:::

::: proof
Cho $G = G^{(0)} \supseteq G^{(1)} \supseteq \cdots$ là dãy dẫn xuất (@def:solv-derived-series). Cho $X$ là một tập trong đó mỗi phần tử là hoán tử của hai phần tử của $X$. Ta chỉ ra $X \subseteq G^{(i)}$ bằng quy nạp theo $i$. Điều này là rõ ràng với $i = 0$. Nếu $X \subseteq G^{(i)}$, thì mỗi $\sigma \in X$ là hoán tử của hai phần tử của $G^{(i)}$, nên thuộc $G^{(i+1)}$. Vì $G$ giải được, ta có $G^{(m)} = \{e\}$ với một số $m$ nào đó (@prop:solv-derived-criterion). Vậy $X \subseteq \{e\}$, và $X$ là rỗng nếu không chứa $e$.
:::

Mọi nhóm hoán vị trên không quá bốn điểm đều giải được (@thm:solv-sn), nên cách dựng này cần năm điểm. Theo chiều ngược lại, $S_5$ không giải được. Dãy dẫn xuất của $S_5$ dừng ở $A_5$, một nhóm đơn (@thm:alt-a5-simple) trong đó mọi phần tử là một tích các hoán tử. A3 nhân các hoán vị từ phải sang trái. Điều này đổi $p \, q \, p^{-1} q^{-1}$ thành hoán tử của $q^{-1}$ và $p^{-1}$, và không thay đổi gì trong lập luận.

Phép liên hợp có một cái bẫy nhỏ. Trong $S_5$, tất cả các 5-chu trình, gồm $24$ hoán vị, liên hợp với nhau (@thm:alt-conjugacy). Trong $A_5$, các 5-chu trình tách thành hai lớp, mỗi lớp có $12$ phần tử (@ex:alt-classes-a5). Vậy không phải lúc nào cũng chọn được hoán vị $\theta$ của @lem:ckts-commutator trong $A_5$. Tuy vậy, mọi hoán vị trong các danh sách vẫn thuộc $A_5$.

Vậy chứng minh này không dùng được với bốn trạng thái. Đây chỉ là một phát biểu về chứng minh: một chương trình rẽ nhánh có bề rộng $4$ còn được dùng cả những hàm không phải là hoán vị.

::: check chk:ckts-link-solvable
1. Nhóm không tầm thường cuối cùng trong dãy dẫn xuất của $S_4$ là nhóm nào? Vì sao không hoán tử nào giúp được ở nhóm đó?
2. Gọi $X$ là tập tất cả các 3-chu trình trong $A_5$. Có phải mỗi 3-chu trình đều là hoán tử của hai 3-chu trình không?
:::
