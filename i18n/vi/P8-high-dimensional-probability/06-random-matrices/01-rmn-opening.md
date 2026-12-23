---
title: "Độ lớn của một bảng nhiễu"
source: content/P8-high-dimensional-probability/06-random-matrices/01-rmn-opening.md
source_hash: "43c458bc"
translator: agent
reviewed_by: ""
---

Cho $A$ là một ma trận thực $m \times n$ với các giá trị kỳ dị $s_1(A) \ge \cdots \ge s_n(A) \ge 0$. Nếu $m < n$, ta thêm các số $0$ vào danh sách này, để danh sách luôn có $n$ số. Giá trị kỳ dị lớn nhất là chuẩn $\lVert A \rVert$. Theo phân tích giá trị kỳ dị (@thm:svd), có một cơ sở trực chuẩn sao cho $\lvert Ax \rvert^2 = \sum_k s_k(A)^2 y_k^2$, trong đó $y_k$ là các tọa độ của $x$ trong cơ sở này. Vậy
$$ s_1(A) = \lVert A \rVert = \max_{\lvert x \rvert = 1} \lvert Ax \rvert , \qquad s_n(A) = \min_{\lvert x \rvert = 1} \lvert Ax \rvert . $$ {#eq:rmn-extreme}
Ma trận nhân mỗi độ dài với một hệ số nằm giữa hai số này.

::: example ex:rmn-signs (Một nghìn hàng gồm các dấu)
Đặt $m = 1000$ và $n = 250$, và cho các phần tử của $A$ là các dấu ngẫu nhiên độc lập. Cố định một vectơ đơn vị $x$. Các tọa độ của $Ax$ độc lập, có kỳ vọng $0$, phương sai $1$ và chuẩn dưới Gauss bị chặn (@eq:sgv-signs), nên $\mathbb{P}\big( \big\lvert \lvert Ax \rvert - \sqrt m \big\rvert \ge t \big) \le 2e^{-ct^2}$, trong đó $\sqrt m = 31.6$ (@eq:rvd-norm-tail). Trong mẫu của @fig:rmn-opening, các độ dài ứng với $250$ vectơ đơn vị ngẫu nhiên nằm giữa $29.8$ và $34.1$. Các giá trị kỳ dị không tập trung như vậy. Chúng trải khắp đoạn từ $16.1$ đến $47.0$.

Hai đầu của đoạn này gần với $\sqrt m - \sqrt n = 15.8$ và $\sqrt m + \sqrt n = 47.4$. Trong $100$ mẫu, $s_1(A)$ nằm giữa $46.4$ và $48.0$, còn $s_{250}(A)$ nằm giữa $15.5$ và $16.4$.
:::

Một hướng không phụ thuộc vào $A$ cho độ dài gần $\sqrt m$. Giá trị lớn nhất trong @eq:rmn-extreme còn được lấy trên cả những hướng phụ thuộc vào $A$, và trong ví dụ trên nó lớn hơn khoảng $\sqrt n$. Làm thế nào để từ một cận cho một hướng suy ra một cận cho vô số hướng?

Có một tập hữu hạn gồm khoảng $e^{Cn}$ điểm sao cho mỗi điểm của mặt cầu đều ở gần một điểm của tập, và $\lvert Ax \rvert$ thay đổi ít giữa hai điểm gần nhau. Để dùng được cận hợp, đuôi ứng với một hướng phải đủ nhỏ để bù lại số lượng $e^{Cn}$. Một đuôi Gauss $e^{-t^2}$ làm được điều này với $t = C \sqrt n$, và đây chính là cỡ của độ lệch trong @fig:rmn-opening.

::: check chk:rmn-opening
1. Cho mọi phần tử của một ma trận $m \times n$ bằng cùng một dấu ngẫu nhiên. Các giá trị kỳ dị của ma trận này là gì?
2. Ma trận của @ex:rmn-signs có $\sum_k s_k(A)^2 = \lVert A \rVert_F^2$. Số này bằng bao nhiêu, và căn bậc hai của trung bình của các $s_k(A)^2$ bằng bao nhiêu?
:::
