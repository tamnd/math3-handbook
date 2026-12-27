---
title: "Tóm tắt"
source: content/N23-special-functions-asymptotics-approximation/03-summability/summary.md
source_hash: "510b8245"
translator: agent
reviewed_by: ""
---

- Ma trận $(a_{nk})$ giữ nguyên giới hạn của mọi dãy hội tụ khi và chỉ khi $\sup_n \sum_k |a_{nk}| < \infty$, $a_{nk} \to 0$ với mỗi $k$, và $\sum_k a_{nk} \to 1$ (@thm:smby-silverman-toeplitz).
- Không ma trận chính quy nào lấy được tổng của tất cả các dãy gồm các số không và số một (@thm:smby-steinhaus). Nếu mọi $a_{nk} \ge 0$ thì các giới hạn của các trung bình nằm giữa $\liminf s_k$ và $\limsup s_k$ (@prop:smby-core).
- Các trung bình Cesàro cấp $k > -1$ là $\sigma_n^k = \frac{1}{A_n^k} \sum_j A_{n-j}^k a_j$ với $\sum A_n^k x^n = (1 - x)^{-k-1}$. Cấp lớn hơn lấy được tổng của nhiều chuỗi hơn, với cùng các tổng đó (@thm:smby-cesaro-inclusion), và phương pháp Abel bao hàm mọi cấp (@thm:smby-cesaro-abel). Với số nguyên $k \ge 0$, các số hạng của một chuỗi khả tổng $(C, k)$ là $o(n^k)$ (@prop:smby-cesaro-growth).
- Với mỗi $s \in \mathbb{C}$, tổng Abel của $\sum_{n \ge 1} (-1)^{n-1} n^{-s}$ là $(1 - 2^{1-s}) \, \zeta(s)$ (@thm:smby-abel-eta). Vậy $1 - 2 + 3 - \cdots$ có tổng $\frac14$, và $1 - 8 + 27 - \cdots$ có tổng $-\frac18$.
- Phương pháp Borel lấy tích phân của $e^{-t} \sum \frac{a_n t^n}{n!}$ trên $[0, \infty)$. Phương pháp này chính quy (@thm:smby-borel-regular), và lấy được tổng của $\sum z^n$ khi và chỉ khi $\operatorname{Re} z < 1$ (@prop:smby-borel-geometric).
- Các trung bình Euler $(E, q)$ là chính quy, và lấy được tổng của $\sum z^n$ khi và chỉ khi $|z + q| < 1 + q$ (@prop:smby-euler-geometric). Với $a_k = \int_0^1 x^k w(x) \, dx$ trong đó $w \ge 0$, biến đổi Euler cho $\sum (-1)^k a_k$ từ $n$ số hạng với sai số nằm giữa 0 và $2^{-n} a_0$ (@thm:smby-euler-acceleration).
- Nếu $\varphi$ có biến phân bị chặn, liên tục tại 0 với $\varphi(0) = 1$, và tiến tới 0 ở vô cùng, thì $\sum a_n \varphi(n \varepsilon) \to \sum a_n$ với mỗi chuỗi hội tụ (@thm:smby-cutoff-regular). Abel, Riesz, Lambert và Riemann đã dùng các hàm loại này.
- Một phương pháp Nörlund là chính quy khi và chỉ khi $\frac{p_n}{P_n} \to 0$ (@thm:smby-norlund-regular). Hai phương pháp Nörlund chính quy không bao giờ cho hai tổng khác nhau (@thm:smby-norlund-consistent), nhưng hai ma trận chính quy thì có thể (@ex:smby-two-values).
- Ta có $\sum n \, \eta(\frac nN) = C_\eta N^2 - \frac{1}{12} + O(\frac{1}{N^2})$ với mỗi hàm cắt trơn $\eta$ (@thm:smby-smooth-cutoff). Hằng số này là $\zeta(-1)$. Nó không phải là tổng của $1 + 2 + 3 + \cdots$, vì không phương pháp tuyến tính và ổn định nào lấy được tổng của chuỗi này (@prop:smby-no-sum).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $s_n$ | tổng riêng $a_0 + \dots + a_n$ | @sec:smby-opening |
| $a_{nk}$ | phần tử của một ma trận ở hàng $n$ và cột $k$, cả hai chỉ số đều bắt đầu từ 0 | @sec:smby-matrix |
| $t_n$ | trung bình có chỉ số $n$ của một dãy $(s_k)$ | @sec:smby-matrix |
| $A_n^k$ | số $\frac{(k + 1)_n}{n!}$, trong đó $k$ là một chỉ số trên | @sec:smby-cesaro-order |
| $S_n^k$ | tổng $\sum_{j \le n} A_{n-j}^k a_j$ | @sec:smby-cesaro-order |
| $\sigma_n^k$ | trung bình Cesàro $S_n^k / A_n^k$ cấp $k$ | @sec:smby-cesaro-order |
| $(C, k)$ | phương pháp của các trung bình Cesàro cấp $k$ | @sec:smby-cesaro-order |
| $a(t)$ | hàm nguyên $\sum \frac{a_n t^n}{n!}$ | @sec:smby-borel |
| $(E, q)$ | phương pháp của các trung bình Euler với tham số $q > 0$ | @sec:smby-euler |
| $E_n$ | tổng của $n$ số hạng đầu tiên của biến đổi Euler với $q = 1$ | @sec:smby-euler |
| $\varphi$ | một hàm cắt trên $[0, \infty)$ với $\varphi(0) = 1$ | @sec:smby-kernel |
| $P_n$ | tổng $p_0 + \dots + p_n$ của các trọng số | @sec:smby-norlund |
| $\eta$ | một hàm cắt trơn có giá compact và $\eta(0) = 1$ | @sec:smby-cutoff |
| $C_\eta$ | số $\int_0^\infty x \, \eta(x) \, dx$ | @sec:smby-cutoff |
