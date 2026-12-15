---
title: Tóm tắt
source: content/D2-combinatorics/02-lgv/summary.md
source_hash: "1ea65a18"
translator: agent
reviewed_by: ""
---

- Trong một đồ thị có hướng hữu hạn không có chu trình với các trọng số trên các cạnh, $m(u, v)$ là tổng trọng số của các đường đi từ $u$ tới $v$. Với các nguồn $a_i$ và các đích $b_j$, ma trận đường đi là $M = \bigl(m(a_i, b_j)\bigr)$.
- Một lượt duyệt qua các đỉnh theo một thứ tự tô pô tính được $m(a, v)$ với mọi $v$. Phép khử không phân số tính $\det M$ trên các số nguyên với các phép chia chính xác.
- Một họ đường đi là một hoán vị $\sigma$ cùng với một đường đi từ mỗi $a_i$ tới $b_{\sigma(i)}$. Dấu của nó là $\operatorname{sgn} \sigma$, và $\det M$ là tổng có dấu của mọi họ đường đi.
- Bổ đề Lindström-Gessel-Viennot: $\det M$ là tổng có dấu của các họ đường đi không giao nhau. Phép tráo đuôi tại điểm gặp đầu tiên là một phép đối hợp đổi dấu trên các họ còn lại.
- Với các đường đi trên lưới có các nguồn và các đích ở thứ tự đông nam, hai đường đi buộc phải cắt nhau thì phải gặp nhau. Vậy chỉ $\sigma = \mathrm{id}$ còn lại, và $\det M$ đếm các họ không gặp nhau.
- Với hai đường đi, điều này cho $\binom{n}{k}^2 - \binom{n}{k-1}\binom{n}{k+1}$ như một số đếm các cặp, nên các hàng của tam giác Pascal là lõm lôgarit.
- Các phân hoạch phẳng trong một hộp $a \times b \times c$, các cách lát hình thoi của lục giác $H(a, b, c)$ và các họ $a$ đường đi không gặp nhau là ba bức tranh của cùng một đối tượng. Số của chúng là $\det\bigl(\binom{b+c}{b-i+j}\bigr)$, và công thức của MacMahon cho nó dưới dạng một tích.
- Các định thức Hankel $\det(C_{i+j})$ và $\det(C_{i+j+1})$ của các số Catalan bằng 1, vì họ đường Dyck không gặp nhau duy nhất là họ các hình lều. Điều tương tự đúng với các số Motzkin với độ dịch 0.
- Các bảng Young nửa chuẩn có hình dạng $\lambda$ với các phần tử nhiều nhất là $n$ là các họ đường đi không gặp nhau, mỗi đường cho một hàng. Số của chúng là $\det\bigl(\binom{\lambda_j - j + i + n - 1}{n - 1}\bigr)$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{PP}(a, b, c)$ | số phân hoạch phẳng trong một hộp | @sec:lgv-plane-partitions |
