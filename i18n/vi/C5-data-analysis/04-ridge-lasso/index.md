---
title: "Hồi quy ridge và lasso"
source: content/C5-data-analysis/04-ridge-lasso/index.md
source_hash: "923f2a43"
translator: agent
reviewed_by: ""
---

Bình phương tối thiểu trên các loại rượu vang đỏ của Chương 1 dùng cả mười một phép đo, và một số hệ số của nó không phân biệt được với 0 (@fig:rgl-opening). Hai ước lượng chấp nhận một độ chệch nhỏ để đổi lấy một phương sai nhỏ hơn. Hồi quy ridge thêm số hạng phạt $\lambda \lVert b \rVert^2$ và co phép khớp theo các hướng chính. Lasso thêm $\lambda \lVert b \rVert_1$ và đặt một số hệ số bằng đúng 0, nên nó cũng chọn ra các phép đo.

::: figure fig:rgl-opening {fig=c5-rgl-opening width=0.85}
Bình phương tối thiểu trên 1199 mẫu rượu vang huấn luyện đã chuẩn hóa của @sec:rgl-opening. Mỗi hàng là một phép đo: dấu chấm là hệ số của nó, và thanh kéo dài hai sai số chuẩn về mỗi phía. Các hàng được sắp xếp theo hệ số.
:::

Chương này khớp cả hai ước lượng với các mẫu rượu vang và kiểm tra mọi dự đoán trên 400 mẫu rượu vang mà không phép khớp nào nhìn thấy. Nó tính lasso bằng hạ theo tọa độ và tính toàn bộ đường đi của lasso bằng hồi quy góc nhỏ nhất. Sau đó một mô phỏng cho thấy khi nào lasso tìm ra các hệ số thật khác không, và mục cuối cùng chứng minh một cận cho sai số của nó.

Các chương trình nằm trong `examples/C5/shrink/`.

## Mục tiêu

Sau chương này, bạn có thể:

- khớp hồi quy ridge qua phân tích giá trị kỳ dị, và tính số bậc tự do hiệu dụng của nó;
- hiểu hồi quy ridge như mốt của phân phối hậu nghiệm và như một bài toán bình phương tối thiểu trong một quả cầu;
- phát biểu và sử dụng các điều kiện tối ưu của lasso, và giải nó bằng hạ theo tọa độ với khởi động ấm;
- chứng minh rằng đường đi của lasso tuyến tính từng khúc, và tính nó bằng hồi quy góc nhỏ nhất;
- so sánh hồi quy ridge, lasso và bình phương tối thiểu trên dữ liệu được giữ lại, và nói điều mà phép so sánh không cho thấy;
- chứng minh tốc độ chậm của lasso, và phát biểu khi nào nó khôi phục được giá thật.

## Kiến thức cần có

Từ P2 bạn cần [[multicollinearity|đa cộng tuyến]] của một thiết kế, [[variance-inflation-factor|hệ số phóng đại phương sai]] (@prop:ols-vif), [[ridge-regression|hồi quy ridge]] (@def:ols-ridge, @prop:ols-ridge-svd, @thm:ols-ridge-mse), [[hat-matrix|ma trận mũ]], cùng [[prior-distribution|phân phối tiên nghiệm]] và [[posterior-distribution|phân phối hậu nghiệm]] của một mô hình Bayes. Từ A1 bạn cần [[least-squares-solution|bình phương tối thiểu]], [[singular-value|giá trị kỳ dị]], [[trace|vết]] và các ma trận [[positive-definite|xác định dương]]. Từ C3 bạn cần [[tikhonov-regularization|chỉnh hóa Tikhonov]] như một bộ lọc (@thm:svdc-filter). Từ C4 bạn cần [[subgradient|dưới gradient]] và [[subdifferential|dưới vi phân]] (@def:cvxf-subgradient, @prop:cvxf-optimality-subgradient, @prop:cvxf-subdifferential-rules), [[soft-thresholding|ngưỡng mềm]] (@def:prox-soft-thresholding, @prop:prox-soft-thresholding), [[lasso|lasso]] và phương pháp gradient gần kề (@def:prox-lasso, @alg:prox-ista), và [[coordinate-descent|hạ theo tọa độ]] (@alg:gdes-coordinate). Từ Chương 1 bạn cần [[standardized-data|dữ liệu chuẩn hóa]] (@def:dmx-standardized), và từ Chương 3 bạn cần các [[principal-direction|hướng chính]] (@def:eym-scores).
