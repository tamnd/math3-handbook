---
title: "Liên hệ: lasso và hồi quy ridge"
source: content/C4-optimization/10-proximal-methods/07-prox-link-p2.md
source_hash: "9f528d3a"
translator: agent
reviewed_by: ""
---

P2 bàn về hồi quy ridge, một họ hàng lâu đời hơn của lasso. Mục này so sánh hai hàm phạt qua các toán tử gần kề của chúng. Các chương sau không phụ thuộc vào mục này.

## Hai hàm phạt trên cùng một phép khớp {#sec:prox-link-ridge link=P2}

[[ridge-regression|Hồi quy ridge]] (@def:ols-ridge) cực tiểu hóa $\lVert \mathbf{Y} - X\mathbf{b} \rVert^2 + \lambda \lVert \mathbf{b} \rVert^2$. Chia cho $2$: đây là bài toán $\frac12 \lVert X\mathbf{b} - \mathbf{Y} \rVert^2 + \frac{\lambda}{2} \lVert \mathbf{b} \rVert^2$ của chương này, với ma trận thiết kế $X$ ở vị trí của $A$ và các biến đáp ứng $\mathbf{Y}$ ở vị trí của $b$. Đó là chính quy hóa Tikhonov dưới một tên khác. Lasso @eq:prox-lasso đặt $\lambda \lVert \mathbf{b} \rVert_1$ vào vị trí của bình phương chuẩn 2. Cả hai đều kéo các hệ số về phía $0$. Chỉ lasso đặt một số hệ số bằng đúng $0$.

Sự khác biệt rõ nhất khi các cột của $X$ trực chuẩn, $X^{\mathsf T} X = I$. Khi đó $\frac12 \lVert X\mathbf{b} - \mathbf{Y} \rVert^2 = \frac12 \lVert \mathbf{b} - X^{\mathsf T} \mathbf{Y} \rVert^2 + \frac12 \lVert \mathbf{Y} \rVert^2 - \frac12 \lVert X^{\mathsf T} \mathbf{Y} \rVert^2$, và nghiệm của mỗi bài toán có phạt là toán tử gần kề của hàm phạt tương ứng tại ước lượng bình phương tối thiểu $\hat{\boldsymbol{\beta}} = X^{\mathsf T} \mathbf{Y}$:
$$ \hat{\boldsymbol{\beta}}_{\text{ridge}} = \frac{1}{1 + \lambda} \hat{\boldsymbol{\beta}} , \qquad \hat{\boldsymbol{\beta}}_{\text{lasso}} = S_\lambda(\hat{\boldsymbol{\beta}}) . $$ {#eq:prox-ridge-lasso}
Công thức thứ nhất là @eq:prox-quadratic với $A = I$ và $b = 0$. Công thức thứ hai là @prop:prox-soft-thresholding. Hồi quy ridge nhân mọi hệ số với cùng một thừa số, và không hệ số nào trở thành $0$ trừ khi nó vốn đã bằng $0$. Lasso dời mọi hệ số về phía $0$ một lượng như nhau $\lambda$, và đặt bằng $0$ mỗi hệ số có $\lvert \hat\beta_j \rvert \le \lambda$. Vậy lasso chọn biến, còn hồi quy ridge thì không. Trong @fig:prox-opening các elip của phép khớp chạm hình thoi của chuẩn 1 tại một đỉnh và chạm quả cầu tròn tại một điểm trơn.

Với $X$ tổng quát, @prop:ols-ridge-svd cho cùng bức tranh đó trong các tọa độ kỳ dị: hồi quy ridge nhân thành phần theo $\mathbf{v}_j$ với $d_j^2/(d_j^2 + \lambda)$. Các tọa độ này trộn mọi biến, nên nói chung ước lượng ridge không có phần tử nào bằng không. Chuẩn 1 không bất biến dưới các phép quay, và các số không của lasso xuất hiện trong tọa độ của các biến.

Hai đường đi cho thấy cùng sự khác biệt. Đường đi ridge của @fig:ols-ridge-path trơn theo $\lambda$, và mọi hệ số chỉ đạt $0$ ở giới hạn. Đường đi lasso của @fig:prox-lasso-path tuyến tính từng khúc theo $\lambda$: nó bằng $0$ với $\lambda \ge \lambda_{\max}$ theo @prop:prox-lasso-zero, và các biến lần lượt đi vào, từng biến một, khi $\lambda$ giảm. Trong hình đó hai trong tám biến chưa đi vào tại $\lambda_{\max}/100$.

*Hàm phạt của lưới đàn hồi.* Hàm phạt $\lambda_1 \lVert \mathbf{b} \rVert_1 + \frac{\lambda_2}{2} \lVert \mathbf{b} \rVert^2$ có toán tử gần kề $S_{\lambda_1}(v)/(1 + \lambda_2)$ ở mỗi phần tử: lấy ngưỡng trước, rồi co lại. Khi hai cột của $X$ gần bằng nhau, lasso có xu hướng chọn một trong hai, còn hàm phạt này chia trọng số giữa chúng.

*Việc chọn $\lambda$.* Cả hai phương pháp đều cần một trọng số, và P2 chọn nó bằng [[cross-validation|kiểm định chéo]] (@def:ols-loocv). Ước lượng ridge tuyến tính theo $\mathbf{Y}$, nên kiểm định chéo bỏ một chỉ cần một phép khớp cho mỗi $\lambda$. Ước lượng lasso không tuyến tính theo $\mathbf{Y}$, nên lối tắt này không dùng được. Trong thực hành người ta chia dữ liệu thành $K$ phần, thường $K = 10$, và khớp đường đi lasso @alg:prox-lasso-path một lần cho mỗi phần bị bỏ ra. Nhờ các khởi động ấm, cả một đường đi chỉ tốn vài lần một phép khớp.

*Khôi phục thưa.* Cho $\mathbf{Y} = X \boldsymbol{\beta} + \text{noise}$ với số ẩn nhiều hơn số quan sát, như trong lasso của @sec:prox-fista. Bình phương tối thiểu không tìm được $\boldsymbol{\beta}$, vì các phương trình có nhiều nghiệm. Lasso thì tìm được, khi $\boldsymbol{\beta}$ có ít phần tử khác không và các cột của $X$ gần trực giao trên các tập nhỏ. Lý thuyết cảm biến nén phát biểu chính xác điều này.

Xét như các ước lượng Bayes, hồi quy ridge là mốt hậu nghiệm với một tiên nghiệm chuẩn trên $\boldsymbol{\beta}$, còn lasso là mốt với một tiên nghiệm Laplace.
