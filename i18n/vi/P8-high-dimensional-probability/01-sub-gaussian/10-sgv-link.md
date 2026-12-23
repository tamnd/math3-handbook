---
title: "Phương sai đại diện của C5"
source: content/P8-high-dimensional-probability/01-sub-gaussian/10-sgv-link.md
source_hash: "de1b02d3"
translator: agent
reviewed_by: ""
---

## Một lớp với hai tham số {#sec:sgv-c5-link link=C5}

C5, Chương 10 dùng [[sub-gaussian-random-variable|các biến dưới Gauss]] cho các phép chiếu ngẫu nhiên. Định nghĩa ở đó là phát biểu (4) với một chữ khác cho hằng số (@def:jll-subgaussian): $X \in \operatorname{subG}(\sigma^2)$ nếu $\mathbb{E}[e^{\lambda X}] \le e^{\sigma^2\lambda^2/2}$ với mọi $\lambda \in \mathbb{R}$. Số $\sigma^2$ là [[variance-proxy|phương sai đại diện]]. Theo @thm:sgv-equivalence với $K^2 = \frac{\sigma^2}{2}$, hai tham số được đổi qua lại như sau:

| từ | sang |
| --- | --- |
| $X \in \operatorname{subG}(\sigma^2)$ | $\lVert X \rVert_{\psi_2} \le \sqrt{8/3}\,\sigma$ |
| $\mathbb{E}[X] = 0$ và $\lVert X \rVert_{\psi_2} \le K$ | $X \in \operatorname{subG}(2K^2)$ |

Các phương sai đại diện của những biến độc lập cộng với nhau mà không có nhân tử nào (@thm:jll-subgaussian-sum), và đó là @eq:sgv-sum-mgf. Chuẩn thỏa mãn bất đẳng thức tam giác mà không cần tính độc lập.
