---
title: "Tóm tắt"
source: content/C13-monte-carlo-methods/01-monte-carlo-integration/summary.md
source_hash: "b2fd1526"
translator: agent
reviewed_by: ""
---

- Một tích phân là một kỳ vọng $\theta = \pi(f)$. Ước lượng thô $\hat{\theta}_n$ hội tụ hầu chắc chắn khi $\pi(\lvert f \rvert) < \infty$, và sai số bình phương trung bình của nó là $\sigma^2/n$ khi $\pi(f^2) < \infty$ (@prop:mcin-consistency). Khi kỳ vọng hữu hạn nhưng phương sai vô hạn, sai số có thể giảm như $n^{-1/4}$, và khoảng thông thường thất bại.
- Khoảng $\hat{\theta}_n \pm z s_n/\sqrt{n}$ có độ phủ tiến tới $1 - a$ (@thm:mcin-clt-interval). Khi biết $\sigma$ và mômen bậc ba hữu hạn, sai số của độ phủ không quá $6\rho/(\sigma^3 \sqrt{n})$ (@prop:mcin-berry-esseen).
- Với một $n$ cố định, chặn Chebyshev đòi $n$ cỡ $1/\delta$ và chặn Hoeffding đòi $n$ cỡ $\ln(1/\delta)$, nhưng chặn Hoeffding cần một $f$ bị chặn. Trung vị của $k$ trung bình nhóm lệch quá $2\sigma/\sqrt{m}$ với xác suất không quá $e^{-k/8}$, chỉ cần một phương sai (@prop:mcin-median-of-means).
- Hãy so sánh các ước lượng bằng phương sai nhân chi phí $c\sigma_V^2$ (@prop:mcin-efficiency). Một xác suất $p$ cần khoảng $1/(p\varepsilon^2)$ mẫu để có sai số tương đối $\varepsilon$.
- Mọi quy tắc tất định với $n$ nút có sai số ít nhất $c_d n^{-1/d}$ trên lớp $F_d$ (@thm:mcin-bakhvalov-lower). Công thức trung điểm đạt tới bậc này.
- Mọi quy tắc ngẫu nhiên tuyến tính có sai số ít nhất $1/\sqrt{n}$ trên lớp $G_d$, và Monte Carlo đạt tới chặn đó (@prop:mcin-randomized-error).
- Quy tắc Chow và Robbins dừng sau khoảng $z^2\sigma^2/\varepsilon^2$ mẫu, với độ phủ đúng trong giới hạn (@thm:mcin-chow-robbins). Quy tắc đơn giản với $n_0 = 2$ thất bại.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\theta = \pi(f)$ | tích phân của $f$ theo phân phối $\pi$ | @sec:mcin-crude |
| $\hat{\theta}_n$ | ước lượng thô từ $n$ mẫu | @sec:mcin-crude |
| $\sigma$ | độ lệch chuẩn của $f$ dưới $\pi$, căn bậc hai của phương sai của nó | @sec:mcin-crude |
| $s_n^2$ | phương sai mẫu của $f(X_1), \dots, f(X_n)$ | @sec:mcin-clt |
| $z$ | phân vị chuẩn $\Phi^{-1}(1 - a/2)$ | @sec:mcin-clt |
| $\rho$ | mômen trung tâm tuyệt đối bậc ba của $f$ | @sec:mcin-clt |
| $c \sigma_V^2$ | phương sai nhân chi phí | @sec:mcin-cost |
| $F_d$ | các hàm trên $[0, 1]^d$ có hằng số Lipschitz 1 đối với chuẩn sup | @sec:mcin-dimension |
| $e(Q, F)$ | sai số xấu nhất của một quy tắc trên một lớp | @sec:mcin-dimension |
| $c_d$ | hằng số $2^{-3-1/d}/(d + 1)$ trong chặn của Bakhvalov | @sec:mcin-dimension |
| $C_\varepsilon$ | cỡ mẫu $z^2\sigma^2/\varepsilon^2$ khi biết $\sigma$ | @sec:mcin-sequential |
| $e_{\mathrm{ran}}(Q, F)$ | căn sai số bình phương trung bình xấu nhất của một quy tắc ngẫu nhiên | @sec:mcin-randomized |
| $G_d$ | các hàm trên $[0, 1]^d$ có phương sai không quá 1 | @sec:mcin-randomized |
