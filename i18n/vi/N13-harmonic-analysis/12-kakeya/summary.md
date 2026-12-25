---
title: "Tóm tắt"
source: content/N13-harmonic-analysis/12-kakeya/summary.md
source_hash: "1d3a1fbd"
translator: agent
reviewed_by: ""
---

- Một tập Besicovitch có độ đo $0$ và chứa một đoạn thẳng đơn vị theo mọi phương (@def:hkk-besicovitch-set). Có các tập compact như vậy trong $\mathbb{R}^2$ (@thm:hkk-besicovitch), và tích của chúng với các hình lập phương là các tập như vậy trong $\mathbb{R}^n$.
- Cây Perron có được khi ta trượt $2^k$ phần mỏng của một tam giác chồng lên nhau. Diện tích của nó không quá $\alpha^{2k} + 2(1 - \alpha)$ lần diện tích của tam giác (@thm:hkk-perron), và các hình phản xạ của các phần này qua đỉnh của chúng rời nhau (@lem:hkk-reach).
- Một cây kim có thể quay trong một tập có diện tích nhỏ hơn $\varepsilon$ với mỗi $\varepsilon > 0$ (@thm:hkk-needle), nhưng không thể quay trong một tập có độ đo $0$.
- Hàm cực đại trên các hình chữ nhật theo mọi hướng không bị chặn trên $L^p$ với $p < \infty$ (@thm:hkk-rectangles).
- Hàm cực đại Kakeya trong mặt phẳng có chuẩn không quá $C (\log \frac1\delta)^{1/2}$ trên $L^2$ với $\delta \le \frac12$ (@thm:hkk-cordoba). Vậy các tập phẳng chứa một đoạn thẳng đơn vị theo mọi phương có số chiều $2$ (@thm:hkk-davies).
- Hàm chỉ thị của một hình cầu trong $\mathbb{R}^n$, $n \ge 2$, là một nhân tử trên $L^p$ chỉ khi $p = 2$ (@thm:hkk-fefferman). Chứng minh đi từ hình cầu đến các nửa mặt phẳng theo mọi hướng (@lem:hkk-meyer), rồi đến cây.
- Trong $\mathbb{R}^n$ bụi cho số chiều $\frac{n+1}{2}$ (@thm:hkk-bush). Giả thuyết nói rằng số chiều là $n$ (@def:hkk-conjecture). Với số chiều đếm hộp nó suy ra từ giả thuyết hạn chế (@prop:hkk-restriction-kakeya).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\alpha$, $\alpha_k$ | tỉ số của một bước của cây, và tỉ số tốt nhất khi mọi bước có cùng tỉ số | @sec:hkk-perron |
| $V_j$, $R_j$ | đỉnh của $T_j$ và hình phản xạ của $T_j$ qua đỉnh đó | @sec:hkk-perron |
| $E_\delta$ | $\frac\delta2$-lân cận đóng của $E$ | @sec:hkk-maximal |
| $T_\delta^e(a)$ | ống có độ dài $1$ và bề rộng $\delta$ quanh $a$ theo hướng $e$ | @sec:hkk-maximal |
| $K_\delta f$ | hàm cực đại Kakeya | @sec:hkk-maximal |
| $P_v$ | toán tử có ký hiệu $1_{\{\xi \cdot v > 0\}}$ | @sec:hkk-ball |
