---
title: "Tóm tắt"
source: content/N8-fourier-analysis/02-convergence-summability/summary.md
source_hash: "882fc559"
translator: agent
reviewed_by: ""
---

- Các tổng riêng của một chuỗi Fourier là $S_N f = D_N * f$, với nhân Dirichlet $D_N(t) = \frac{\sin ((N + \frac12) t)}{\sin (t/2)}$ (@def:fejr-dirichlet-kernel, @prop:fejr-dirichlet-formula). Các hằng số Lebesgue $L_N$ của nó, tức các trung bình của $|D_N|$, tăng như $\frac{4}{\pi^2} \log N$, và $L_{10} = 2.2234$ (@eq:fejr-lebesgue-bounds).
- Sự hội tụ tại một điểm chỉ phụ thuộc vào $f$ gần điểm đó (@prop:fejr-localization). Tiêu chuẩn Dini (@thm:fejr-dini) và tiêu chuẩn của Dirichlet và Jordan cho biến phân bị chặn (@thm:fejr-jordan) cho sự hội tụ, về trung bình của hai giới hạn một phía tại một bước nhảy.
- Một nhân tốt có trung bình $1$, các trung bình của $|K_n|$ bị chặn, và khối lượng rời khỏi mỗi lân cận của $0$ (@def:fejr-good-kernel). Tích chập với các nhân tốt hội tụ đều với $f$ liên tục, hội tụ trong $L^p$ với $f \in L^p$, và hội tụ tại mỗi điểm liên tục của một $f$ bị chặn (@thm:fejr-good-kernel).
- Các trung bình Fejér $\sigma_N f$, tức các trung bình Cesàro của các tổng riêng, là $F_N * f$, với nhân Fejér dương $F_N(t) = \frac{1}{N + 1} \frac{\sin^2 ((N + 1) t/2)}{\sin^2 (t/2)}$ (@def:fejr-fejer-kernel, @prop:fejr-fejer-formula).
- Định lý Fejér: các trung bình Fejér của một hàm liên tục hội tụ đều về hàm đó (@thm:fejr-fejer). Vậy các đa thức lượng giác trù mật, và một hàm liên tục được xác định bởi các hệ số của nó. Các trung bình hội tụ tại mọi điểm Lebesgue, nên hội tụ hầu khắp nơi (@cor:fejr-lebesgue-points).
- Các trung bình Abel của một chuỗi Fourier là tích phân Poisson của nó, $P_r$ là một nhân tốt, và do đó tích phân Poisson giải bài toán Dirichlet trên hình tròn (@prop:fejr-poisson-good, @cor:fejr-dirichlet-problem). Một chuỗi khả tổng Cesàro thì khả tổng Abel với cùng tổng (@prop:fejr-cesaro-abel).
- Các tổng riêng của sóng vuông vượt quá bước nhảy: các cực đại của chúng dần tới $\frac{2}{\pi} \operatorname{Si}(\pi) = 1.17898$, tại các điểm $\frac{\pi}{N + 1}$ (@thm:fejr-gibbs). Độ vượt quá xấp xỉ $9$ phần trăm của bước nhảy tại mọi bước nhảy của một hàm trơn từng khúc, và các trung bình Fejér không vượt quá.
- Các khối $2 \sin (m\theta) \sum_{k \le n} \frac{\sin k\theta}{k}$ với các dải rời nhau cho một hàm liên tục có chuỗi Fourier phân kỳ tại $0$ (@thm:fejr-divergent). Hàm khả tích của Kolmogorov có chuỗi phân kỳ hầu khắp nơi, và Carleson chứng minh sự hội tụ hầu khắp nơi cho $L^2$ (@rem:fejr-kolmogorov, @rem:fejr-carleson).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $D_n$ | nhân Dirichlet cấp $n$, tổng của $e^{ikt}$ trên $\lvert k \rvert \le n$ | @sec:fejr-dirichlet |
| $L_n$ | hằng số Lebesgue $L_n$ cấp $n$, trung bình của $\lvert D_n \rvert$ trên đường tròn | @sec:fejr-dirichlet |
| $F_n$ | nhân Fejér cấp $n$, trung bình của $D_0, \dots, D_n$ | @sec:fejr-fejer |
| $\sigma_N f$ | trung bình Fejér thứ $N$ của $f$, trung bình của các tổng riêng $S_0 f, \dots, S_N f$ | @sec:fejr-fejer |
| $\operatorname{Si}$ | tích phân sin, $\operatorname{Si}(x)$ là tích phân của $\sin(t)/t$ từ 0 tới $x$ | @sec:fejr-gibbs |
