---
title: "Khoảng cách bị chặn giữa các số nguyên tố"
source: content/T3-analytic-number-theory/11-bombieri-vinogradov/10-anbv-link-t9.md
source_hash: "fef37526"
translator: agent
reviewed_by: ""
---

Mục này nhìn trước tới tập T9 (Phương pháp sàng), một tập đã có trong kế hoạch. Các chương sau không cần mục này.

## Từ một mức đến một cặp số nguyên tố {#sec:anbv-t9-link}

Lấy $n + h_1, \dots, n + h_k$ với các số nguyên $h_i$ cố định. Ta muốn có vô hạn $n$ sao cho hai trong các số này là số nguyên tố. Hãy chọn các trọng số $w(n) \ge 0$ và so sánh hai tổng trên $x < n \le 2x$:
$$ S_1 = \sum_n w(n) , \qquad S_2 = \sum_n w(n) \, \# \{ i : n + h_i \text{ là số nguyên tố} \} . $$
Nếu $S_2 > S_1$, thì có một $n$ cho ít nhất hai số nguyên tố trong $k$ số đó.

Các trọng số là những bình phương, $w(n) = \big( \sum \lambda_d \big)^2$, như trong sàng Selberg. Ở đây $d \le D$ chạy trên các ước của $(n + h_1) \cdots (n + h_k)$. Phép bình phương dẫn tới các môđun cho tới $D^2$. Trong $S_2$, ta đếm các số nguyên tố trong các lớp modulo những số này, và các sai số được cộng lại với những trọng số như $\tau(q)^k$. Vậy @cor:anbv-weighted là công cụ, và nó cho phép $D^2 = x^{1/2 - \varepsilon}$. Một mức lớn hơn cho phép một $D$ lớn hơn, và điều này làm cho thương $\frac{S_2}{S_1}$ lớn hơn.

Với các trọng số của Goldston, Pintz và Yıldırım, thương này vượt qua 1 khi $k$ lớn, nếu mức lớn hơn $\frac12$. Với các trọng số của Maynard, nó tăng không bị chặn khi $k$ tăng, với mỗi mức cố định. T9 trình bày cả hai.
