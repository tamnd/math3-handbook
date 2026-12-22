---
title: "Chọn trọng số"
source: content/C5-data-analysis/04-ridge-lasso/06-rgl-choose.md
source_hash: "b500c5ad"
translator: agent
reviewed_by: ""
---

Cả hai phương pháp đều có một trọng số mà dữ liệu phải chọn. Mục này so sánh các sai số kiểm tra dọc theo hai đường đi, và nói rõ phép so sánh có thể và không thể cho thấy điều gì.

## Sai số kiểm tra dọc theo các đường đi

@fig:rgl-test-error cho sai số kiểm tra @eq:rgl-test-error của hồi quy ridge tại 161 trọng số $10^{k/20}$ với $k = -40, \dots, 120$, và của lasso tại 100 trọng số của @sec:rgl-coordinate.

::: figure fig:rgl-test-error {fig=c5-rgl-test-error width=1}
Sai số kiểm tra trên 400 mẫu rượu vang kiểm tra theo trọng số, trên các thang lôgarit giảm dần sang phải. Trái: hồi quy ridge, nhỏ nhất tại $\lambda = 224$. Phải: lasso, nhỏ nhất tại $\lambda = 0.0298$. Các đường chấm chấm đánh dấu bình phương tối thiểu, 0.436.
:::

Hồi quy ridge có sai số kiểm tra nhỏ nhất, 0.430, tại $\lambda = 10^{2.35} = 224$, với $\operatorname{df}(\lambda) = 8.07$. Lasso có sai số kiểm tra nhỏ nhất, 0.432, tại $\lambda = 0.0298$, với sáu hệ số khác không: độ axit bay hơi, clorua, lưu huỳnh đioxit toàn phần, pH, sulphat và nồng độ cồn. Năm phép đo mà nó bỏ đi đúng là năm phép đo có thanh cắt qua 0 trong @fig:rgl-opening. Bình phương tối thiểu có 0.436, và phép dự đoán $\bar y$ có 0.635.

## Phép so sánh cho thấy điều gì

Những lợi ích này có thật không? Với mỗi mẫu rượu vang kiểm tra, lấy bình phương sai số của bình phương tối thiểu trừ đi bình phương sai số của phương pháp kia. Trung bình của 400 hiệu này là 0.0062 với hồi quy ridge, với sai số chuẩn 0.0060, và 0.0037 với lasso, với sai số chuẩn 0.0074. Cả hai lợi ích đều nằm trong khoảng một sai số chuẩn quanh 0. Tập kiểm tra không thể phân biệt ba phương pháp.

Đây là điều ta nên chờ đợi ở đây. Với 1199 mẫu rượu vang và mười một phép đo có tương quan vừa phải, bình phương tối thiểu có phương sai nhỏ, và co rút chẳng được lợi bao nhiêu. Co rút có lợi khi số cột lớn so với số hàng, như trong @sec:rgl-recovery. Lasso vẫn đem lại một điều trên các mẫu rượu vang: một mô hình với sáu phép đo dự đoán tốt ngang mô hình với mười một phép đo.

Hai sai số 0.430 và 0.432 cũng tốt quá mức. Mỗi số là số nhỏ nhất trong nhiều sai số kiểm tra, nên nó là sai số kiểm tra của một trọng số được chọn trên tập kiểm tra. Một quy trình trung thực chọn $\lambda$ chỉ với các mẫu rượu vang huấn luyện, chẳng hạn bằng [[cross-validation|kiểm định chéo]], rồi đo phép khớp đã chọn một lần trên tập kiểm tra. Chương 6 phát triển kiểm định chéo. @exr:rgl-wine-seed lặp lại việc chọn với một cách chia khác, và khi đó lasso giữ mười phép đo.

## Số bậc tự do của lasso

Với mọi quy tắc khớp biến $y$ thành $\hat y$, với $y$ có hiệp phương sai $\sigma^2 I$, số bậc tự do là $\sum_i \operatorname{Cov}(\hat y_i, y_i) / \sigma^2$. Với một ma trận mũ cố định, $\hat y = H y$ và tổng này là $\operatorname{tr} H$, nên với hồi quy ridge nó là $\operatorname{df}(\lambda)$ của @def:rgl-effective-df. Lasso không tuyến tính theo $y$, vì tập hoạt động của nó phụ thuộc vào $y$. Dù vậy, H. Zou, T. Hastie và R. Tibshirani đã chỉ ra rằng, với nhiễu chuẩn, số hệ số khác không là một giá trị ước lượng không chệch của số bậc tự do của lasso [@zou2007]. Vậy lasso với sáu hệ số khác không tiêu tốn khoảng sáu tham số, dù nó đã tìm trên cả mười một phép đo để chọn chúng. Một giá trị ước lượng như vậy cho phép tiêu chuẩn $C_p$ của C. Mallows chọn $\lambda$ mà không cần tập kiểm tra. Tiêu chuẩn này cộng thêm vào sai số huấn luyện một khoản phí cho các tham số:
$$ C_p(\lambda) = \frac{1}{n} \lVert y - X\hat\beta_\lambda \rVert^2 + \frac{2\hat\sigma^2}{n} \operatorname{df}(\lambda) . $$
Với lasso, $\operatorname{df}(\lambda)$ ở đây là số hệ số khác không. Trên các mẫu rượu vang huấn luyện, với $\hat\sigma^2 = 0.416$ từ bình phương tối thiểu, $C_p$ chọn $\lambda = 0.00148$ cho lasso, với mười hệ số khác không và sai số kiểm tra 0.436. Với hồi quy ridge nó chọn $\lambda = 10^{1.55} = 35.5$, với $\operatorname{df}(\lambda) = 10.2$ và sai số kiểm tra 0.433. Cả hai lựa chọn đều ở gần bình phương tối thiểu, như các hiệu theo cặp gợi ý.

::: check chk:rgl-choose
1. Vì sao sai số kiểm tra nhỏ nhất dọc theo một đường đi là một giá trị ước lượng lạc quan của sai số của phép khớp được chọn?
2. Một phương pháp được lợi 0.004 về sai số bình phương trung bình trên 400 trường hợp kiểm tra, với sai số chuẩn 0.007. Bạn có báo cáo rằng nó dự đoán tốt hơn không?
3. Số bậc tự do của phép khớp $\hat y = \bar y \mathbf{1}$ là bao nhiêu?
:::
