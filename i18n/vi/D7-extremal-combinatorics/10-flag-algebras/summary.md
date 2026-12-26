---
title: "Tóm tắt"
source: content/D7-extremal-combinatorics/10-flag-algebras/summary.md
source_hash: "9715d75f"
translator: agent
reviewed_by: ""
---

- Một cờ là một đồ thị có $k$ đỉnh gốc được đánh số, và các đỉnh gốc này sinh ra một kiểu $\sigma$ (@def:flga-flag). Mật độ của cờ là một xác suất ứng với một tập ngẫu nhiên các đỉnh khác (@def:flga-density).
- Quy tắc dây chuyền viết mật độ của một cờ nhỏ bằng các cờ lớn hơn (@lem:flga-chain). Mật độ của một tích là tích của các mật độ, sai khác một sai số cấp $\frac1n$ (@lem:flga-product).
- Các cờ modulo quy tắc dây chuyền tạo thành một đại số $\mathcal{A}^\sigma$ có phần tử đơn vị $1_\sigma$ (@prop:flga-well-defined). Mọi dãy đồ thị có số đỉnh tiến tới vô cùng đều có một dãy con mà giới hạn là một đồng cấu dương (@prop:flga-limit-homomorphism).
- Trung bình $[\![ \cdot ]\!]_\sigma$ là giá trị trung bình theo các đỉnh gốc ngẫu nhiên (@lem:flga-average). Trung bình của một bình phương lớn hơn hoặc bằng 0 trong mọi giới hạn (@thm:flga-cauchy-schwarz).
- Một bình phương chứng minh được $\rho \le \frac12$ khi không có tam giác (@ex:flga-mantel) và $D_0 + D_3 \ge \frac14$ cho mọi giới hạn của các đồ thị (@thm:flga-goodman).
- Các ma trận nửa xác định dương $Q_j$ cho một cận trên: giá trị $v(L)$ lớn nhất, xét trên mọi $L$ có $m$ đỉnh (@thm:flga-certificate). Một chứng chỉ chặt thỏa mãn các phương trình tuyến tính xuất phát từ cách xây dựng tốt nhất (@prop:flga-sharp).
- Một đồ thị không chứa tam giác có $n$ đỉnh có không quá $(n/5)^5$ ngũ giác (@thm:flga-pentagons). Bảy bình phương chứng minh dạng giới hạn (@lem:flga-pentagon-certificate), và các đồ thị thổi phồng cho kết quả với mọi $n$.
- Mật độ tam giác nhỏ nhất ứng với một mật độ cạnh cho trước đạt được ở các đồ thị nhiều phần đầy đủ có một phần nhỏ (@prop:flga-unequal-parts). Cận dưới là định lý Razborov (@thm:flga-razborov), được phát biểu mà không chứng minh.
- Ta có $\frac59 \le \pi(K_4^{(3)})$, và đại số cờ cho các cận trên gần $0.56$. Giá trị chính xác vẫn chưa biết (@sec:flga-hypergraphs).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{G}$ | lớp các đồ thị | @sec:flga-flags |
| $\sigma$, $1_\sigma$ | một kiểu, và cờ nhỏ nhất của kiểu đó | @sec:flga-flags |
| $\mathcal{F}^\sigma_\ell$ | tập các cờ kiểu $\sigma$ cỡ $\ell$ | @sec:flga-flags |
| $e$, $\alpha_i$ | cờ gồm một đỉnh gốc và một đỉnh kề, các cờ cỡ 3 có một đỉnh gốc | @sec:flga-flags |
| $p(F; G)$, $p(F_1, F_2; G)$ | mật độ của một cờ, và của một cặp cờ | @sec:flga-flags |
| $\mathcal{A}^\sigma$ | đại số cờ | @sec:flga-algebra |
| $[\![ f ]\!]_\sigma$ | trung bình của $f$ | @sec:flga-averaging |
| $D_i$, $\rho$ | đồ thị trên 3 đỉnh có $i$ cạnh, mật độ cạnh | @sec:flga-averaging |
| $v(L)$, $B$ | giá trị của một đồ thị trong một chứng chỉ, cận | @sec:flga-semidefinite |
| $L_1, \dots, L_{14}$ | các đồ thị không chứa tam giác trên 5 đỉnh | @sec:flga-pentagons |
