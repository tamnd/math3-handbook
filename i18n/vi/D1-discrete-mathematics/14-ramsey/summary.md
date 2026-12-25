---
title: Tóm tắt
source: content/D1-discrete-mathematics/14-ramsey/summary.md
source_hash: "6208151d"
translator: agent
reviewed_by: ""
---

- Một cách tô màu các cạnh của $K_n$ bằng $r$ màu là một hàm bất kỳ từ các cạnh vào $\{1, \dots, r\}$, không có điều kiện nào tại các đỉnh. Một tập đỉnh là đơn sắc nếu mọi cạnh bên trong nó cùng một màu (@def:monochromatic).
- Mọi cách tô màu các cạnh của $K_6$ bằng hai màu đều có một tam giác đơn sắc, và ngũ giác cùng ngôi sao năm cánh cho thấy $K_5$ là chưa đủ (@thm:r33, @ex:ram-k5).
- Số Ramsey $R(s, t)$ là số $n$ nhỏ nhất sao cho mọi cách tô màu đỏ và xanh của $K_n$ đều có một $K_s$ đỏ hoặc một $K_t$ xanh (@def:ramsey-number). Theo ngôn ngữ đồ thị: một clique cỡ $s$ hoặc một tập độc lập cỡ $t$.
- Phép tách tại một đỉnh (@lem:ram-split) chứng minh rằng các số này tồn tại (@thm:ramsey-finite) và cho $R(s, t) \le R(s - 1, t) + R(s, t - 1)$ và $R(s, t) \le \binom{s + t - 2}{s - 1}$, nên $R(k, k) < 4^{k-1}$ (@thm:ramsey-upper-bound).
- Các giá trị chính xác rất hiếm: $R(3, 3) = 6$, $R(3, 4) = 9$, $R(4, 4) = 18$, $R(4, 5) = 25$, và $43 \le R(5, 5) \le 46$ (@fig:ramsey-table).
- Gộp hai màu thành một chứng minh định lý Ramsey cho $r$ màu (@thm:ram-multicolor). Với tam giác, $R(3, 3, 3) = 17$ (@prop:ram-r333).
- Đếm các cách tô màu chứng minh $R(k, k) > 2^{k/2}$ mà không cần xây dựng: phần lớn các cách tô màu của $K_n$ là tốt khi $n \le 2^{k/2}$ (@thm:erdos-lower-bound).
- Định lý Schur: mọi cách tô màu $\{1, \dots, R_r(3) - 1\}$ bằng $r$ màu đều có $x$, $y$ và $x + y$ cùng một màu. Chứng minh tô cạnh $\{i, j\}$ bằng màu của $|i - j|$ (@thm:schur).
- Mọi cách tô màu các cặp của $\mathbb{N}$ bằng hai màu đều có một tập vô hạn đơn sắc (@prop:ramsey-infinite-pairs). Chứng minh dùng nguyên lý chuồng bồ câu vô hạn hai lần.
- Định lý van der Waerden cho các cấp số cộng đơn sắc trong mọi cách tô màu của một đoạn đủ dài (@thm:van-der-waerden).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $R(s, t)$ | số Ramsey $R(s, t)$, số $n$ nhỏ nhất sao cho mọi cách tô màu các cạnh của $K_n$ bằng đỏ và xanh đều có một $K_s$ đỏ hoặc một $K_t$ xanh | @sec:ramsey-numbers |
