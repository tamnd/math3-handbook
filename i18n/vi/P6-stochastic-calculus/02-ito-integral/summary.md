---
title: Tóm tắt
source: content/P6-stochastic-calculus/02-ito-integral/summary.md
source_hash: "98913cc6"
translator: agent
reviewed_by: ""
---

- Trên một quỹ đạo Brown, các tổng lấy đầu trái, trung điểm và đầu phải dần tới ba giới hạn khác nhau, $(B_t^2 - t)/2$, $B_t^2/2$ và $(B_t^2 + t)/2$, vì quỹ đạo có biến phân bậc hai $t$ (@eq:itoi-three-limits, @ex:itoi-three-sums). Đầu trái cho một martingale.
- Một quá trình sơ cấp là một quá trình bậc thang có các độ cao bị chặn, $\mathcal{F}_{t_k}$-đo được, và tích phân của nó là một tổng hữu hạn (@def:itoi-elementary). Với $M \in \mathbb{H}^2$, $\langle H \cdot M \rangle = \int H^2 \, d\langle M \rangle$ và $\mathbb{E} (H \cdot M)_\infty^2 = \mathbb{E} \int H^2 \, d\langle M \rangle$ (@prop:itoi-elementary-isometry).
- Các quá trình sơ cấp trù mật trong $L^2(M)$ (@lem:itoi-dense). Với $H \in L^2(M)$ có đúng một $H \cdot M \in \mathbb{H}^2$ thỏa mãn $\langle H \cdot M, N \rangle = \int H \, d\langle M, N \rangle$ với mọi $N \in \mathbb{H}^2$, theo định lý Riesz-Fréchet (@thm:itoi-integral). Phép đẳng cự Itô làm cho $H \mapsto H \cdot M$ thành một phép đẳng cự từ $L^2(M)$ vào $\mathbb{H}^2$ (@cor:itoi-isometry).
- Tích phân là tuyến tính, $K \cdot (H \cdot M) = (KH) \cdot M$, $\langle H \cdot M, K \cdot N \rangle = \int HK \, d\langle M, N \rangle$, và $(H \cdot M)^\tau = H \cdot M^\tau = (H \mathbf{1}_{[0, \tau]}) \cdot M$ (@prop:itoi-stopping, @eq:itoi-associativity).
- Phép địa phương hóa mở rộng tích phân cho các $H$ đo được lũy tiến, bị chặn địa phương và các semimartingale liên tục $X = X_0 + M + A$, dưới dạng $H \cdot M + H \cdot A$ (@def:itoi-semimartingale-integral). Định lý hội tụ bị trội đúng theo xác suất, đều trên các đoạn compact (@thm:itoi-dominated), và các tổng trái của một hàm dưới dấu tích phân thích nghi liên tục hội tụ tới tích phân (@prop:itoi-riemann). Vậy $\int_0^t B \, dB = (B_t^2 - t)/2$, và sai số bình phương trung bình của các tổng trái là $t^2/(2n)$ (@eq:itoi-bdb, @ex:itoi-bdb).
- Với mọi semimartingale liên tục $X$, $X_t^2 = X_0^2 + 2 \int_0^t X_s \, dX_s + \langle X \rangle_t$; với $X = B$, đây là $\int_0^t B \, dB = (B_t^2 - t)/2$ (@eq:itoi-square, @eq:itoi-bdb).
- Với một $f \in L^2([0, \infty))$ tất định, tích phân Wiener $\int f \, dB$ có phân phối chuẩn với trung bình $0$ và phương sai $\int f^2$ (@prop:itoi-wiener-gaussian). Mỗi cơ sở trực chuẩn cho ta một chuỗi của $B$; từ cơ sở Haar ta được các đường gấp khúc của Lévy (@eq:itoi-haar-series).
- Quá trình Ornstein-Uhlenbeck $e^{-t} x + \int_0^t e^{-(t - s)} \, dB_s$ là một quá trình Gauss có trung bình $e^{-t} x$ và hiệp phương sai $e^{-|t - s|}(1 - e^{-2 \min(s, t)})/2$. Xuất phát từ $x = 1$, tại $t = 1$ trung bình là $0.3679$ và phương sai là $0.4323$ (@ex:itoi-ou).
- Tích phân Stratonovich là $\int X \circ dY = \int X \, dY + \frac12 \langle X, Y \rangle$, giới hạn của các tổng lấy trung bình của hai giá trị ở hai đầu (@def:itoi-stratonovich, @prop:itoi-stratonovich-sums). Nó cho $\int_0^t B \circ dB = B_t^2/2$ (@eq:itoi-stratonovich-bb).
- Định lý Wong-Zakai: nghiệm của các phương trình chạy theo các đường gấp khúc của $B$ hội tụ tới nghiệm của phương trình với tích phân Stratonovich (@thm:itoi-wong-zakai).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $(H \cdot X)_t$ | tích phân Itô của $H$ theo $X$ từ $0$ đến $t$, còn viết là $\int_0^t H_s \, dX_s$ | @sec:itoi-local |
| $L^2(M)$ | các quá trình đo được lũy tiến $H$ với $\mathbb{E} \int_0^\infty H_s^2 \, d\langle M \rangle_s < \infty$ | @sec:itoi-l2 |
| $X \circ dY$ | vi phân Stratonovich của $X$ theo $Y$, như trong $\int_0^t X_s \circ dY_s$ | @sec:itoi-stratonovich |
