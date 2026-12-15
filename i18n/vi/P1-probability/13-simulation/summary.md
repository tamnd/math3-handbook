---
title: Tóm tắt
source: content/P1-probability/13-simulation/summary.md
source_hash: "7c671986"
translator: agent
reviewed_by: ""
---

- Một bộ sinh số giả ngẫu nhiên là một máy trạng thái hữu hạn mà các đầu ra của nó bắt chước các số đều độc lập (@def:pseudorandom-generator). Chu kỳ của nó không vượt quá số trạng thái của nó (@prop:sim-period). Một bộ sinh đồng dư tuyến tính tính $x_{k+1} = (a x_k + c) \bmod m$ (@eq:sim-lcg). Go dùng PCG và ChaCha8, và một hạt giống cố định làm cho một lần chạy có thể lặp lại được.
- Phép biến đổi ngược: nếu $U$ đều trên $(0, 1)$, thì $F^{-1}(U)$ có hàm phân phối $F$. Nếu $F$ liên tục và $X$ có phân phối $F$, thì $F(X)$ có phân phối đều (@thm:inverse-transform). Phân phối mũ với tham số $\lambda$ là $-\ln(1 - U)/\lambda$.
- Một phân phối hữu hạn có thể được lấy mẫu bằng một phép tìm kiếm trong bảng các tổng riêng của nó. Một bảng bí danh gồm $n$ cột, mỗi cột có nhiều nhất hai giá trị, lấy mẫu nó trong thời gian hằng (@def:alias-table, @prop:alias-correct, @alg:alias-method).
- Lấy mẫu loại bỏ: nếu $f \le M g$, đề xuất $Y \sim g$ và chấp nhận nó với xác suất $f(Y)/(M g(Y))$. Đầu ra có mật độ $f$, và số vòng có phân phối hình học với trung bình $M$ (@thm:rejection-correct). Phương pháp chỉ cần biết $f$ sai khác một hằng số.
- Phép biến đổi Box-Muller tạo ra hai số chuẩn tắc độc lập từ hai số đều, $\sqrt{-2 \ln U_1}\,(\cos 2\pi U_2, \sin 2\pi U_2)$ (@thm:box-muller). Phương pháp tọa độ cực tránh sin và cosin bằng phép loại bỏ từ hình vuông vào hình tròn.
- Ước lượng Monte Carlo $\hat\theta_n = \frac1n \sum h(X_k)$ không chệch, hội tụ theo luật mạnh, và có sai số chuẩn $\sigma/\sqrt n$, được ước lượng bằng $s/\sqrt n$ (@def:monte-carlo-estimator, @thm:monte-carlo-error). Khoảng $\hat\theta_n \pm 1.96\, s/\sqrt n$ chứa $\theta$ với xác suất gần 95 phần trăm. Các cặp đối nghịch giảm phương sai khi $h$ đơn điệu (@prop:sim-antithetic), và một biến điều khiển có kỳ vọng đã biết loại bỏ phần $\rho_{hc}^2$ của nó (@eq:sim-control).
- Thuật toán Metropolis đề xuất một bước đối xứng và chấp nhận nó với xác suất $\min(1, \pi(j)/\pi(i))$. Phân phối đích $\pi$ thỏa mãn cân bằng chi tiết và là phân phối dừng (@thm:metropolis-stationary), nên định lý ergodic làm cho các trung bình trên các lần chạy dài hội tụ. Các trạng thái phụ thuộc nhau, và các trung bình theo lô cho các khoảng sai số trung thực. Một xích có thể ở lại một phần của không gian trong một thời gian dài.
- Thống kê khi bình phương $X^2 = \sum (O_i - E_i)^2/E_i$ có trung bình $k - 1$ (@prop:sim-chi-squared-mean) và tiến đến phân phối $\chi^2(k - 1)$. Khoảng cách Kolmogorov-Smirnov $D_n$ có cùng một phân phối với mọi $F$ liên tục (@prop:sim-ks-free), và phép kiểm định bác bỏ ở mức $0.05$ khi $D_n > 1.36/\sqrt n$. RANDU đặt các bộ ba của nó trên 15 mặt phẳng (@eq:sim-randu-planes). Vượt qua các phép kiểm định là bằng chứng chứ không phải một chứng minh.
