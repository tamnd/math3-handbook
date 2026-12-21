---
title: Tóm tắt
source: content/D4-probabilistic-method/07-exposure-martingales/summary.md
source_hash: "bd990d6d"
translator: agent
reviewed_by: ""
---

- Martingale phơi bày cạnh và martingale phơi bày đỉnh của một hàm $f$ của $G(n, p)$ làm lộ từng cặp hoặc từng đỉnh một. Chúng là martingale Doob, và một hàm $f$ Lipschitz cho các bước có độ lớn không quá 1.
- Bất đẳng thức hiệu bị chặn: nếu đổi tọa độ $k$ làm $f$ thay đổi không quá $c_k$ thì mỗi đuôi của $f - \mathbb{E}f$ tại $t$ không quá $e^{-2t^2/C}$, với $C = \sum_k c_k^2$. Với đồ thị, nó cho các cửa sổ cỡ $\sqrt{N}$ cho hàm Lipschitz theo cạnh và cỡ $\sqrt{n}$ cho hàm Lipschitz theo đỉnh.
- Với $p = n^{-\alpha}$ và $\alpha > 5/6$, whp các tập nhỏ cảm sinh đồ thị tô được bằng 3 màu, và whp $\chi(G(n, p))$ nhận một trong bốn giá trị liên tiếp.
- Số độc lập của $G(n, p)$ cách trung bình của nó trong phạm vi $O(\sqrt{n})$. Với một tập có độ đo ít nhất $\varepsilon$ trong một không gian tích, toàn bộ độ đo trừ một phần $\varepsilon$ nằm trong khoảng cách Hamming $\sqrt{2N \ln(1/\varepsilon)}$ tới tập đó.
- Bất đẳng thức Talagrand: $\mathbb{P}(A) \, \mathbb{P}(d_T(\xi, A) \ge t) \le e^{-t^2/4}$, và cận không chứa $N$. Một hàm có chứng nhận và Lipschitz có các đuôi với thang đo $\sqrt{m}$ quanh trung vị $m$ của nó.
- Dãy con tăng dài nhất của một hoán vị ngẫu nhiên có độ dài $L_n$ thỏa $\mathbb{E} L_n \ge \sqrt{n}$ và có trung vị không quá $3\sqrt{n}$. Với $0 < s \le n^{1/4}$, nó cách trung vị không quá $s n^{1/4}$ với xác suất ít nhất $1 - 4e^{-s^2/16}$. Độ phân tán thật của nó có bậc $n^{1/6}$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $d_H(x, A)$ | khoảng cách Hamming từ một điểm $x$ tới một tập $A$ | @sec:expo-applications |
| $d_T(x, A)$ | khoảng cách lồi từ một điểm $x$ tới một tập $A$ | @sec:expo-talagrand |
| $L_n$ | độ dài của một dãy con tăng dài nhất của một hoán vị ngẫu nhiên của $[n]$ | @sec:expo-lis |
