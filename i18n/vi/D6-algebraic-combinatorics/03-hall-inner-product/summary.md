---
title: "Tóm tắt"
source: content/D6-algebraic-combinatorics/03-hall-inner-product/summary.md
source_hash: "c9c49eb4"
translator: agent
reviewed_by: ""
---

- Các hệ số của $h_\lambda$ và $p_\lambda$ theo cơ sở $m_\mu$ đếm các bảng và các ánh xạ khớp: $N_{\lambda\mu}$ và $R_{\lambda\mu}$. Ma trận $R$ có dạng tam giác đối với thứ tự trội (@prop:hinn-transition).
- Nhân Cauchy $\prod 1/(1 - x_i y_j)$ bằng $\sum_\lambda h_\lambda(x) m_\lambda(y) = \sum_\lambda p_\lambda(x) p_\lambda(y)/z_\lambda$, và nhân Cauchy đối ngẫu có cùng dạng với $e_\lambda$ và các dấu $\varepsilon_\lambda$ (@thm:hinn-cauchy-kernel).
- Tích trong Hall làm cho $h$ và $m$ là hai cơ sở đối ngẫu (@def:hinn-hall-inner-product). Hai họ là hai cơ sở đối ngẫu khi và chỉ khi chúng khai triển nhân Cauchy (@thm:hinn-dual-bases). Dạng này đối xứng và xác định dương, các $p_\lambda$ trực giao với nhau với các chuẩn $z_\lambda$, và $\omega$ là một phép đẳng cự (@cor:hinn-isometry).
- Một $\mathbb{Z}$-cơ sở trực chuẩn của $\Lambda^n$ là duy nhất, sai khác thứ tự và dấu (@prop:hinn-orthonormal-unique). Các hàm bị quên $f_\lambda = \omega(m_\lambda)$ đối ngẫu với các $e_\lambda$ (@prop:hinn-forgotten).
- Phép đối nhân $f \mapsto f(x, y)$ liên hợp với phép nhân (@thm:hinn-coproduct). Toán tử làm lệch $f^\perp$ liên hợp với phép nhân với $f$. Nó tuân theo các quy tắc của @prop:hinn-skewing, trong đó có $p_k^\perp = k \, \partial/\partial p_k$.
- Số đồ thị $k$-chính quy trên $n$ đỉnh có nhãn bằng $\langle h_k^n, G_{nk} \rangle$, và $G$ là một hàm mũ của các tổng lũy thừa (@thm:hinn-regular-graphs).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $N_{\lambda\mu}$ | số bảng có phần tử trong $\mathbb{N}$, tổng theo hàng $\lambda$ và tổng theo cột $\mu$ | @sec:hinn-transition |
| $R_{\lambda\mu}$ | hệ số của $m_\mu$ trong $p_\lambda$ | @sec:hinn-transition |
| $\mathbb{Z}[\![x, y]\!]$ | các chuỗi hình thức có bậc tùy ý theo hai bộ biến | @sec:hinn-kernel |
| $K$, $L$ | nhân Cauchy và nhân Cauchy đối ngẫu | @sec:hinn-kernel |
| $\langle f, g \rangle$ | tích trong Hall | @sec:hinn-inner-product |
| $f_\lambda$ | hàm đối xứng bị quên $\omega(m_\lambda)$ | @sec:hinn-orthonormal |
| $f(x, y)$ | $f$ theo các biến $x_1, x_2, \dots, y_1, y_2, \dots$ | @sec:hinn-coproduct |
| $f^\perp$ | toán tử làm lệch của $f$ | @sec:hinn-skewing |
| $r_k(n)$ | số đồ thị $k$-chính quy trên $1, \dots, n$ | @sec:hinn-regular-graphs |
| $G$, $G_d$ | tích $\prod_{i < j} (1 + x_i x_j)$ và phần bậc $d$ của nó | @sec:hinn-regular-graphs |
