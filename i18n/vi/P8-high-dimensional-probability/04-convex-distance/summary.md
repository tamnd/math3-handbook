---
title: "Tóm tắt"
source: content/P8-high-dimensional-probability/04-convex-distance/summary.md
source_hash: "64cb65bd"
translator: agent
reviewed_by: ""
---

- Khoảng cách lồi (@def:tcd-convex-distance) là khoảng cách từ $0$ đến bao lồi của các vectơ sai khác, $d_T(x, A) = \min \{ \lvert v \rvert : v \in V(x, A) \}$ (@prop:tcd-hull).
- Với các tọa độ độc lập và mỗi tập compact $A$ khác rỗng, $\mathbb{P}(A) \, \mathbb{E} \, e^{d_T(X, A)^2/4} \le 1$ (@thm:tcd-talagrand), và có một dạng cho hai tập Borel (@cor:tcd-borel).
- Một hàm lồi $1$-Lipschitz trên $[0, 1]^n$ thỏa mãn $\mathbb{P}(\lvert f(X) - Mf \rvert \ge t) \le 4e^{-t^2/4}$ với mỗi phân phối tích (@thm:tcd-convex), và với chuẩn của các ma trận ngẫu nhiên, điều này đúng với $t^2/16$ thay cho $t^2/4$ trong số mũ (@cor:tcd-matrix-norm).
- Nếu $f(x) \le f(y) + \sum \alpha_i(x) \mathbf{1}_{x_i \ne y_i}$ thì cửa sổ có cỡ $\sigma$ khi $\lvert \alpha(x) \rvert \le \sigma$ (@thm:tcd-weights), và có cỡ $\sqrt{Mf}$ khi $\lvert \alpha(x) \rvert^2 \le f(x)$ (@prop:tcd-self).
- Xích tăng dài nhất của $n$ điểm ngẫu nhiên có các dao động với cỡ không quá $n^{1/4}$ (@cor:tcd-increasing), và cỡ thật sự là $n^{1/6}$ (@thm:tcd-bdj).
- Lộ trình ngắn nhất thỏa mãn $\mathbb{P}(\lvert T(X) - M \rvert \ge t) \le 4e^{-t^2/64}$ (@thm:tcd-tour), trong khi kỳ vọng của độ dài có cỡ $\sqrt N$ với các điểm có phân phối đều (@prop:tcd-tour-mean).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $d_T(x, A)$ | khoảng cách lồi từ $x$ đến $A$ | @sec:tcd-distance |
| $h(x, y)$ | vectơ sai khác, có các tọa độ $\mathbf{1}_{x_i \ne y_i}$ | @sec:tcd-distance |
| $U(x, A)$ | tập các vectơ sai khác $h(x, y)$ với $y \in A$ | @sec:tcd-distance |
| $V(x, A)$ | bao lồi của $U(x, A)$ | @sec:tcd-distance |
| $\alpha(x)$ | các trọng số chứng nhận giá trị $f(x)$ | @sec:tcd-certificate |
| $L_n$ | số điểm lớn nhất của một xích tăng của $n$ điểm có phân phối đều | @sec:tcd-certificate |
| $T(x)$ | độ dài của lộ trình ngắn nhất qua các điểm của $x$ | @sec:tcd-tour |
