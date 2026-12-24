---
title: Tóm tắt
source: content/T4-elliptic-curves/05-two-descent/summary.md
source_hash: "dc5326fd"
translator: agent
reviewed_by: ""
---

- Với $y^2 = (x - e_1)(x - e_2)(x - e_3)$ có các $e_i$ nguyên, ánh xạ xuống thang gửi $P$ tới các lớp của $x - e_1$ và $x - e_2$ modulo các bình phương (@def:tdsc-descent-map). Nó là một đồng cấu với hạt nhân $2E(\mathbb{Q})$ (@thm:tdsc-descent-hom).
- Ảnh của nó nằm trong các cặp ước không có ước chính phương của các hiệu giữa các nghiệm (@thm:tdsc-image-finite), và có $2^{r+2}$ phần tử (@thm:tdsc-rank-formula).
- Một cặp $(d_1, d_2)$ được chạm tới đúng khi phủ cấp 2 của nó, một giao của hai mặt bậc hai, có một điểm hữu tỉ (@def:tdsc-covering, @prop:tdsc-covering-point). Việc tìm kiếm tìm ra các điểm (@alg:tdsc-search).
- Một phủ không có điểm thực hoặc không có điểm $p$-adic thì không có điểm hữu tỉ (@def:tdsc-locally-soluble). Các bình phương trong $\mathbb{Q}_p$ đọc được modulo $p$, hoặc modulo 8 khi $p = 2$ (@prop:tdsc-local-test), và @alg:tdsc-grid chạy mọi phép thử.
- Trên $y^2 = x^3 - n^2x$, phép xuống thang cho hạng 0 với $n = 1, 2, 3$ và hạng 1 với $n = 5, 6, 7$ (@prop:tdsc-x3-minus-x, @prop:tdsc-n2-n3, @prop:tdsc-n6, @alg:tdsc-rank).
- Khi có một điểm hữu tỉ cấp 2, phép xuống thang qua đẳng giống bậc 2 dùng các ánh xạ $\alpha$ và $\bar{\alpha}$ của @prop:mord-alpha-hom, công thức chỉ số @prop:mord-index-formula, và các phương trình bậc bốn thay cho các phủ. Nó cho $r = 1$ với $y^2 = x^3 + 3x$ và $r \leq 2$ với $y^2 = x^3 + px$.
- Nhóm Selmer là tập các phủ giải được địa phương (@def:tdsc-selmer). Thương của nó theo ảnh của $\delta$ là Ш$[2]$ (@def:tdsc-sha), và $|S^{(2)}(E/\mathbb{Q})|$ bằng $2^{r+2}$ nhân với cấp của Ш$[2]$ (@thm:tdsc-selmer-sequence). Với $n = 17$, Ш$[2]$ có cấp 4.
- Đường bậc ba của Selmer $3x^3 + 4y^3 + 5z^3 = 0$ có điểm ở mọi nơi theo nghĩa địa phương nhưng không có điểm nào trên $\mathbb{Q}$ (@prop:tdsc-selmer-cubic). Chưa có thuật toán nào được biết là tính được hạng trong trường hợp tổng quát.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\delta(P)$ | ánh xạ xuống thang từ $E(\mathbb{Q})$ tới các cặp lớp số hữu tỉ modulo bình phương, cho một đường cong có ba điểm hữu tỉ cấp 2 | @sec:tdsc-map |
| $C_{d_1, d_2}$ | phủ cấp 2 $C_{d_1, d_2}$ của một đường cong eliptic, một giao của hai mặt bậc hai trong không gian xạ ảnh 3 chiều | @sec:tdsc-candidates |
| $S^{(2)}(E/\mathbb{Q})$ | nhóm 2-Selmer $S^{(2)}(E/\mathbb{Q})$ của một đường cong eliptic, gồm các cặp mà phủ cấp 2 của chúng có điểm trên $\mathbb{R}$ và trên mọi $\mathbb{Q}_p$ | @sec:tdsc-selmer |
