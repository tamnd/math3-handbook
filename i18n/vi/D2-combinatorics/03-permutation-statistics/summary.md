---
title: Tóm tắt
source: content/D2-combinatorics/03-permutation-statistics/summary.md
source_hash: "b3b20186"
translator: agent
reviewed_by: ""
---

- Một thống kê hoán vị gán một số cho mỗi $w \in S_n$. Phân phối của nó được ghi trong đa thức sinh $\sum_w q^{\operatorname{st}(w)}$, và hai thống kê cùng phân phối khi các đa thức của chúng bằng nhau. Số chu trình và số kỷ lục đều cho $q (q + 1) \cdots (q + n - 1)$.
- Một nghịch thế là một cặp vị trí sai thứ tự. Dấu của $w$ là $(-1)^{\operatorname{inv}(w)} = (-1)^{n - \operatorname{cyc}(w)}$, và sắp xếp nổi bọt thực hiện đúng $\operatorname{inv}(w)$ phép đổi chỗ.
- Mã Lehmer là một song ánh từ $S_n$ đến các dãy với $0 \le c_i \le n - i$, với $\operatorname{inv}(w) = \sum_i c_i$. Vậy $\sum_w q^{\operatorname{inv}(w)} = (1)(1 + q) \cdots (1 + q + \dots + q^{n-1})$.
- Một điểm giảm là một vị trí $i$ với $w_i > w_{i+1}$, và chỉ số chính là tổng các điểm giảm. Định lý MacMahon: $\operatorname{maj}$ có cùng đa thức với $\operatorname{inv}$. Một thống kê có đa thức này là thống kê Mahon.
- Song ánh Foata $F$ đưa $\operatorname{maj}$ về $\operatorname{inv}$ từng chữ một và giữ nguyên chữ cuối.
- Số Euler $A(n, k)$ đếm các hoán vị có $k - 1$ điểm giảm. Nó thỏa mãn $A(n, k) = k \, A(n - 1, k) + (n - k + 1) \, A(n - 1, k - 1)$, và các hàng đối xứng.
- Đẳng thức Worpitzky $x^n = \sum_k A(n, k) \binom{x + k - 1}{n}$ phân loại các từ $[n] \to [x]$ theo hoán vị của chúng. Nó cho chuỗi Euler $\sum_m m^n x^m = A_n(x)/(1 - x)^{n+1}$.
- Song ánh cơ bản viết các chu trình của $w$ ở dạng chuẩn và xóa các dấu ngoặc. Nó đưa chu trình về kỷ lục và điểm hụt về điểm giảm, nên $\operatorname{exc}$ cũng có phân phối Euler.
- Một hoán vị tránh $p$ khi không có các phần tử nào của nó tạo thành mẫu $p$. Mỗi mẫu độ dài 3 có $C_n$ hoán vị tránh nó trong $S_n$, và các hoán vị sắp được bằng ngăn xếp là các hoán vị tránh $231$.
- Định lý Marcus-Tardos: với mỗi mẫu $p$ có một hằng số $c_p$ với $|\operatorname{Av}_n(p)| \le c_p^{\,n}$, trong khi $n!$ tăng nhanh hơn mọi lũy thừa như vậy.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{inv}(w)$ | số nghịch thế của một hoán vị $w$ | @sec:pst-inversions |
| $\operatorname{Des}(w)$ | tập điểm giảm của một hoán vị | @sec:pst-major-index |
| $\operatorname{des}(w)$ | số điểm giảm của một hoán vị | @sec:pst-major-index |
| $\operatorname{maj}(w)$ | chỉ số chính của một hoán vị | @sec:pst-major-index |
| $A(n, k)$ | số Euler, số hoán vị của $[n]$ có $k - 1$ điểm giảm | @sec:pst-eulerian |
| $A_n(x)$ | đa thức Euler | @sec:pst-eulerian |
| $\operatorname{exc}(w)$ | số điểm vượt của một hoán vị | @sec:pst-fundamental-bijection |
| $\operatorname{Av}_n(p)$ | tập các hoán vị của $[n]$ tránh $p$ | @sec:pst-patterns |
