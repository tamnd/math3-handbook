---
title: Tóm tắt
source: content/S20-sequences-and-series/06-sigma-notation/summary.md
source_hash: "dda049ce"
translator: agent
reviewed_by: ""
---

1. Trong ký hiệu tổng sigma, $\sum_{k=m}^{n} a_k = a_m + a_{m+1} + \dots + a_n$. Chữ $k$ là chỉ số lấy tổng, $m$ là cận dưới và $n$ là cận trên.
2. Chỉ số là một chữ câm: bất kỳ chữ nào không có nghĩa khác trong tổng đều cho cùng một tổng. Chữ thay đổi từ số hạng này sang số hạng khác phải là chỉ số.
3. Để viết một tổng bằng ký hiệu, hãy tìm một quy tắc cho số hạng ở vị trí $k$, rồi tìm vị trí đầu tiên và vị trí cuối cùng.
4. Tổng $\sum_{k=m}^{n} a_k$ có $n - m + 1$ số hạng. Một tổng không có số hạng nào, gọi là tổng rỗng, bằng 0.
5. Một phép dịch chuyển thay $k$ bằng $j + p$ trong số hạng và trừ cả hai cận cho $p$. Một phép đảo ngược thay $k$ bằng $n + 1 - k$. Cả hai đều không làm thay đổi tổng.
6. Tổng có tính tuyến tính: $\sum (c\,a_k + d\,b_k) = c\sum a_k + d\sum b_k$, và $\sum_{k=1}^{n} c = nc$.
7. Một khoảng có thể tách ra: $\sum_{k=p+1}^{n} a_k = \sum_{k=1}^{n} a_k - \sum_{k=1}^{p} a_k$. Tổng thứ hai dừng trước điểm bắt đầu một đơn vị.
8. Không có quy tắc nào cho tích, bình phương hay thương: $\sum a_k b_k$ không bằng $\left(\sum a_k\right)\left(\sum b_k\right)$.
9. Các tổng đã biết là $\sum_{k=1}^{n} k = \frac{n(n + 1)}{2}$, $\sum_{k=1}^{n} (2k - 1) = n^2$ và $\sum_{k=0}^{n-1} r^k = \frac{r^n - 1}{r - 1}$ với $r \ne 1$. Cùng với các quy tắc, chúng cho tổng của mọi số hạng bậc nhất.
10. Một tổng thu gọn thì rút gọn được: $\sum_{k=1}^{n} (b_{k+1} - b_k) = b_{n+1} - b_1$. Chẳng hạn, $\sum_{k=1}^{n} \frac{1}{k(k + 1)} = 1 - \frac{1}{n + 1}$.
11. Tổng và hiệu là hai phép toán ngược nhau. Nếu $F(0) = 0$ và $F(k) - F(k - 1) = a_k$ với mọi $k \ge 1$ thì $\sum_{k=1}^{n} a_k = F(n)$.
