---
title: "Tóm tắt"
source: content/P8-high-dimensional-probability/06-random-matrices/summary.md
source_hash: "370f92d2"
translator: agent
reviewed_by: ""
---

- $P(T, 2\varepsilon) \le N(T, \varepsilon) \le P(T, \varepsilon)$ (@prop:rmn-packing), và mặt cầu đơn vị có một lưới gồm không quá $(1 + 2/\varepsilon)^n$ điểm (@prop:rmn-volume).
- Hai $\varepsilon$-lưới cho $\lVert A \rVert$, sai khác không quá nhân tử $1/(1 - 2\varepsilon)$ (@lem:rmn-net-norm).
- Nếu các phần tử độc lập, dưới Gauss và có kỳ vọng $0$ thì $\lVert A \rVert \le CK(\sqrt m + \sqrt n + t)$ với xác suất ít nhất là $1 - 2e^{-t^2}$ (@thm:rmn-upper).
- Nếu các hàng độc lập, đẳng hướng và dưới Gauss thì $\lvert s_k(A) - \sqrt m \rvert \le CK^2(\sqrt n + t)$ với mọi $k$, với cùng xác suất đó (@thm:rmn-two-sided). Vậy các ma trận có số hàng lớn hơn nhiều so với số cột gần như là phép đẳng cự (@cor:rmn-isometry).
- Cận đuôi của một dạng toàn phương lúc đầu có dạng Gauss, với $\lVert A \rVert_F$, rồi có dạng mũ, với $\lVert A \rVert$ (@thm:rmn-hanson-wright).
- Sin của góc giữa các vectơ riêng thứ $k$ của $S$ và $T$ không vượt quá $2 \lVert S - T \rVert$ chia cho khe (@thm:rmn-davis-kahan). Vectơ riêng thứ hai tìm ra hai nhóm với không quá $C/\mu^2$ lỗi, với xác suất ít nhất là $1 - 2e^{-n}$ (@thm:rmn-communities).
- Với một ma trận Gauss vuông, $\mathbb{P}(s_n(G) \le \varepsilon/\sqrt n) \le C\varepsilon$ (@thm:rmn-smallest).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $s_k(A)$ | các giá trị kỳ dị của $A$, $s_1(A) \ge \cdots \ge s_n(A)$ | @sec:rmn-opening |
| $N(T, d, \varepsilon)$ | số phủ của $T$, với các hình cầu mở có tâm trong $T$ | @sec:rmn-covering |
| $P(T, d, \varepsilon)$ | số xếp của $T$ | @sec:rmn-covering |
| $d_H(u, v)$ | khoảng cách Hamming, tức là số vị trí mà tại đó $u$ và $v$ khác nhau | @sec:rmn-covering |
| $V(n, r)$ | số điểm trong một hình cầu Hamming bán kính $r$ | @sec:rmn-covering |
| $\bar A$ | kỳ vọng của bảng $A$ của một mạng | @sec:rmn-communities |
| $\gamma$ | khoảng cách từ một giá trị riêng đến các giá trị riêng khác | @sec:rmn-communities |
| $G$ | một ma trận vuông có các phần tử độc lập với phân phối $N(0, 1)$ | @sec:rmn-square |
