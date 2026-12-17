---
title: Tóm tắt
source: content/C3-numerical-linear-algebra/08-sparse-direct/summary.md
source_hash: "c7979a6e"
translator: agent
reviewed_by: ""
---

- Định dạng hàng thưa nén (@def:spm-csr) lưu $\operatorname{nnz}(A)$ giá trị, $\operatorname{nnz}(A)$ chỉ số và $n + 1$ con trỏ. Tích $Ax$ tốn $2 \operatorname{nnz}(A)$ flop (@prop:spm-csr-matvec).
- Việc khử một đỉnh của $G(A)$ (@def:spm-matrix-graph) nối các đỉnh kề của nó. Theo định lý đường đi lấp đầy (@thm:spm-fill-path), $l_{ij} \ne 0$ khi và chỉ khi có một đường đi từ $i$ tới $j$ mà mọi đỉnh trong của nó đều nhỏ hơn $j$. Một cột có $c_j$ phần tử khác không tốn $c_j^{2}$ flop.
- Các hàng của $L$ là các cây con của cây khử (@def:spm-elimination-tree, @thm:spm-etree-rows). Phân tích ký hiệu tốn $O(\operatorname{nnz}(A) + \operatorname{nnz}(L))$ (@prop:spm-symbolic), và cây là một lịch làm việc cho công việc song song.
- Theo thứ tự tự nhiên của lưới, $\operatorname{nnz}(L) = k^{3} + k - 1$ (@prop:spm-band-grid). Nhân tử nằm trong bao (@thm:spm-envelope-fill), và Cuthill-McKee ngược làm cho bao nhỏ.
- Bậc nhỏ nhất không có cận nào được chứng minh, nhưng nó cho ít phần tử khác không nhất trên các lưới của ta (@prop:spm-arrow).
- Chia cắt lồng nhau (@def:spm-nested-dissection) cho $O(k^{2} \log k)$ phần tử khác không và $O(k^{3})$ flop trên lưới (@thm:spm-nested-dissection-grid), và không thứ tự nào làm tốt hơn $c k^{3}$ flop (@thm:spm-hmr-lower). Các tập tách phẳng mở rộng điều này cho mọi đồ thị phẳng (@prop:spm-planar-separator).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{nnz}(A)$ | số phần tử khác không của một ma trận | @sec:spm-storage |
| $G(A)$ | đồ thị của một ma trận có mẫu đối xứng | @sec:spm-graph |
| $\operatorname{parent}(j)$ | cha của cột $j$ trong cây khử | @sec:spm-etree |
| $\operatorname{Env}(A)$ | bao của một ma trận đối xứng | @sec:spm-rcm |
