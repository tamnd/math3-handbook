---
title: "Tóm tắt"
source: content/P8-high-dimensional-probability/03-concentration/summary.md
source_hash: "b2f26a5e"
translator: agent
reviewed_by: ""
---

- Chỏm cầu $\langle \xi, u \rangle \ge \varepsilon$ của mặt cầu $S^{n-1}$ có độ đo không vượt quá $e^{-n\varepsilon^2/2}$ (@prop:cms-cap). @alg:cms-cap tính độ đo này.
- Hàm tập trung $\alpha(t)$ chặn độ đo của phần nằm ngoài lân cận bán kính $t$ của một tập chiếm ít nhất một nửa độ đo (@def:cms-concentration-function). Đây là cận tốt nhất cho $\mu(f \ge Mf + t)$ khi xét mọi hàm $1$-Lipschitz (@prop:cms-equivalence). Với các đuôi Gauss, trung vị và kỳ vọng cho cùng kết quả, sai khác một hằng số (@lem:cms-median-mean).
- Với một hàm $L$-Lipschitz $f$ trên $\mathbb{R}^n$, $\mathbb{P}(f(g) - \mathbb{E} f(g) \ge t) \le e^{-2t^2/(\pi^2L^2)}$ trong mọi số chiều (@thm:cms-gauss).
- Với một hàm $1$-Lipschitz $f$ trên mặt cầu, $\mathbb{P}(\lvert f(\theta) - \mathbb{E} f(\theta) \rvert \ge t) \le 2e^{-cnt^2}$ (@thm:cms-sphere).
- Trên mặt cầu, các chỏm cầu có các lân cận nhỏ nhất (@thm:cms-sphere-isoperimetry); trong không gian Gauss, đó là các nửa không gian (@thm:cms-gauss-isoperimetry). Từ đó suy ra $\alpha(t) = 1 - \Phi(t)$ cho $\gamma^n$.
- Hình lập phương của các dấu với khoảng cách Hamming có các dao động cỡ $\sqrt n$ (@prop:cms-cube). Các ảnh Lipschitz của không gian Gauss, như hình lập phương $[0, 1]^n$ và hình cầu, thừa hưởng sự tập trung (@prop:cms-lipschitz-image).
- Một phép chiếu ngẫu nhiên xuống $m$ chiều nhân một độ dài cố định với một số gần $\sqrt{m/n}$ (@thm:cms-projection). Với $N$ điểm và sai số $\varepsilon$, số chiều cỡ $\varepsilon^{-2} \log N$ là đủ (@cor:cms-few-dimensions).
- Các dao động tương đối của $\lVert g \rVert_p$ có cỡ không quá $n^{-1/2}$ khi $p \le 2$ và không quá $n^{-1/p}$ khi $2 < p < \infty$ (@prop:cms-lp).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Phi$ | hàm phân phối của $N(0, 1)$ | @sec:cms-isoperimetry |
| $A_t$ | lân cận mở bán kính $t$ của một tập $A$ | @sec:cms-function |
| $\alpha(t)$ | hàm tập trung | @sec:cms-function |
| $Mf$ | một trung vị của $f$ | @sec:cms-function |
| $P$ | phép chiếu lên một không gian con ngẫu nhiên | @sec:cms-projection |
