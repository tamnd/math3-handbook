---
title: "Tóm tắt"
source: content/P8-high-dimensional-probability/10-chaining/summary.md
source_hash: "acf1cefd"
translator: agent
reviewed_by: ""
---

- Một quá trình có gia số dưới Gauss nếu $\lVert X_s - X_t \rVert_{\psi_2} \le K d(s, t)$ (@def:chn-process). Nếu $T$ có một tập con đếm được và trù mật thì quá trình có một bản sửa đổi khả li, và cận trên đúng của bản sửa đổi đó là một biến ngẫu nhiên (@prop:chn-separable).
- Với một quá trình quy tâm, $\mathbb{E} \sup_t X_t \le 8K \int_0^\infty \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon$, và có thể thay $8K$ bằng $4 \sqrt2$ nếu @eq:chn-exponential đúng (@thm:chn-dudley).
- Gia số lớn nhất không vượt quá $19 K (I + u \Delta(T))$, ngoại trừ một biến cố có xác suất không vượt quá $2 e^{-u^2}$ (@thm:chn-tails).
- Một tích phân $I$ hữu hạn cho một bản sửa đổi liên tục, và tích phân đến $\delta$ chặn kỳ vọng của môđun liên tục của bản sửa đổi này (@thm:chn-continuity). Với chuyển động Brown, cỡ của môđun là $\sqrt{\delta \log(e/\delta)}$ (@cor:chn-brownian).
- Với một mẫu gồm $N$ điểm, kỳ vọng của sai số lớn nhất trên mọi hàm $L$-Lipschitz trên $[0, 1]$ không vượt quá $20 L/\sqrt N$ (@thm:chn-lipschitz-law). Trên $[0, 1]^n$ với $n \ge 3$, sai số có cỡ không vượt quá $N^{-1/n}$, và với luật đều thì sai số có đúng cỡ này (@prop:chn-higher-dimension).
- Với một lớp VC có số chiều $d$, kỳ vọng của sai số lớn nhất không vượt quá $48 \sqrt{d/N}$ (@thm:chn-vc).
- Tích phân entropy có thể là vô hạn với một quá trình Gauss bị chặn (@prop:chn-gap). Trong $\mathbb{R}^n$, tích phân này lớn hơn cần thiết nhiều nhất một nhân tử có cỡ $\log n$ (@prop:chn-two-sided).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Delta(T)$ | đường kính của $T$ theo khoảng cách $d$ | @sec:chn-dudley |
| $\pi_k(s)$ | điểm cha trong lưới thứ $k - 1$ của điểm $s$ của lưới thứ $k$ | @sec:chn-dudley |
| $I$ | tích phân entropy | @sec:chn-tails |
| $\omega(\delta)$ | môđun liên tục trên một tập đếm được và trù mật | @sec:chn-continuity |
| $S$ | giá trị lớn nhất của $\varepsilon \sqrt{\log N(T, \varepsilon)}$ | @sec:chn-gap |
