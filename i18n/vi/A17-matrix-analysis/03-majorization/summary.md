---
title: Tóm tắt
source: content/A17-matrix-analysis/03-majorization/summary.md
source_hash: "fc7adf31"
translator: agent
reviewed_by: ""
---

- $x \prec y$ khi $S_k(x) \le S_k(y)$ với mọi $k$ và các tổng toàn bộ bằng nhau. Danh sách đều là danh sách nhỏ nhất trong các danh sách có một tổng toàn bộ cho trước.
- $x \prec y$ khi và chỉ khi các phép biến đổi T $tI + (1 - t)P_{jk}$ đưa $y$ tới $x$, và khi và chỉ khi $x = Dy$ với $D$ ngẫu nhiên kép.
- Định lý Hall cho định lý Birkhoff: các ma trận ngẫu nhiên kép là các tổ hợp lồi của các ma trận hoán vị, và các ma trận hoán vị là các điểm cực biên.
- Định lý Hardy, Littlewood và Pólya: $x \prec y$ khi và chỉ khi $x$ nằm trong bao lồi của các hoán vị của $y$, và khi và chỉ khi $\sum_i \varphi(x_i) \le \sum_i \varphi(y_i)$ với mỗi hàm lồi $\varphi$.
- Một hàm lồi Schur giữ đúng thứ tự. Với một hàm $f$ đối xứng và khả vi, phép kiểm tra là $(x_i - x_j)(\partial_i f - \partial_j f) \ge 0$. Entropy là hàm lõm Schur.
- $x \prec_w y$ khi và chỉ khi $x \le u \prec y$ với một $u$ nào đó, và khi và chỉ khi $\sum_i \varphi(x_i) \le \sum_i \varphi(y_i)$ với mỗi hàm lồi và tăng $\varphi$. Với các danh sách có các phần tử $\ge 0$, $x \prec_{w \log} y$ cho $x \prec_w y$ và $x^p \prec_w y^p$.
- Muirhead: $M_a \le M_b$ trên các danh sách dương khi và chỉ khi $a \prec b$. Bất đẳng thức giữa trung bình cộng và trung bình nhân là trường hợp $(1, \dots, 1) \prec (n, 0, \dots, 0)$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $x^\downarrow$ | các phần tử của $x$ theo thứ tự giảm dần | @sec:majz-opening |
| $x^\uparrow$ | các phần tử của $x$ theo thứ tự tăng dần | @sec:majz-opening |
| $S_k(x)$ | tổng của $k$ phần tử lớn nhất của $x$ | @sec:majz-opening |
| $x \prec y$ | $x$ bị trội bởi $y$ | @sec:majz-order |
| $x \prec_w y$ | $x$ bị trội yếu bởi $y$ | @sec:majz-weak |
| $x \prec_{w \log} y$ | $x$ bị trội yếu theo lôgarit bởi $y$ | @sec:majz-weak |
| $x \prec_{\log} y$ | $x$ bị trội theo lôgarit bởi $y$ | @sec:majz-weak |
