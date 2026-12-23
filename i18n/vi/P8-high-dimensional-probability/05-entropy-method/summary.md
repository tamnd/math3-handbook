---
title: "Tóm tắt"
source: content/P8-high-dimensional-probability/05-entropy-method/summary.md
source_hash: "586c0810"
translator: agent
reviewed_by: ""
---

- Một hàm của các biến độc lập thỏa mãn $\operatorname{Var} Z \le \sum \mathbb{E} \operatorname{Var}^{(i)} Z$ (@thm:lsi-efron-stein). Trong không gian Gauss, bất đẳng thức này trở thành $\operatorname{Var} f(g) \le \mathbb{E} \lvert \nabla f(g) \rvert^2$ (@thm:lsi-poincare).
- Entropy $\operatorname{Ent}(Y) = \mathbb{E}[Y \log Y] - \mathbb{E}Y \log \mathbb{E}Y$ có một công thức đối ngẫu (@thm:lsi-entropy-dual), và cũng không vượt quá tổng lấy theo các tọa độ (@thm:lsi-tensorization).
- Entropy tương đối kiểm soát biến phân toàn phần, $d_{TV}(\nu, \mu)^2 \le \frac12 D(\nu \Vert \mu)$ (@thm:lsi-pinsker).
- Trong không gian Gauss, $\operatorname{Ent}(f(g)^2) \le 2 \, \mathbb{E}\lvert \nabla f(g) \rvert^2$ (@thm:lsi-gauss), và có một dạng cho hình lập phương (@thm:lsi-cube).
- Với một hàm $L$-Lipschitz $f$ trong không gian Gauss, mỗi đuôi không vượt quá $e^{-t^2/(2L^2)}$ (@thm:lsi-herbst). Với các hiệu bị chặn bởi $c_i$, cận là $e^{-2t^2/\sum c_i^2}$ (@thm:lsi-bounded-differences).
- Một hàm tự chặn có kỳ vọng $m$ có các cận đuôi của một biến Poisson có kỳ vọng $m$ (@thm:lsi-self-bounding).
- Một cận $W_1(\nu, \mu)^2 \le 2v D(\nu \Vert \mu)$ với mọi $\nu$ cho cận đuôi $e^{-t^2/(2v)}$ đối với các hàm $1$-Lipschitz (@prop:lsi-transport-concentration). Cận này đúng với các phân phối tích và các khoảng cách Hamming có trọng số (@thm:lsi-marton).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{E}^{(i)}$, $\operatorname{Var}^{(i)}$, $\operatorname{Ent}^{(i)}$ | kỳ vọng, phương sai và entropy theo tọa độ $X_i$ | @sec:lsi-opening |
| $\varepsilon^{(i)}$ | $\varepsilon$ với dấu thứ $i$ bị đổi | @sec:lsi-poincare |
| $\operatorname{Ent}(Y)$, $\operatorname{Ent}_\mu(h)$ | phiếm hàm entropy | @sec:lsi-entropy |
| $D(\nu \Vert \mu)$ | độ phân kỳ Kullback-Leibler của $\nu$ đối với $\mu$, hay entropy tương đối | @sec:lsi-relative |
| $h(u)$ | $(1 + u)\log(1 + u) - u$ với $u \ge -1$ | @sec:lsi-self-bounding |
| $W_1$, $W_2$ | các chi phí nhỏ nhất ứng với khoảng cách và bình phương khoảng cách | @sec:lsi-transport |
