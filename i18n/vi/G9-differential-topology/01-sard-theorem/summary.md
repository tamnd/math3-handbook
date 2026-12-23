---
title: "Tóm tắt"
source: content/G9-differential-topology/01-sard-theorem/summary.md
source_hash: "bf4ea346"
translator: agent
reviewed_by: ""
---

- Nếu $kn \geq m$ và $f$ thay đổi một lượng $o(|x - y|^k)$ trên một tập $A \subseteq \mathbb{R}^m$, đều trên các mảnh bị chặn, thì $f(A) \subseteq \mathbb{R}^n$ có độ đo không (@lem:msrd-cubes).
- Mỗi tập $A$ là hợp của một tập đếm được và của đếm được các mảnh nằm trong các quả cầu $C^1$. Dọc theo các mảnh này, các hàm thuộc lớp $C^k$ triệt tiêu trên $A$ là $o(|x - y|^k)$ (@lem:msrd-flat).
- Các giá trị tới hạn của một ánh xạ thuộc lớp $C^k$ có độ đo không nếu $k \geq \max(m - n + 1, 1)$ (@thm:msrd-morse-sard).
- Bớt đi một đạo hàm thì không đủ: một hàm thuộc lớp $C^1$ trên mặt phẳng có thể có tập các giá trị tới hạn là $[0, 2]$ (@thm:msrd-whitney-example).
- Các giá trị chính quy chung của đếm được các ánh xạ trơn là trù mật. Đối với một ánh xạ riêng, chúng tạo thành một tập mở (@cor:msrd-dense).
- Nếu $c$ là giá trị chính quy của $f$ và của $\partial f$ thì $f^{-1}(c)$ là một đa tạp có biên là $f^{-1}(c) \cap \partial X$ (@thm:msrd-preimage-boundary). Tập $f \leq c$ cũng là một đa tạp có biên khi $c$ là một giá trị chính quy của một hàm (@prop:msrd-sublevel).
- Mỗi đa tạp $n$ chiều là một đa tạp con đóng của $\mathbb{R}^{2n+1}$ (@thm:msrd-whitney).
- Một lưới cho một tập chứa mọi giá trị tới hạn, và độ dài của tập này tiến tới $0$ (@sec:msrd-computing).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $K$ | tập Cantor một phần ba giữa | @sec:msrd-opening |
| $C$, $\ell_n$, $s_n$ | tập Cantor có các khoảng hở co chậm, các độ dài và các độ dốc của nó | @sec:msrd-sharp |
| $g$ | hàm thuộc lớp $C^1$ với $g(C) = K$ và $g' = 0$ trên $C$ | @sec:msrd-sharp |
| $\partial f$ | thu hẹp của $f$ lên $\partial X$ | @sec:msrd-boundary |
| $M_c$ | tập mức dưới $f \leq c$ | @sec:msrd-boundary |
| $\pi_a$ | phép chiếu của $\mathbb{R}^N$ theo hướng $a$ | @sec:msrd-whitney |
