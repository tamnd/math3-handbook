---
title: "Hoàn thiện ma trận"
source: content/C5-data-analysis/12-matrix-completion/index.md
source_hash: "895ea956"
translator: agent
reviewed_by: ""
---

Ẩn ngẫu nhiên một nửa số điểm ảnh của 1797 chữ số ở Chương 3. @fig:mcp-opening cho thấy sáu chữ số trước và sau khi ẩn, cùng với chính sáu chữ số đó khi các điểm ảnh bị ẩn được điền vào bằng một phương pháp của chương này. Phương pháp này không biết gì về chữ số. Nó chỉ giả thiết rằng ma trận của tất cả các ảnh có hạng thấp, một cách xấp xỉ.

::: figure fig:mcp-opening {fig=c5-mcp-opening width=1}
Sáu chữ số đầu tiên (hàng trên), cùng các chữ số đó với các điểm ảnh bị ẩn được tô màu, theo mặt nạ của hạt giống 12 ở tỉ lệ $\frac12$ (hàng giữa), và các chữ số được hoàn thiện bằng soft-impute (hàng dưới). Trên cả 1797 chữ số, phép hoàn thiện có sai số tương đối 0.406 trên các điểm ảnh bị ẩn.
:::

Một ma trận hạng $r$ có ít số tự do hơn nhiều so với số phần tử, nên một phần các phần tử có thể xác định phần còn lại. Hạng không lồi, và việc tìm ma trận có hạng nhỏ nhất khớp với các mẫu là khó. Chuẩn hạt nhân, tổng các giá trị kỳ dị, thế chỗ cho hạng. Toán tử gần kề của nó co các giá trị kỳ dị, và một thuật toán xen kẽ phép co rút này với việc điền các phần tử bị ẩn sẽ hoàn thiện các chữ số. Một phân tích nhân tử $U V^{\mathsf T}$ với ít cột cho một phương pháp thứ hai, bình phương tối thiểu luân phiên, được gắn với phương pháp thứ nhất qua một công thức biến phân của chuẩn hạt nhân.

Các chương trình nằm trong `examples/C5/complete/`.

## Mục tiêu

Sau chương này, bạn có thể:

- tính chuẩn hạt nhân và dưới vi phân của nó, và chứng minh dạng biến phân của nó;
- chứng minh rằng toán tử gần kề của chuẩn hạt nhân ngưỡng hóa mềm các giá trị kỳ dị;
- giải thích bằng một ví dụ vì sao một số ma trận hạng thấp không thể hoàn thiện được, và phát biểu định lý khôi phục cho các ma trận phi kết hợp;
- hoàn thiện một ma trận bằng soft-impute dọc theo một đường đi theo tham số phạt, và chứng minh rằng mỗi bước làm giảm hàm mục tiêu;
- hoàn thiện một ma trận bằng bình phương tối thiểu luân phiên, với một hồi quy ridge cho mỗi hàng;
- phát biểu phép phân tích một ma trận thành một phần hạng thấp và một phần thưa.

## Kiến thức cần có

Từ A1, bạn cần [[singular-value|các giá trị kỳ dị]] và [[svd|SVD]] (@thm:svd) và [[rank-of-matrix|hạng]]. Từ C3, bạn cần [[schatten-norm|các chuẩn Schatten]] (@def:cond-schatten), bất đẳng thức vết von Neumann (@eq:cond-trace-inequality), [[dual-norm|chuẩn đối ngẫu]] (@def:cond-dual-norm) và [[truncated-svd|SVD cắt cụt]] (@prop:svdc-truncated-error). Từ C4, bạn cần [[subdifferential|dưới vi phân]] (@def:cvxf-subgradient, @prop:cvxf-optimality-subgradient), [[proximal-operator|toán tử gần kề]] (@def:prox-operator, @prop:prox-characterization), [[soft-thresholding|ngưỡng mềm]] (@def:prox-soft-thresholding) và [[admm|phương pháp nhân tử hướng luân phiên]] (@def:prox-admm). Từ P2, bạn cần [[ridge-regression|hồi quy ridge]] (@prop:ols-ridge-svd). Từ tập này, bạn cần dữ liệu bị thiếu của Chương 1 (@def:dmx-missing-mechanisms) và định lý Eckart-Young-Mirsky của Chương 3 (@thm:eym-mirsky-approximation).
