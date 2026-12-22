---
title: "Tóm tắt"
source: content/G7-algebraic-varieties/04-dimension-of-varieties/summary.md
source_hash: "ebc44e9d"
translator: agent
reviewed_by: ""
---

- Số chiều của một đa tạp là độ dài của một xích dài nhất gồm các tập con đóng bất khả quy (@def:vdim-dimension). Với một đa tạp bất khả quy nó là bậc siêu việt của trường hàm, và mọi xích không thể làm mịn thêm đều có độ dài này (@thm:vdim-trdeg).
- Các tập con mở khác rỗng của một đa tạp bất khả quy, các đa tạp song hữu tỉ và các bao đóng xạ ảnh có cùng số chiều. Số chiều của tích là tổng các số chiều (@prop:vdim-product), và nón afin có thêm một chiều (@lem:vdim-cone).
- Một cấu xạ hữu hạn là đóng, có các thớ hữu hạn và giữ số chiều của các tập đóng (@prop:vdim-finite). Các thớ hữu hạn không đủ cho một cấu xạ hữu hạn (@pit:vdim-finite-fibres), nhưng trên một đa tạp xạ ảnh thì đủ (@prop:vdim-finite-fibres).
- Mọi đa tạp xạ ảnh có số chiều $r$ có một cấu xạ hữu hạn toàn ánh đến $\mathbb{P}^r$, cho bởi các dạng tuyến tính (@thm:vdim-projection).
- Nếu một phương trình khác $0$ trên một đa tạp bất khả quy có số chiều $r$ thì mỗi thành phần của tập không điểm của nó có số chiều $r - 1$ (@thm:vdim-hypersurface). Với $m$ phương trình mỗi thành phần có số chiều ít nhất là $r - m$ (@cor:vdim-many-equations).
- Trong $\mathbb{A}^n$ và $\mathbb{P}^n$ các thành phần của $X \cap Y$ có số chiều ít nhất là $r + s - n$. Trong $\mathbb{P}^n$ giao khác rỗng nếu $r + s \ge n$ (@thm:vdim-intersection).
- Các thớ của một cấu xạ trội của các đa tạp bất khả quy có số chiều ít nhất là $r - s$, với đẳng thức trên một tập mở khác rỗng (@thm:vdim-fibres). Các ảnh là xây dựng được (@prop:vdim-image).
- Một cấu xạ toàn ánh đóng đến một đa tạp bất khả quy, với các thớ bất khả quy có cùng một số chiều, có nguồn bất khả quy (@thm:vdim-irreducible). Các ma trận có hạng nhiều nhất là $r$ lập thành một đa tạp bất khả quy có đối chiều $(m - r)(n - r)$ (@prop:vdim-determinantal).
- Mọi đa tạp bất khả quy song hữu tỉ với một siêu mặt (@thm:vdim-hypersurface-model).
- Đường bậc ba xoắn là tập không điểm của hai dạng, nhưng iđêan của nó cần ba phần tử sinh (@prop:vdim-twisted-cubic). Trên $\mathbb{F}_q$ một đa tạp có số chiều $r$ và bất khả quy trên $k$ có khoảng $q^r$ điểm (@sec:vdim-computing).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\dim X$ | số chiều của đa tạp $X$, với $\dim \emptyset = -1$ | @sec:vdim-definition |
| $\pi_p$ | phép chiếu từ điểm $p$ | @sec:vdim-finite |
| $M_r$ | đa tạp các ma trận $m \times n$ có hạng nhiều nhất là $r$ | @sec:vdim-irreducible |
