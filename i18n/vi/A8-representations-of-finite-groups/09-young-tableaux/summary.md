---
title: "Tóm tắt"
source: content/A8-representations-of-finite-groups/09-young-tableaux/summary.md
source_hash: "42d1c794"
translator: agent
reviewed_by: ""
---

- Một bảng Young điền $1, \dots, n$ vào một biểu đồ, và nó là bảng chuẩn khi các hàng và các cột của nó tăng dần. Nhóm hàng $R_t$ giữ cố định tabloid $\{t\}$, và nhóm cột $C_t$ giao với $R_t$ bằng $1$ (@def:ytab-tableau, @def:ytab-standard, @def:ytab-row-column-groups).
- Polytabloid $e_t = \sum_{q \in C_t}\varepsilon(q)\{qt\}$ thỏa $\sigma e_t = e_{\sigma t}$, và môđun Specht $S^\lambda$ là không gian sinh bởi chúng trong $M^\lambda$ (@def:ytab-polytabloid, @lem:ytab-polytabloid-action, @def:ytab-specht).
- Mọi môđun con của $M^\lambda$ hoặc chứa $S^\lambda$ hoặc trực giao với nó. Vậy $S^\lambda$ bất khả quy với đặc trưng $\chi^\lambda$, và có thể viết bằng các ma trận hữu tỉ (@lem:ytab-submodule, @thm:ytab-irreducible, @cor:ytab-rational).
- Các polytabloid của các bảng chuẩn tạo thành một cơ sở của $S^\lambda$, nhờ thứ tự trội của các tabloid và các hệ thức Garnir. Vậy $\chi^\lambda(1) = f^\lambda$, với các ma trận nguyên (@lem:ytab-dominance-tabloids, @prop:ytab-garnir, @thm:ytab-standard-basis, @cor:ytab-dimension).
- Thu hẹp của $\chi^\lambda$ xuống $S_{n - 1}$ là tổng các $\chi^\mu$ với các $\mu$ bị $\lambda$ phủ, và $\sum_\lambda (f^\lambda)^2 = n!$ (@thm:ytab-branching, @prop:ytab-sum-squares).
- $\xi^\mu = \sum_\lambda K_{\lambda\mu}\chi^\lambda$, trong đó số Kostka đếm các cách điền có nội dung $\mu$ mà các hàng tăng không ngặt và các cột tăng ngặt (@def:ytab-kostka, @thm:ytab-young-rule).
- $f^\lambda = n!/\prod h(i, j)$, chứng minh bằng bước đi trên móc (@def:ytab-hook, @thm:ytab-hook-length).
- $\chi^\lambda$ tại một lớp là một tổng có dấu trên các dải biên, và tại một $n$-chu trình nó bằng $(-1)^k$ trên các móc $(n - k, 1^k)$ và bằng $0$ ở những chỗ khác (@def:ytab-border-strip, @thm:ytab-murnaghan-nakayama, @prop:ytab-n-cycle).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $t(i, j)$ | số nằm trong ô $(i, j)$ của một bảng $t$ | @sec:ytab-opening |
| $R_t$, $C_t$ | nhóm hàng và nhóm cột của một bảng $t$ | @sec:ytab-opening |
| $\kappa_t$ | tổng có dấu của nhóm cột của $t$ trong đại số nhóm | @sec:ytab-specht |
| $e_t$ | polytabloid của một bảng $t$ | @sec:ytab-specht |
| $S^\lambda$ | môđun Specht của phân hoạch $\lambda$ | @sec:ytab-specht |
| $K_{\lambda\mu}$ | số Kostka | @sec:ytab-rules |
| $h(i, j)$ | độ dài móc của ô $(i, j)$ | @sec:ytab-hooks |
| $\operatorname{ht}(\gamma)$ | độ cao của một dải biên, bằng số hàng của nó trừ một | @sec:ytab-mn |
