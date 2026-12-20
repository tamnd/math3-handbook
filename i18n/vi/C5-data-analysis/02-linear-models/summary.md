---
title: "Tóm tắt"
source: content/C5-data-analysis/02-linear-models/summary.md
source_hash: "2c8a7192"
translator: agent
reviewed_by: ""
---

- Đường bình phương tối thiểu của mức tiết kiệm nhiên liệu theo khối lượng của 392 chiếc xe là $\hat y = 46.217 - 7.647\, x$, với $x$ tính bằng 1000 pound và $R^2 = 0.693$. Vectơ phần dư của nó trực giao với không gian cột.
- QR có sai số cỡ $u\,\kappa$ khi mô hình khớp sát, còn hệ phương trình chuẩn bình phương $\kappa$. Việc quy tâm cho số điều kiện nhỏ nhất trong các phép tịnh tiến (@thm:linm-centring).
- Một khai triển cơ sở giữ cho mô hình tuyến tính theo $\beta$. Các lũy thừa thô cho $\kappa_2 \ge m^d$ khi $\lvert x_i \rvert \ge m \ge 1$, và $\kappa_2 \ge 2^{d-1}$ trên $[-1, 1]$ (@prop:linm-vandermonde).
- Các spline bậc $k$ với $K$ nút tạo thành một không gian có số chiều $k + 1 + K$ (@prop:linm-spline-dimension). Các B-spline là một cơ sở địa phương, không âm và có điều kiện tốt của không gian đó.
- Một biến dự báo phân loại đi vào mô hình qua các biến chỉ thị, và một số hạng tương tác cho phép hệ số góc khác nhau theo mức. Với các biến chỉ thị, mô hình khớp là đường riêng của từng mức (@prop:linm-interaction).
- Các biểu đồ phần dư cho thấy chỗ uốn và độ phân tán tăng dần của các xe. Giá trị mũ và khoảng cách Cook tìm ra những xe kéo đường khớp mạnh nhất.
- Bình phương tối thiểu sụp đổ chỉ với một điểm xấu, còn trung vị chống chịu được một nửa dữ liệu (@thm:linm-breakdown). Hàm tổn thất Huber lồi và có đạo hàm bị chặn (@prop:linm-huber-convex), và IRLS làm giảm hàm mục tiêu của nó ở mỗi bước (@thm:linm-irls-descent).
- Hàm tổn thất check $\rho_\tau$ có các phân vị mẫu là các điểm cực tiểu (@thm:linm-quantile-minimizer). Hồi quy phân vị là một quy hoạch tuyến tính có một mô hình khớp tối ưu đi qua $p$ điểm (@thm:linm-quantile-lp).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\kappa_2(X)$ | số điều kiện của ma trận thiết kế | @sec:linm-computing |
| $B_{j,k}(x)$ | B-spline bậc $k$ bắt đầu tại nút $t_j$ | @sec:linm-basis |
| $\varepsilon^*$ | điểm sụp đổ với mẫu hữu hạn của một ước lượng | @sec:linm-robust |
| $\rho_c$ | hàm tổn thất Huber với ngưỡng cắt $c$ | @sec:linm-robust |
| $\psi_c$ | đạo hàm của hàm tổn thất Huber, $\max(-c, \min(c, r))$ | @sec:linm-robust |
| $w_i$ | trọng số $\min(1, c/\lvert r_i \rvert)$ của quan sát $i$ trong một bước bình phương tối thiểu có trọng số lặp | @sec:linm-robust |
| $\rho_\tau$ | hàm tổn thất check tại mức $\tau$ | @sec:linm-quantile |
| $F_\tau$ | hàm mục tiêu của hồi quy phân vị tại mức $\tau$ | @sec:linm-quantile |
