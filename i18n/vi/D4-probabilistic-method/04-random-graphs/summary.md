---
title: Tóm tắt
source: content/D4-probabilistic-method/04-random-graphs/summary.md
source_hash: "a62168ac"
translator: agent
reviewed_by: ""
---

- $G(n, p)$ lấy mỗi cặp làm một cạnh với xác suất $p$, một cách độc lập, còn $G(n, m)$ phân phối đều trên các đồ thị có $m$ cạnh. Chúng khớp nhau trên các tính chất đơn điệu khi $m$ gần $pN$.
- Một số đều trên mỗi cặp ghép cặp mọi $G(n, p)$, nên $\mathbb{P}_p(Q)$ tăng theo $p$ với $Q$ tăng. Mọi tính chất tăng không tầm thường đều có một hàm ngưỡng.
- Một đồ thị cố định $H$ xuất hiện tại $p = n^{-1/m(H)}$, theo mômen bậc nhất và phương sai.
- Tại $p = (\ln n + c)/n$, số đỉnh cô lập hội tụ tới phân phối Poisson với trung bình $e^{-c}$, và $\mathbb{P}(\text{liên thông}) \to e^{-e^{-c}}$.
- Tại $p = c/n$ với $c < 1$, whp mọi thành phần có nhiều nhất một chu trình và $O(\ln n)$ đỉnh. Số chu trình độ dài $k$ hội tụ tới phân phối Poisson với trung bình $c^k/(2k)$.
- Tại $p = c/n$ với $c > 1$, whp có một thành phần khổng lồ với $(\beta + o(1)) n$ đỉnh, trong đó $1 - \beta = e^{-c\beta}$, còn các thành phần khác có $O(\ln n)$ đỉnh.
- $G(\mathbb{N}, p)$ là đồ thị Rado với xác suất 1. Các cặp ghép hoàn hảo xuất hiện tại $(\ln n + c)/n$ và các chu trình Hamilton xuất hiện tại $(\ln n + \ln \ln n + c)/n$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $G(n, p)$ | đồ thị ngẫu nhiên nhị thức trên $[n]$ với xác suất cạnh $p$ | @sec:gnp-opening |
| $G(n, m)$ | đồ thị ngẫu nhiên đều trên $[n]$ với $m$ cạnh | @sec:gnp-opening |
| $\mathbb{P}_p(Q)$ | xác suất để $G(n, p)$ có tính chất $Q$ | @sec:gnp-monotone |
| $e_H$, $v_H$ | số cạnh và số đỉnh của một đồ thị $H$ | @sec:gnp-subgraphs |
| $d(H)$ | mật độ $e_H / v_H$ của một đồ thị $H$ | @sec:gnp-subgraphs |
| $m(H)$ | mật độ cực đại của một đồ thị con của $H$ | @sec:gnp-subgraphs |
| $X_H$ | số bản sao của $H$ trong $G(n, p)$ | @sec:gnp-subgraphs |
| $\beta(c)$ | nghiệm trong $(0, 1)$ của $1 - \beta = e^{-c\beta}$, với $c > 1$ | @sec:gnp-giant |
| $G(\mathbb{N}, p)$ | đồ thị ngẫu nhiên trên các đỉnh $0, 1, 2, \dots$ | @sec:gnp-beyond |
