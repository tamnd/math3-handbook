---
title: Cây khung trong D3
source: content/A6-modules/04-pid-modules-at-work/08-pidm-link-d3.md
source_hash: "3b239a06"
translator: agent
reviewed_by: ""
---

## Cây khung trong D3 {#sec:pidm-d3-link link=D3}

Mục này nối chương với tập sách về lý thuyết đồ thị, và phần còn lại của cuốn sách không phụ thuộc vào nó. D3, Chương 10 chứng minh [[matrix-tree-theorem|định lý ma trận-cây]] của Kirchhoff (@thm:gmx-matrix-tree): với một đồ thị liên thông $G$ và một đỉnh bất kỳ $v$, định thức $\det L_v$ của ma trận Laplace rút gọn bằng số $\tau(G)$ các cây khung của $G$, tức là các cây nằm trong $G$ chứa mọi đỉnh của nó. Cùng với @thm:pidm-critical-order, điều này cho
$$ |K(G)| = \det L_q = \tau(G) . $$
Vậy nhóm tới hạn là một nhóm có cấp bằng số cây khung, và theo @thm:pidm-recurrent-group, số cấu hình hồi quy của đống cát bằng số cây khung.

Các ví dụ của @sec:pidm-critical khớp với các số đếm của D3. Chu trình $C_n$ có $n$ cây khung, mỗi cây ứng với một cạnh bị bỏ đi, và $K(C_n) \cong \mathbb{Z}/n$ (@prop:pidm-cycle). Đồ thị đầy đủ $K_n$ có $n^{n-2}$ cây khung theo công thức Cayley (@cor:gmx-cayley-third), và $K(K_n) \cong (\mathbb{Z}/n)^{n-2}$ (@prop:pidm-complete). Hình vuông có một đường chéo là $K_4$ bỏ đi một cạnh, và @fig:gmx-cauchy-binet vẽ $8$ cây khung của nó, với các tên khác cho các đỉnh; nhóm tới hạn của nó là $\mathbb{Z}/8$. Các bánh xe của @exr:pidm-compute có $16, 45, 121, 320, \dots$ cây khung.

Hai tập sách nhìn cùng một định thức từ hai phía. D3 khai triển $\det L_v$ bằng công thức Cauchy-Binet (@thm:gmx-cauchy-binet) thành một tổng có một số hạng $1$ cho mỗi cây khung. Chương này rút gọn $L_q$ về dạng chuẩn Smith, và các nhân tử bất biến tách số $\tau(G)$ thành tích các cấp của những nhóm cyclic. Số đếm $\tau(G)$ không xác định được nhóm: chu trình $C_{16}$ và đồ thị đầy đủ $K_4$ đều có $16$ cây khung, nhưng các nhóm tới hạn của chúng là $\mathbb{Z}/16$ và $\mathbb{Z}/4 \oplus \mathbb{Z}/4$.
