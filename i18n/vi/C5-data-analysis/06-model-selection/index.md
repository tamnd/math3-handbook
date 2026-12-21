---
title: "Chọn mô hình và kiểm định chéo"
source: content/C5-data-analysis/06-model-selection/index.md
source_hash: "b4f5b9cd"
translator: agent
reviewed_by: ""
---

Đa thức nào của mã lực dự đoán mức tiết kiệm nhiên liệu của một chiếc xe tốt nhất? Ở đây ta khớp các đa thức với 50 xe và đo từng mô hình khớp trên 342 xe còn lại (@fig:msel-opening). Sai số trên 50 xe giảm theo mỗi bậc. Sai số trên các xe mới nhỏ nhất ở bậc 2 rồi tăng nhanh.

::: figure fig:msel-opening {fig=c5-msel-opening width=0.85}
Sai số huấn luyện và sai số kiểm tra của các đa thức bậc 1 đến 12 khớp mức tiết kiệm nhiên liệu theo mã lực, trên thang lũy thừa của mười. Các mô hình khớp dùng 50 xe huấn luyện và được đo trên 342 xe còn lại. Sai số kiểm tra nhỏ nhất ở bậc 2, bằng 19.1, đạt 5268 ở bậc 8 và $6.6 \cdot 10^{8}$ ở bậc 12.
:::

Vậy mô hình khớp tốt nhất trên dữ liệu đang có không phải là mô hình tốt nhất. Chương này tách sai số kiểm tra thành nhiễu, độ chệch và phương sai, và ước lượng nó từ dữ liệu huấn luyện theo ba cách: bằng một số hạng phạt cộng vào sai số huấn luyện, bằng kiểm định chéo, và bằng bootstrap. Chương cũng cho thấy một ước lượng trung thực trở thành không trung thực như thế nào khi mô hình được chọn trước khi ước lượng.

Các chương trình nằm trong `examples/C5/selection/`.

## Mục tiêu

Sau chương này, bạn có thể:

- phân biệt sai số huấn luyện với sai số kiểm tra, và nhận ra quá khớp trên đồ thị của cả hai theo độ phức tạp;
- chứng minh phân tích độ chệch và phương sai của sai số kiểm tra tại một điểm, và tính các số hạng của nó cho các bộ làm trơn tuyến tính và cho phương pháp láng giềng gần nhất;
- chứng minh rằng độ lạc quan của sai số huấn luyện là một tổng các hiệp phương sai, và sử dụng $C_p$ của Mallows, AIC và BIC;
- tính kiểm định chéo k phần, lối tắt bỏ một cho bình phương tối thiểu có phạt, và kiểm định chéo tổng quát hóa;
- chọn một trọng số bằng kiểm định chéo với quy tắc một sai số chuẩn, và giữ mọi lựa chọn bên trong các phần;
- ước lượng một sai số dự đoán bằng bootstrap, và nói vì sao ước lượng bootstrap đơn thuần quá nhỏ.

## Kiến thức cần có

Từ P2 bạn cần [[mean-squared-error|sai số bình phương trung bình]] và cách tách nó thành phương sai và bình phương độ chệch (@thm:pest-bias-variance). Bạn cũng cần [[maximum-likelihood-estimator|ước lượng hợp lý cực đại]] (@def:mle-mle), phân phối tiệm cận của nó (@thm:mle-asymptotic-normal) và [[kullback-leibler-divergence|độ phân kỳ Kullback-Leibler]] (@def:mle-kl). P2 cũng cho [[hat-matrix|ma trận mũ]], [[cross-validation|kiểm định chéo]] bỏ một và lối tắt của nó (@def:ols-loocv, @thm:ols-loocv-shortcut), [[ridge-regression|hồi quy ridge]] (@def:ols-ridge), và [[bootstrap-sample|mẫu bootstrap]] (@def:boot-bootstrap-law). Từ A1 bạn cần [[trace|vết]]. Từ Chương 2 bạn cần dữ liệu các xe và [[basis-expansion|khai triển cơ sở]] đa thức (@def:linm-basis-expansion, @sec:linm-basis). Từ Chương 4 bạn cần các mẫu rượu vang, [[effective-degrees-of-freedom|số bậc tự do hiệu dụng]] (@def:rgl-effective-df, @thm:rgl-effective-df) và đường đi của [[lasso|lasso]] (@alg:rgl-lasso-cd).
