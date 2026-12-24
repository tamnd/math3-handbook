---
title: Tóm tắt
source: content/D2-combinatorics/07-symbolic-method/summary.md
source_hash: "04de8fd5"
translator: agent
reviewed_by: ""
---

- Một lớp tổ hợp là một tập các đối tượng có kích thước, với hữu hạn đối tượng ở mỗi kích thước. Hàm sinh của nó là tổng các $x^{\lvert \alpha \rvert}$ trên các đối tượng của nó.
- Một phép dựng chấp nhận được biến các dãy đếm của các phần thành dãy đếm của kết quả. Tổng và tích của các lớp trở thành tổng và tích của các chuỗi của chúng.
- Các dãy đối tượng của $\mathcal{B}$, khi không có đối tượng nào cỡ 0, có chuỗi $1/(1 - B(x))$. Các hợp thành của $n$ với các phần thuộc $S$ có chuỗi $1/(1 - \sum_{s \in S} x^s)$, và $n \ge 1$ có $2^{n-1}$ hợp thành.
- Các đa tập có chuỗi $\prod_n (1 - x^n)^{-b_n}$, chính là hàm mũ Pólya $\exp \sum_k B(x^k)/k$. Các hệ số của nó thỏa mãn hệ thức truy hồi $n a_n = \sum_k c_k a_{n-k}$ với $c_k = \sum_{d \mid k} d \, b_d$.
- Các tập gồm các đối tượng khác nhau có chuỗi $\prod_n (1 + x^n)^{b_n}$, và các vòng có chuỗi $\sum_k \frac{\varphi(k)}{k} \log \frac{1}{1 - B(x^k)}$, chuỗi này đếm các vòng cổ.
- Một mô tả đệ quy cho một phương trình của chuỗi, với đúng một nghiệm là chuỗi lũy thừa. Các số Motzkin thỏa mãn $M = 1 + xM + x^2 M^2$, và các số Schröder lớn thỏa mãn $R = 1 + xR + xR^2$.
- Một hàm sinh hai biến ghi lại một tham số bằng một biến thứ hai $u$. Các đạo hàm theo $u$ tại $u = 1$ của nó cho trung bình và phương sai của tham số trên các đối tượng cỡ $n$.
- Các số Narayana $\frac{1}{n} \binom{n}{k} \binom{n}{k-1}$ đếm các cây phẳng có $n$ cạnh và $k$ lá, và các đường Dyck có $k$ đỉnh nhọn.
- Các cây có gốc không gán nhãn thỏa mãn $H(x) = x \prod_n (1 - x^n)^{-h_n}$, như Cayley đã tìm ra, và công thức Otter $F = H - \frac12 (H^2 - H(x^2))$ đếm các cây tự do.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{SEQ}(\mathcal{B})$ | lớp $\operatorname{SEQ}(\mathcal{B})$ các dãy hữu hạn gồm các đối tượng của một lớp $\mathcal{B}$ | @sec:smb-sequence |
| $\operatorname{MSET}(\mathcal{B})$ | lớp $\operatorname{MSET}(\mathcal{B})$ các đa tập hữu hạn gồm các đối tượng của một lớp $\mathcal{B}$ | @sec:smb-multiset |
| $\operatorname{PSET}(\mathcal{B})$ | lớp $\operatorname{PSET}(\mathcal{B})$ các tập hữu hạn gồm các đối tượng của một lớp $\mathcal{B}$ | @sec:smb-multiset |
| $\operatorname{CYC}(\mathcal{B})$ | lớp $\operatorname{CYC}(\mathcal{B})$ các dãy khác rỗng gồm các đối tượng của một lớp $\mathcal{B}$, sai khác một phép quay | @sec:smb-multiset |
