---
title: "Tóm tắt"
source: content/C5-data-analysis/04-ridge-lasso/summary.md
source_hash: "0b5f174b"
translator: agent
reviewed_by: ""
---

- Chương này khớp chất lượng của 1599 loại rượu vang đỏ từ mười một phép đo đã chuẩn hóa, với 1199 mẫu rượu vang để huấn luyện và 400 mẫu để kiểm tra (@eq:rgl-test-error). Bình phương tối thiểu có sai số kiểm tra 0.436, và hai cột cộng tuyến, độ axit cố định và khối lượng riêng, có các khoảng rộng nhất.
- Hồi quy ridge cực tiểu hóa $\lVert y - Xb \rVert^2 + \lambda \lVert b \rVert^2$ (@eq:rgl-ridge). Trong SVD $X = UDV^{\mathsf T}$ nó nhân thành phần của $y$ theo điểm thành phần chính $j$ với $d_j^2/(d_j^2 + \lambda)$ (@eq:rgl-ridge-svd), nên nó co nhiều nhất ở chỗ dữ liệu biến thiên ít nhất. @alg:rgl-ridge tính cả một đường đi từ một SVD.
- Số bậc tự do hiệu dụng của một phép khớp tuyến tính $Hy$ là $\operatorname{tr} H$ (@def:rgl-effective-df). Với hồi quy ridge nó bằng $\sum_j d_j^2/(d_j^2 + \lambda)$, giảm từ $p$ xuống 0 (@thm:rgl-effective-df). Hồi quy ridge cũng là bình phương tối thiểu trong một quả cầu, và là trung bình hậu nghiệm dưới một tiên nghiệm chuẩn với $\lambda = \sigma^2/\tau^2$ (@prop:rgl-ridge-prior).
- Lasso cực tiểu hóa $\frac{1}{2n} \lVert y - Xb \rVert^2 + \lambda \lVert b \rVert_1$ (@eq:rgl-lasso). Một vectơ là nghiệm khi và chỉ khi mỗi hiệp phương sai $x_j^{\mathsf T} r / n$ bằng $\lambda \operatorname{sign} b_j$ trên các hệ số khác không và nằm trong $[-\lambda, \lambda]$ trên các hệ số còn lại (@thm:rgl-lasso-kkt). Với các cột trực chuẩn, lasso ngưỡng hóa mềm, hồi quy ridge đổi tỉ lệ, còn phép chọn tập con tốt nhất ngưỡng hóa cứng các hệ số bình phương tối thiểu (@thm:rgl-orthonormal).
- Hạ theo tọa độ cập nhật từng hệ số một bằng ngưỡng mềm (@prop:rgl-coordinate-update, @alg:rgl-lasso-cd). Với khởi động ấm nó tính 100 trọng số trong vài nghìn lượt quét rẻ, và trên các mẫu rượu vang nó nhanh hơn phương pháp gradient gần kề của C4.
- Đường đi của lasso bắt đầu tại $\lambda_{\max} = \lVert X^{\mathsf T} y \rVert_\infty / n$ (@prop:rgl-lambda-max), có một phép khớp duy nhất (@prop:rgl-fit-unique), và tuyến tính từng khúc (@thm:rgl-path-linear). Hồi quy góc nhỏ nhất với phép sửa đổi lasso đi theo nó từ điểm gãy này sang điểm gãy kế tiếp (@alg:rgl-lars). Trên các mẫu rượu vang, một hệ số rời khỏi đường đi rồi quay trở lại.
- Trên các mẫu rượu vang kiểm tra, hồi quy ridge đạt 0.430 và lasso đạt 0.432 với sáu phép đo. Cả hai mức cải thiện so với bình phương tối thiểu đều nằm trong một sai số chuẩn. Sai số kiểm tra nhỏ nhất dọc một đường đi là lạc quan, và một cách chọn $\lambda$ trung thực cần dữ liệu không dùng cho phép kiểm tra.
- Nếu $\lambda \ge 2 \lVert X^{\mathsf T} \varepsilon \rVert_\infty / n$, sai số của phép khớp không quá $3\lambda \lVert \beta^* \rVert_1$ với mọi ma trận thiết kế (@thm:rgl-slow-rate). Dưới điều kiện giá trị riêng hạn chế, sai số có cỡ $k\lambda^2/\kappa$ (@def:rgl-restricted-eigenvalue, @prop:rgl-fast-rate). Dưới điều kiện không biểu diễn được và với các hệ số đủ lớn, lasso tìm ra giá (@def:rgl-irrepresentable, @thm:rgl-support).
- Lưới đàn hồi thêm một số hạng phạt ridge vào lasso (@def:rgl-elastic-net). Nó giữ các nhóm cột tương quan với nhau đi cùng nhau và có nghiệm duy nhất.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lambda$ | trọng số của số hạng phạt | @sec:rgl-ridge |
| $\hat\beta_\lambda$ | giá trị ước lượng ridge hoặc lasso tại trọng số $\lambda$ | @sec:rgl-ridge |
| $H_\lambda$ | ma trận mũ $X (X^{\mathsf T} X + \lambda I)^{-1} X^{\mathsf T}$ của hồi quy ridge | @sec:rgl-ridge |
| $\operatorname{df}(\lambda)$ | số bậc tự do hiệu dụng của một phép khớp | @sec:rgl-ridge |
| $F(b)$ | hàm mục tiêu của lasso | @sec:rgl-lasso |
| $S_\lambda$ | ngưỡng mềm tại $\lambda$ | @sec:rgl-lasso |
| $\lambda_{\max}$ | trọng số nhỏ nhất mà nghiệm lasso bằng 0 | @sec:rgl-path |
| $\beta^*$ | các hệ số thật, với giá $S$ có cỡ $k$ | @sec:rgl-recovery |
| $\kappa$ | hằng số của điều kiện giá trị riêng hạn chế | @sec:rgl-recovery |
| $\gamma$ | hằng số của điều kiện không biểu diễn được | @sec:rgl-recovery |
| $\alpha$ | tỉ phần của chuẩn 1 trong số hạng phạt của lưới đàn hồi | @sec:rgl-recovery |
