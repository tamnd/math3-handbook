---
title: Tóm tắt
source: content/D3-graph-theory/06-edge-coloring/summary.md
source_hash: "1bfa6bf4"
translator: agent
reviewed_by: ""
---

- Một cách tô màu cạnh của $G$ là một cách tô màu đỉnh của đồ thị đường $L(G)$, nên $\chi'(G) = \chi(L(G))$. Thuật toán tham lam cho $\Delta \le \chi' \le 2\Delta - 1$. Định lý Menger cho cạnh là định lý Menger cho đỉnh trong một đồ thị đường.
- Định lý Kőnig: các đồ thị hai phía có $\chi' = \Delta$. Một đường đi luân phiên hai màu giải phóng một màu, và tính hai phía giữ đường đi tránh xa đầu kia của cạnh.
- Định lý Vizing: các đồ thị đơn có $\chi' \le \Delta + 1$. Bước Misra-Gries tô thêm một cạnh nhờ một quạt, một phép đổi trên đường đi và một phép xoay, và cả thuật toán mất thời gian $O(mn)$.
- Một đồ thị thuộc lớp một nếu $\chi' = \Delta$ và thuộc lớp hai nếu $\chi' = \Delta + 1$. Một đồ thị con quá đầy có cùng bậc lớn nhất buộc đồ thị thuộc lớp hai. Đồ thị Petersen thuộc lớp hai, và nó là snark nhỏ nhất. Quyết định lớp là NP-đầy đủ, ngay cả với các đồ thị bậc ba.
- Các đa đồ thị không có khuyên có $\chi' \le \lfloor 3\Delta/2 \rfloor$, theo Shannon, và $\chi' \le \Delta + \mu$, theo Vizing. Tam giác Shannon cho thấy cận thứ nhất là tốt nhất có thể.
- Định lý Tait: định lý bốn màu đúng khi và chỉ khi mọi đồ thị phẳng đã vẽ bậc ba không có cầu đều có một tô màu Tait. Các màu là các cặp bit khác không, và màu của hai mặt cộng lại thành màu của cạnh nằm giữa chúng.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $L(G)$ | đồ thị đường của đồ thị $G$ | @sec:ecol-line-graphs |
| $\mu(G)$ | bội của đa đồ thị $G$ | @sec:ecol-multigraphs |
