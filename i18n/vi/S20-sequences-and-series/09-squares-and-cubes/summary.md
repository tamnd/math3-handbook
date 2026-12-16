---
title: Tóm tắt
source: content/S20-sequences-and-series/09-squares-and-cubes/summary.md
source_hash: "7caa09c6"
translator: agent
reviewed_by: ""
---

1. Tổng của $n$ số chính phương đầu tiên là số hình chóp vuông $P_n = 1^2 + 2^2 + \dots + n^2 = \frac{n(n + 1)(2n + 1)}{6}$. Nó đếm các quả bóng của một tháp có $n$ tầng hình vuông.
2. Một bảng gợi ý công thức theo hai cách: các tỉ số $\frac{P_n}{T_n}$ bằng $\frac{2n + 1}{3}$, và các hiệu bậc ba của $(P_n)$ đều bằng 2. Một bảng không phải là một chứng minh.
3. Chứng minh quy nạp kiểm tra công thức: bước quy nạp cộng thêm $(n + 1)^2$ và đặt thừa số chung $n + 1$ ra ngoài. Ba tam giác số được xoay cho $3P_n = (2n + 1)T_n$ và giải thích thừa số $2n + 1$.
4. Tổng thu gọn của $(k + 1)^3 - k^3 = 3k^2 + 3k + 1$ cho $(n + 1)^3 - 1 = 3P_n + 3T_n + n$, và do đó cho công thức mà không cần đoán. Cùng phương pháp đó cho tổng của mọi lũy thừa.
5. Tổng các bình phương nằm giữa hai hình chóp: $\frac{n^3}{3} < P_n < \frac{(n + 1)^3}{3}$.
6. Tổng của $n$ lập phương đầu tiên là bình phương của số tam giác: $1^3 + 2^3 + \dots + n^3 = T_n^2 = \left(\frac{n(n + 1)}{2}\right)^2$. Các số lẻ xếp thành các hàng gồm $1, 2, 3, \dots$ số có tổng các hàng là $1^3, 2^3, 3^3, \dots$, và một hình vuông cạnh $T_n$ được cắt thành các hình chữ L có diện tích $k^3$.
7. Quy tắc $\sum k^3 = \left(\sum k\right)^2$ chỉ đúng với các số $1, 2, \dots, n$. Nó không phải là một quy tắc cho các tổng khác.
8. Với các quy tắc tính tổng, ba công thức cho mọi tổng có số hạng là một đa thức bậc không quá 3. Ví dụ, $\sum_{k=1}^{n} k(k + 1) = \frac{n(n + 1)(n + 2)}{3}$.
9. Số tứ diện $\mathrm{Te}_n = T_1 + \dots + T_n = \frac{n(n + 1)(n + 2)}{6}$ đếm một đống có $n$ tầng tam giác. Một tháp đáy vuông là hai đống tam giác: $P_n = \mathrm{Te}_n + \mathrm{Te}_{n-1}$.
