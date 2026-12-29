---
title: "Tóm tắt"
source: content/D13-posets-lattices-matroids/02-linear-extensions/summary.md
source_hash: "2e73890b"
translator: agent
reviewed_by: ""
---

- Một mở rộng tuyến tính của một tập sắp thứ tự hữu hạn $P$ là một danh sách các phần tử của nó trong đó $x < y$ buộc $x$ đứng trước $y$. Số các mở rộng tuyến tính là $e(P)$ (@def:lnx-extension). Với hai phần tử không so sánh được, có một mở rộng tuyến tính đặt $x$ trước $y$ (@prop:lnx-szpilrajn). Do đó $P$ là giao của các mở rộng tuyến tính của nó, và $P$ là một xích khi và chỉ khi $e(P) = 1$ (@cor:lnx-intersection).
- Hai mở rộng tuyến tính khác nhau ở $d$ cặp được nối bằng $d$ phép đổi chỗ hai phần tử kề nhau không so sánh được, và không thể nối bằng ít phép đổi chỗ hơn (@prop:lnx-swaps).
- Phần tử cuối cùng của một mở rộng tuyến tính là tối đại, nên $e(P)$ là tổng của $e(P \setminus \{x\})$ theo các phần tử tối đại $x$ (@prop:lnx-last). Một bảng theo các tập dưới tính $e(P)$ với nhiều nhất $n$ phép cộng cho mỗi tập dưới (@alg:lnx-count). Chẳng hạn, $e(B_3) = 48$ và $e(B_4) = 1680384$.
- Hợp rời nhân tích các số đếm với một hệ số nhị thức, còn tổng thứ tự nhân các số đếm với nhau (@prop:lnx-sums). Tích của một xích hai phần tử với một xích $n$ phần tử có $C_n$ mở rộng tuyến tính (@prop:lnx-catalan).
- Với một rừng, $e(P) = n! / \prod_x \lvert \mathord{\downarrow} x \rvert$ (@thm:lnx-forest). Với mọi tập sắp thứ tự, thương số $F(P)$ này là một cận dưới (@prop:lnx-lower-bound). Hướng của rừng là quan trọng (@pit:lnx-forest-direction).
- Đa thức thứ tự $\Omega(P, m)$ đếm các ánh xạ bảo toàn thứ tự vào $[m]$. Nó bằng $\sum_k c_k \binom{m}{k}$, trong đó $c_k$ đếm các ánh xạ lên $[k]$. Bậc của nó là $n$, và hệ số cao nhất của nó là $e(P)/n!$ (@thm:lnx-order-polynomial).
- Tỉ phần $p(x, y)$ là xác suất để một mở rộng tuyến tính ngẫu nhiên đặt $x$ trước $y$. Một cặp là cân bằng khi tỉ phần của nó nằm trong $[1/3, 2/3]$, và $\delta(P)$ là hằng số cân bằng (@def:lnx-balance). Mỗi chiến lược cần ít nhất $\log_2 e(P)$ câu hỏi với một mở rộng tuyến tính nào đó (@prop:lnx-information).
- Một tập sắp thứ tự không phải là xích có hai phần tử không so sánh được với hai vị trí trung bình cách nhau ít hơn $1$ (@prop:lnx-average-heights).
- Giả thuyết $1/3$-$2/3$ nói rằng $\delta(P) \ge 1/3$ với mỗi tập sắp thứ tự hữu hạn không phải là xích (@rem:lnx-one-third). Định lý Linial chứng minh giả thuyết cho độ rộng $2$: một dãy có các bước giảm dần, mỗi bước nhỏ hơn $1/3$, không thể nhảy qua $[1/3, 2/3]$ (@thm:lnx-width-two).
- Các cận đã được chứng minh cho mọi tập sắp thứ tự là $3/11$ (1984) và $(5 - \sqrt{5})/10$ (1995). Ba bản thảo năm 2026 tuyên bố nhiều hơn, và vào ngày 29 tháng 12 năm 2026 chưa bản thảo nào được bình duyệt (@sec:lnx-known).

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $e(P)$ | số mở rộng tuyến tính của một tập sắp thứ tự hữu hạn $P$ | @sec:lnx-extensions |
| $r_L(x)$ | vị trí của $x$ trong mở rộng tuyến tính $L$ | @sec:lnx-extensions |
| $P + Q$ | hợp rời của hai tập sắp thứ tự, không có quan hệ nào giữa chúng | @sec:lnx-counting |
| $P \oplus Q$ | tổng thứ tự, với toàn bộ $P$ nằm dưới toàn bộ $Q$ | @sec:lnx-counting |
| $\mathord{\downarrow} x$ | tập dưới của $x$, tập các $y$ với $y \le x$ | @sec:lnx-forests |
| $F(P)$ | thương số $n! / \prod_x \lvert \mathord{\downarrow} x \rvert$ | @sec:lnx-forests |
| $[m]$ | xích $1 < 2 < \dots < m$ | @sec:lnx-order-polynomial |
| $\Omega(P, m)$ | đa thức thứ tự, số ánh xạ bảo toàn thứ tự từ $P$ vào $[m]$ | @sec:lnx-order-polynomial |
| $c_k$ | số ánh xạ bảo toàn thứ tự từ $P$ lên $[k]$ | @sec:lnx-order-polynomial |
| $p(x, y)$ | tỉ phần các mở rộng tuyến tính đặt $x$ trước $y$ | @sec:lnx-balance |
| $\delta(P)$ | hằng số cân bằng, giá trị lớn nhất của $\min(p(x, y), p(y, x))$ | @sec:lnx-balance |
| $\overline{r}(x)$ | vị trí trung bình của $x$ trên mọi mở rộng tuyến tính | @sec:lnx-balance |
