---
title: "Tóm tắt"
source: content/F11-homotopy-type-theory/12-type-theory-and-lean/summary.md
source_hash: "36a6e116"
translator: agent
reviewed_by: ""
---

- Trong Lean, đẳng thức `a = b` là một mệnh đề, và nhân kiểm tra đồng nhất hai chứng minh bất kỳ của một mệnh đề. Vậy với `Eq`, mỗi kiểu của Lean là một tập hợp, và chứng minh là `rfl` (@prop:hlea-sets).
- Một kiểu đồng nhất `Ident` của riêng bạn trong `Type` có cùng khiếm khuyết đó. Một chứng minh của `a = b` có thể được khử vào dữ liệu, và việc này cho một ánh xạ ngược từ `Eq` về `Ident` (@prop:hlea-own-identity).
- Đọc trong Lean, tính đơn trị, $\Omega(S^1) \simeq \mathbb{Z}$ và “các nhóm đẳng cấu bằng nhau theo đúng số cách bằng số đẳng cấu” là sai. Định lý Hedberg và định lý Freudenthal đúng và không nói gì. Tính ngoại diên của hàm và “các thớ co rút được cho một tương đương” đúng và hữu ích (@fig:hlea-status).
- Một kiểu của Lean có tính chất phổ dụng của đường tròn thì có một phần tử. Chứng minh chỉ dùng nửa về tính duy nhất của tính chất đó, cho chính kiểu đó (@prop:hlea-circle-collapse). Phép treo ở mức tập hợp của một kiểu có ít nhất một phần tử thì có một phần tử, và phép treo của một kiểu rỗng có hai phần tử (@prop:hlea-suspension-collapse).
- Mỗi cấu trúc đại số cho bởi các phép toán và các phương trình đi dọc theo một `Equiv`, theo đúng một cách (@prop:hlea-transport). Các phép toán phải được viết ra cho từng cấu trúc. Tính đơn trị chuyển mọi tính chất cùng một lúc.
- Một tập đơn hình có các đơn hình trong mỗi chiều, với các ánh xạ cho mọi $\theta : [m] \to [n]$ bảo toàn thứ tự. Một phức Kan lấp đầy mọi sừng $\Lambda^n_k$ (@def:hlea-simplicial-set). Thần kinh của một phạm trù có các chuỗi $n$ mũi tên làm các $n$-đơn hình của nó (@def:hlea-nerve, @lem:hlea-nerve-edges).
- Thần kinh của một grupoit là một phức Kan, và với $n \ge 2$ mỗi sừng có đúng một phần lấp đầy (@thm:hlea-nerve-kan). Các nghịch đảo chỉ cần cho các sừng ngoài trong các chiều 2 và 3.
- Mathlib có nhóm cơ bản của đường tròn và các nhóm đồng luân của các không gian. Vào tháng 12 năm 2026, ta không tìm thấy trong đó phân thớ Hopf, dãy khớp dài hay định lý Freudenthal (@sec:hlea-classical).
- Một bộ kiểm tra có quy nạp đường có gốc và không có tính không phân biệt chứng minh từ chối hạng thức thông thường cho tiên đề K, vì động cơ của hạng thức đó không phải là một kiểu (@sec:hlea-checker). Việc không có hạng thức nào khác chứng minh K là định lý của Hofmann và Streicher.
- Các tiên đề phân loại các định lý của cuốn sách này. Trong cuốn sách này, mỗi định lý tìm ra một vòng khác $\mathrm{refl}$ đều dùng tính đơn trị (@fig:hlea-volume).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Phi_B$ | ánh xạ $f \mapsto (f(\mathrm{base}), \mathrm{ap}_f(\mathrm{loop}))$ từ $C \to B$ tới các cặp $(b, p)$ với $p : b = b$ | @sec:hlea-collapse |
| $[n]$ | tập có thứ tự $\{0, 1, \ldots, n\}$ | @sec:hlea-groupoids |
| $X_n$, $\theta^*$ | các $n$-đơn hình của một tập đơn hình, và ánh xạ $X_n \to X_m$ của $\theta : [m] \to [n]$ | @sec:hlea-groupoids |
| $d_i$, $s_i$ | mặt bỏ đi đỉnh $i$, và suy biến lặp lại đỉnh đó | @sec:hlea-groupoids |
| $\Lambda^n_k$ | một sừng: các mặt $x_i$ với $i \ne k$ của một $n$-đơn hình, với các mặt chung của chúng bằng nhau | @sec:hlea-groupoids |
| $N(\mathcal{C})$ | thần kinh của phạm trù $\mathcal{C}$ | @sec:hlea-groupoids |
