---
title: "Tóm tắt"
source: content/D9-boolean-functions/05-testing-and-learning/summary.md
source_hash: "6e40530b"
translator: agent
reviewed_by: ""
---

- Với hàm Boole $f$, $\hat{f}(S) = 1 - 2 \operatorname{dist}(f, \chi_S)$ (@prop:tlrn-distance). Phép thử BLR đọc $f(x)$, $f(y)$ và $f(xy)$, và chấp nhận với xác suất $\frac{1}{2} + \frac{1}{2} \sum_S \hat{f}(S)^3$ (@lem:tlrn-blr-acceptance). Nó bác bỏ với xác suất ít nhất bằng khoảng cách tới hàm chẵn lẻ gần nhất (@thm:tlrn-blr).
- Khi $f$ gần một hàm chẵn lẻ, phiếu $f(y) f(xy)$ cho $\chi_S(x)$ với xác suất ít nhất là $1 - 2\delta$ tại mọi $x$ (@prop:tlrn-self-correction). Có nhiều nhất là $1/\theta^2$ hệ số có $\lvert \hat{f}(S) \rvert \ge \theta$ (@prop:tlrn-large-coefficients).
- Phép thử BLR cùng với phép thử bầu cử là một phép thử cho hàm độc tài: xác suất bác bỏ $\delta < \frac{1}{8}$ cho khoảng cách nhiều nhất là $\delta$ tới một $x_i$ nào đó (@thm:tlrn-dictator). Khi có nhiễu, phép thử BLR chấp nhận với xác suất $\frac{1}{2} + \frac{1}{2} \sum_S \rho^{\lvert S \rvert} \hat{f}(S)^3$ (@prop:tlrn-noise-test).
- Một hàm là $\varepsilon$-tập trung đến bậc $\mathbf{I}[f]/\varepsilon$ (@prop:tlrn-influence), đến bậc $1/\delta$ với $\varepsilon = 2.313 \operatorname{NS}_\delta[f]$ (@prop:tlrn-noise), và đến bậc $\log_2(s/\varepsilon)$ khi nó được tính bởi một cây có kích thước $s$ (@prop:tlrn-tree).
- Thuật toán bậc thấp ước lượng $N$ hệ số của một họ từ $\lceil (2N/\varepsilon) \ln(2N/\eta) \rceil$ ví dụ ngẫu nhiên. Khi có sự $\varepsilon$-tập trung, $\operatorname{sgn} g$ có sai số dưới $2\varepsilon$ với xác suất ít nhất là $1 - \eta$ (@thm:tlrn-low-degree).
- Các hàm tăng, các nửa không gian và các DNF có độ rộng $w$ tập trung ở các bậc thấp (@cor:tlrn-monotone, @cor:tlrn-halfspaces, @prop:tlrn-dnf-influence), nên chúng học được trong thời gian $n^{O(\sqrt{n}/\varepsilon)}$, $n^{O(1/\varepsilon^2)}$ và $n^{O(w/\varepsilon)}$. Các mạch có độ sâu nhỏ cũng tập trung ở các bậc thấp (@thm:tlrn-lmn, chỉ phát biểu, không chứng minh).
- Với các câu hỏi, phép tìm kiếm của Goldreich và Levin tìm ra mọi $S$ có $\lvert \hat{f}(S) \rvert \ge \theta$, và không đưa ra $S$ nào có $\lvert \hat{f}(S) \rvert \le \frac{\theta}{2}$, với $\operatorname{poly}(n, 1/\theta) \log(1/\eta)$ câu hỏi (@thm:tlrn-goldreich-levin).
- Một cây có kích thước $s$ có $\lVert \hat{f} \rVert_1 \le s$ (@prop:tlrn-one-norm), và các hàm có $\lVert \hat{f} \rVert_1 \le s$ là học được với các câu hỏi trong thời gian đa thức theo $n$, $s$ và $1/\varepsilon$ (@thm:tlrn-kushilevitz-mansour). Một hàm chẵn lẻ của nhiều hơn $d$ bit không để lại tín hiệu nào trong các ước lượng có bậc nhiều nhất là $d$ (@prop:tlrn-parity).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{dist}(f, g)$ | tỉ lệ các điểm mà tại đó $f(x) \ne g(x)$ | @sec:tlrn-blr |
| $\operatorname{sgn} t$ | dấu của $t$, với $\operatorname{sgn} 0 = 1$ | @sec:tlrn-low-degree |
| $W_{S \mid k}[f]$ | trọng lượng của các tập $U$ có $U \cap [k] = S$ | @sec:tlrn-goldreich-levin |
| $\lVert \hat{f} \rVert_1$ | 1-chuẩn Fourier $\sum_S \lvert \hat{f}(S) \rvert$ | @sec:tlrn-one-norm |
